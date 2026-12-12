"""Build the desktop variable font from Baroni's stroke centerlines."""

from math import dist, hypot
from tempfile import TemporaryDirectory
from pathlib import Path

from fontTools.designspaceLib import (
    AxisDescriptor,
    DesignSpaceDocument,
    InstanceDescriptor,
    SourceDescriptor,
)
from fontTools.feaLib.builder import addOpenTypeFeaturesFromString
from fontTools.fontBuilder import FontBuilder
from fontTools.pens.t2CharStringPen import T2CharStringPen
from fontTools.varLib import build
from osgeo import ogr
from outline_curves import fit_rings


FAMILY = 'Baroni Stroke'
MASTERS = ((100, 1.0, 'Thin'), (400, 1.8, 'Regular'), (900, 3.0, 'Black'))
UNITS_PER_PX = 48
ADVANCE = 24 * UNITS_PER_PX
CIRCLE_CONTROL = 0.5522847498


def sample_ring(points, count):
    closed = points + points[:1]
    lengths = [0]
    for first, second in zip(closed, closed[1:]):
        lengths.append(lengths[-1] + dist(first, second))
    sample = []
    segment = 0
    for index in range(count):
        distance = lengths[-1] * index / count
        while lengths[segment + 1] <= distance:
            segment += 1
        amount = (distance - lengths[segment]) / (lengths[segment + 1] - lengths[segment])
        a, b = closed[segment:segment + 2]
        sample.append((a[0] + (b[0] - a[0]) * amount, a[1] + (b[1] - a[1]) * amount))
    return sample


def buffered_rings(points, widths):
    """Return compatible contours when a centerline's topology stays stable."""
    line = ogr.Geometry(ogr.wkbLineString)
    for x, y in points:
        line.AddPoint_2D(x, y)
    polygons = [line.Buffer(width / 2, 12) for width in widths]
    if any(poly.GetGeometryName() != 'POLYGON' for poly in polygons):
        return None
    ring_count = polygons[0].GetGeometryCount()
    if ring_count not in (1, 2) or any(poly.GetGeometryCount() != ring_count for poly in polygons):
        return None

    outlines = [[] for _ in widths]
    for index in range(ring_count):
        rings = [[(x, y) for x, y, *_ in poly.GetGeometryRef(index).GetPoints()[:-1]] for poly in polygons]
        count = min(160, max(64, max(map(len, rings))))
        reference = None
        for master in (1, 0, 2):
            ring = rings[master]
            area = sum(ax * by - bx * ay for (ax, ay), (bx, by) in zip(ring, ring[1:] + ring[:1]))
            if (area < 0) != (index == 0):
                ring.reverse()
            contour = sample_ring(ring, count)
            if reference is None:
                reference = contour
            else:
                # Match the same part of the path across the master outlines.
                start = min(range(count), key=lambda i: dist(contour[i], reference[0]))
                candidates = ((start + offset) % count for offset in range(-3, 4))
                shift = min(candidates, key=lambda i: sum(
                    dist(a, b) ** 2 for a, b in zip(reference, contour[i:] + contour[:i])
                ))
                contour = contour[shift:] + contour[:shift]
                # A large displacement marks a change in how the buffered
                # segments connect, even if the contour count stayed the same.
                if any(dist(a, b) > widths[-1] - widths[0] for a, b in zip(reference, contour)):
                    return None
            outlines[master].append(contour)
    return outlines


def stroke_outline(contours, radius, pen):
    """Draw overlapping quads and round joins with compatible point order.

    The nonzero fill rule combines the overlapping shapes. Keeping each
    contour independent avoids a topology change where thick strokes meet.
    """
    leftmost = ADVANCE
    for points, closed in contours:
        # Cairo may repeat a point where a path closes or reverses direction.
        points = [p for i, p in enumerate(points) if not i or p != points[i - 1]]
        if closed and points[-1] == points[0]:
            points.pop()
        if len(points) < 2:
            continue
        points = [(x * UNITS_PER_PX, (24 - y) * UNITS_PER_PX) for x, y in points]
        ends = points[1:] + (points[:1] if closed else [])
        for (ax, ay), (bx, by) in zip(points, ends):
            dx, dy = bx - ax, by - ay
            scale = radius / hypot(dx, dy)
            nx, ny = -dy * scale, dx * scale
            pen.moveTo((ax + nx, ay + ny))
            pen.lineTo((ax - nx, ay - ny))
            pen.lineTo((bx - nx, by - ny))
            pen.lineTo((bx + nx, by + ny))
            pen.closePath()
        control = radius * CIRCLE_CONTROL
        for x, y in points:
            pen.moveTo((x + radius, y))
            pen.curveTo((x + radius, y + control), (x + control, y + radius), (x, y + radius))
            pen.curveTo((x - control, y + radius), (x - radius, y + control), (x - radius, y))
            pen.curveTo((x - radius, y - control), (x - control, y - radius), (x, y - radius))
            pen.curveTo((x + control, y - radius), (x + radius, y - control), (x + radius, y))
            pen.closePath()
            leftmost = min(leftmost, x - radius)
    return leftmost


def draw_rings(rings, pen):
    leftmost = ADVANCE
    for ring in rings:
        coords = [(x * UNITS_PER_PX, (24 - y) * UNITS_PER_PX) for x, y in ring]
        pen.moveTo(coords[0])
        for point in coords[1:]:
            pen.lineTo(point)
        pen.closePath()
        leftmost = min(leftmost, min(x for x, _ in coords))
    return leftmost


def draw_curves(curves, pen):
    leftmost = ADVANCE
    scale = lambda p: (p[0]*UNITS_PER_PX, (24-p[1])*UNITS_PER_PX)
    for contour in curves:
        for op, points in contour:
            if op == 'curveTo':
                pen.curveTo(*(scale(p) for p in points))
                leftmost = min(leftmost, points[-1][0] * UNITS_PER_PX)
            else:
                point = scale(points)
                getattr(pen,op)(point)
                leftmost = min(leftmost, point[0])
        pen.closePath()
    return leftmost


def write_master(path, artwork, cmap, glyph_order, ligatures, weight, width, style, license_text):
    radius = width * UNITS_PER_PX / 2
    charstrings = {}
    metrics = {}
    for name in glyph_order:
        pen = T2CharStringPen(ADVANCE, None)
        bearing = 0
        drawing = artwork.get(name)
        if drawing is not None:
            contours, rings, curves = drawing
            bearing = round(min(stroke_outline(contours, radius, pen), draw_rings(rings, pen), draw_curves(curves, pen)))
        # Optimizing individual masters can elide different commands in each.
        charstrings[name] = pen.getCharString(optimize=False)
        metrics[name] = (ADVANCE, bearing)

    postscript = f'BaroniStroke-{style}'
    font = FontBuilder(ADVANCE, isTTF=False)
    font.setupGlyphOrder(glyph_order)
    font.setupCharacterMap(cmap)
    font.setupCFF(postscript, {'FamilyName': FAMILY, 'FullName': f'{FAMILY} {style}', 'Weight': style}, charstrings, {})
    font.setupHorizontalMetrics(metrics)
    font.setupHorizontalHeader(ascent=ADVANCE, descent=0)
    font.setupNameTable(dict(
        familyName=FAMILY, styleName=style, typographicFamily=FAMILY, typographicSubfamily=style,
        fullName=f'{FAMILY} {style}', psName=postscript, version='Version 1.000',
        uniqueFontIdentifier=f'{postscript};Version 1.000',
        copyright='Copyright (c) 2026 Ney Barão', licenseDescription=license_text,
        licenseInfoURL='https://www.neybarao.com/baroni-icons/LICENSE.txt',
    ))
    font.setupOS2(usWeightClass=weight, sTypoAscender=ADVANCE, sTypoDescender=0, usWinAscent=ADVANCE, usWinDescent=0)
    font.setupPost()
    addOpenTypeFeaturesFromString(font.font, ligatures)
    font.save(path)


def write_stroke_font(path, artwork, cmap, glyph_order, ligatures, license_text):
    """Use the existing ligatures and character map for the new weight axis."""
    designspace = DesignSpaceDocument()
    axis = AxisDescriptor()
    axis.name, axis.tag = 'Weight', 'wght'
    axis.minimum, axis.default, axis.maximum = (master[0] for master in MASTERS)
    designspace.addAxis(axis)

    drawings = [{} for _ in MASTERS]
    widths = [width for _, width, _ in MASTERS]
    for name, (contours, label) in artwork.items():
        fallback = []
        curves = [[] for _ in MASTERS]
        for points, closed in contours:
            outlines = buffered_rings(points, widths)
            if outlines is None:
                fallback.append((points, closed))
            else:
                for matched in zip(*outlines):
                    for target, contour in zip(curves, fit_rings(list(matched))):
                        target.append(contour)
        for master, outline in zip(drawings, curves):
            master[name] = (fallback, label, outline)

    with TemporaryDirectory(prefix='baroni-stroke-') as scratch:
        for drawing, (weight, width, style) in zip(drawings, MASTERS):
            master = Path(scratch) / f'{style}.otf'
            write_master(master, drawing, cmap, glyph_order, ligatures, weight, width, style, license_text)
            source = SourceDescriptor()
            source.path, source.name = str(master), style
            source.familyName, source.styleName = FAMILY, style
            source.location = {'Weight': weight}
            designspace.addSource(source)

            instance = InstanceDescriptor()
            instance.name, instance.familyName, instance.styleName = style, FAMILY, style
            instance.location = {'Weight': weight}
            designspace.addInstance(instance)

        # 1.5 px lies five eighths of the way from Thin to Regular.
        light = InstanceDescriptor()
        light.name, light.familyName, light.styleName = 'Light', FAMILY, 'Light'
        light.location = {'Weight': 287.5}
        designspace.addInstance(light)

        variable, _, _ = build(designspace)
        variable.save(path)
