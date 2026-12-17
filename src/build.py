"""Build with system Python, GDAL, FontTools and Brotli."""
import json, shutil, zipfile
from pathlib import Path
from osgeo import ogr
from fontTools.pens.basePen import BasePen
from fontTools.pens.recordingPen import RecordingPen
from fontTools.pens.t2CharStringPen import T2CharStringPen
from fontTools.pens.ttGlyphPen import TTGlyphPen
from fontTools.svgLib.path import parse_path
from fontTools.ttLib import TTFont
from fontTools.fontBuilder import FontBuilder
from fontTools.colorLib.builder import buildCOLR, buildCPAL
from fontTools.feaLib.builder import addOpenTypeFeaturesFromString
import cairo
from stroke_font import write_stroke_font
from outline_curves import fit_rings
from logos import platform_logo_batch, platform_marks
from hazmat import hazmat_placards, hazmat_labels
from icons import (
    categories,
    expansion,
    second_batch,
    third_batch,
    fourth_batch,
    fifth_batch,
    sixth_batch,
    seventh_batch,
    media_batch,
    editor_batch,
    files_batch,
    device_batch,
    commerce_batch,
    places_batch,
    people_batch,
    home_batch,
    sports_batch,
    productivity_batch,
    security_batch,
    analytics_batch,
    messages_batch,
    transport_detail_batch,
    border_batch,
    reference_batch,
    health_batch,
    dining_batch,
    camera_batch,
    places_detail_batch,
    hardware_batch,
    navigation_detail_batch,
    code_detail_batch,
    nature_batch,
    file_detail_batch,
    commerce_detail_batch,
    gesture_batch,
    signage_batch,
    settings_detail_batch,
    sport_detail_batch,
    home_detail_batch,
    editor_action_batch,
    social_detail_batch,
    education_batch,
    travel_services_batch,
    animals_expansion_batch,
    workflow_devices_batch,
    site_controls_batch,
    media_typography_batch,
    software_options_batch,
    artificial_intelligence_batch,
    layout_presentation_batch,
    device_media_controls_batch,
    editing_grid_batch,
    mobility_home_services_batch,
    communication_hardware_batch,
    social_network_batch,
    workflow_analytics_batch,
    material_gap_52,
    material_gap_53,
    material_gap_54,
    file_labels,
    filled_detail_modes,
)

root=Path(__file__).resolve().parents[1]
out=root/'dist'
out.mkdir(exist_ok=True)
svg_dir = out / 'svg'
if svg_dir.exists():
    shutil.rmtree(svg_dir)
for f in (root/'web').iterdir(): shutil.copy(f,out/f.name)
shutil.copy(root/'LICENSE', out/'LICENSE.txt')
# Private Figma source files are intentionally excluded from the public site.
hazmat_originals = json.loads((root/'src'/'hazmat-original.json').read_text())
placard_source = '<!-- U.S. DOT PHMSA Chart 17 artwork, adapted for digital reference. -->'
license_note = '<!-- Copyright (c) 2026 Ney Barão. MIT License: https://www.neybarao.com/baroni-icons/LICENSE.txt -->'

class Flatten(BasePen):
    def __init__(self):
        super().__init__(None)
        self.ctx=cairo.Context(cairo.RecordingSurface(cairo.CONTENT_COLOR_ALPHA,None))
        self.ctx.set_tolerance(.012)
    def _moveTo(self,p): self.ctx.move_to(*p)
    def _lineTo(self,p): self.ctx.line_to(*p)
    def _curveToOne(self,a,b,c): self.ctx.curve_to(*a,*b,*c)
    def _closePath(self): self.ctx.close_path()
    def _endPath(self): pass

def path_contours(data):
    pen=Flatten()
    parse_path(data,pen)
    contours=[]
    pts=[]
    for op,xy in pen.ctx.copy_path_flat():
        if op==0:
            if len(pts)>1: contours.append((pts,False))
            pts=[xy]
        elif op==1: pts.append(xy)
        elif op==3:
            contours.append((pts+[pts[0]],True))
            pts=[]
    if len(pts)>1: contours.append((pts,False))
    return contours

def shapes(data, fill_rule=None):
    body=ogr.Geometry(ogr.wkbPolygon)
    stroke=ogr.Geometry(ogr.wkbPolygon)
    opposite=ogr.Geometry(ogr.wkbPolygon)
    for pts,closed in path_contours(data):
        line=ogr.Geometry(ogr.wkbLineString)
        for x,y in pts: line.AddPoint_2D(x,y)
        stroke=stroke.Union(line.Buffer(.9,12))
        if closed or fill_rule is not None:
            if not closed and pts[-1] != pts[0]:
                pts = pts + pts[:1]
            ring=ogr.Geometry(ogr.wkbLinearRing)
            for x,y in pts: ring.AddPoint_2D(x,y)
            poly=ogr.Geometry(ogr.wkbPolygon)
            poly.AddGeometry(ring)
            if fill_rule == 'evenodd':
                body=body.SymmetricDifference(poly)
            elif fill_rule == 'nonzero' and sum(
                x1*y2 - x2*y1 for (x1,y1),(x2,y2) in zip(pts,pts[1:])
            ) < 0:
                opposite=opposite.Union(poly)
            else:
                body=body.Union(poly)
    return body.SymmetricDifference(opposite) if fill_rule == 'nonzero' else body,stroke

def rings(geom, orient=False):
    if geom.IsEmpty(): return
    if geom.GetGeometryName()=='POLYGON':
        for index, r in enumerate(geom):
            pts = [(x,y) for x,y,*_ in r.GetPoints()[:-1]]
            if orient:
                area = sum(ax*by - bx*ay for (ax,ay),(bx,by) in zip(pts, pts[1:] + pts[:1]))
                if (area < 0) != (index == 0):
                    pts.reverse()
            yield pts
    else:
        for part in geom: yield from rings(part, orient)

def glyph(geom):
    pen=TTGlyphPen(None)
    for ring in rings(geom):
        coords=[(round(x*48),round((24-y)*48)) for x,y in ring]
        pen.moveTo(coords[0])
        for p in coords[1:]: pen.lineTo(p)
        pen.closePath()
    return pen.glyph()

def svgpath(geom):
    return ''.join('M'+' '.join(f'{x:.3f},{y:.3f}' for x,y in ring)+'Z' for ring in rings(geom))

def draw_desktop_outline(glyph, pen, design_scale):
    """Fit the desktop outline without altering the original SVG or web font."""
    record = RecordingPen()
    glyph.draw(record)
    if any(op not in ('moveTo', 'lineTo', 'closePath') for op, _ in record.value):
        record.replay(pen)
        return
    contour = []
    for operator, args in record.value:
        if operator in ('moveTo', 'lineTo'):
            x, y = args[0]
            contour.append((x / design_scale, y / design_scale))
        elif operator == 'closePath':
            if len(contour) >= 2:
                commands, = fit_rings([contour])
                for op, coordinates in commands:
                    if op == 'curveTo':
                        pen.curveTo(*[(x * design_scale, y * design_scale) for x,y in coordinates])
                    else:
                        x, y = coordinates
                        getattr(pen, op)((x * design_scale, y * design_scale))
                pen.closePath()
            contour = []


def write_desktop_font(path, source, family, ligatures, base_glyphs=None):
    """Write CFF OpenType outlines from the same geometry as the web font."""
    source_glyphs = source.getGlyphSet()
    order = list(source_glyphs)
    cmap = source.getBestCmap()
    if base_glyphs is not None:
        mapped = set(cmap.values())
        order = [name for name in order if name in mapped or name == '.notdef']
    metrics = {}
    charstrings = {}
    for name in order:
        original = base_glyphs.get(name, name) if base_glyphs is not None else name
        advance, bearing = source['hmtx'].metrics[original]
        pen = T2CharStringPen(advance, source_glyphs)
        draw_desktop_outline(source_glyphs[original], pen, source['head'].unitsPerEm / 24)
        charstrings[name] = pen.getCharString()
        metrics[name] = (advance, bearing)

    ps_name = family.replace(' ', '')
    desktop = FontBuilder(source['head'].unitsPerEm, isTTF=False)
    desktop.setupGlyphOrder(order)
    desktop.setupCharacterMap(cmap)
    desktop.setupCFF(ps_name, {'FullName': family, 'FamilyName': family, 'Weight': 'Regular'}, charstrings, {})
    desktop.setupHorizontalMetrics(metrics)
    desktop.setupHorizontalHeader(ascent=1152, descent=0)
    desktop.setupNameTable(dict(
        familyName=family, styleName='Regular', psName=ps_name, fullName=family,
        uniqueFontIdentifier=f'{ps_name};Version 1.000', version='Version 1.000',
        copyright='Copyright (c) 2026 Ney Barão',
        licenseDescription=(root / 'LICENSE').read_text(),
        licenseInfoURL='https://www.neybarao.com/baroni-icons/LICENSE.txt',
    ))
    desktop.setupOS2(sTypoAscender=1152, sTypoDescender=0, usWinAscent=1152, usWinDescent=0)
    desktop.setupPost()
    if base_glyphs is None and 'COLR' in source:
        desktop.font['COLR'] = source['COLR']
        desktop.font['CPAL'] = source['CPAL']
    addOpenTypeFeaturesFromString(desktop.font, ligatures)
    desktop.save(path)

# Font release: matches the cdn/<RELEASE>/ directory that pins these WOFF2 files.
RELEASE = 'v38'
FONT_FAMILIES = {'line': 'Baroni Line', 'filled': 'Baroni Filled', 'duotone': 'Baroni Duotone'}
records=[]
rows=[]
stroke_artwork={}
for category, icons in [
    *categories.items(),
    *expansion.items(),
    *second_batch.items(),
    *third_batch.items(),
    *fourth_batch.items(),
    *fifth_batch.items(),
    *sixth_batch.items(),
    *seventh_batch.items(),
    *media_batch.items(),
    *editor_batch.items(),
    *files_batch.items(),
    *device_batch.items(),
    *commerce_batch.items(),
    *places_batch.items(),
    *people_batch.items(),
    *home_batch.items(),
    *sports_batch.items(),
    *productivity_batch.items(),
    *security_batch.items(),
    *analytics_batch.items(),
    *messages_batch.items(),
    *transport_detail_batch.items(),
    *border_batch.items(),
    *reference_batch.items(),
    *health_batch.items(),
    *dining_batch.items(),
    *camera_batch.items(),
    *places_detail_batch.items(),
    *hardware_batch.items(),
    *navigation_detail_batch.items(),
    *code_detail_batch.items(),
    *nature_batch.items(),
    *file_detail_batch.items(),
    *commerce_detail_batch.items(),
    *gesture_batch.items(),
    *signage_batch.items(),
    *settings_detail_batch.items(),
    *sport_detail_batch.items(),
    *home_detail_batch.items(),
    *editor_action_batch.items(),
    *social_detail_batch.items(),
    *education_batch.items(),
    *travel_services_batch.items(),
    *animals_expansion_batch.items(),
    *workflow_devices_batch.items(),
    *site_controls_batch.items(),
    *media_typography_batch.items(),
    *software_options_batch.items(),
    *artificial_intelligence_batch.items(),
    *hazmat_placards.items(),
    *layout_presentation_batch.items(),
    *device_media_controls_batch.items(),
    *editing_grid_batch.items(),
    *mobility_home_services_batch.items(),
    *communication_hardware_batch.items(),
    *social_network_batch.items(),
    *workflow_analytics_batch.items(),
    *platform_logo_batch.items(),
    *material_gap_52.items(),
    *material_gap_53.items(),
    *material_gap_54.items(),
]:
    for name,keys,s,d in icons:
        face,edge=shapes(s)
        if name == 'reaction-add':
            # Keep the outline open around the plus, with an implicit chord for the fill.
            face, _ = shapes(s + 'Z')
        _,detail=shapes(d)
        line=edge.Union(detail)
        solid=face.Union(edge)
        detail_mode=filled_detail_modes.get(name)
        if detail_mode == 'join':
            filled=solid.Union(detail)
        elif detail_mode == 'cutout':
            filled=solid.Difference(detail)
        else:
            filled=solid.Difference(detail).Union(detail.Difference(solid))
        label = file_labels.get(name) or hazmat_labels.get(name)
        label_rings = []
        if label:
            letters, _ = shapes(label)
            line = line.Union(letters)
            filled = filled.Difference(letters)
            label_rings = list(rings(letters, orient=True))
        stroke_artwork[f'icon{len(rows)}'] = (path_contours(s) + path_contours(d), label_rings)
        rows.append((name,line,filled,face))
        outline=f'<path d="{s} {d}" fill="none" stroke="#18181b" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/>'
        if label:
            outline += f'<path d="{label}" fill="#18181b"/>'
        variants={'line':outline,'filled':f'<path d="{svgpath(filled)}" fill="#18181b" fill-rule="evenodd"/>','duotone':f'<path d="{s}" fill="#18181b" opacity=".26"/>'+outline}
        if name in platform_marks:
            _, mark = platform_marks[name]
            rule = 'evenodd' if name == 'chatgpt' else 'nonzero'
            ink, _ = shapes(mark, fill_rule=rule)
            rows[-1] = (name, ink, ink, face)
            stroke_artwork[f'icon{len(rows) - 1}'] = ([], list(rings(ink, orient=True)))
            svg_mark = f'<path d="{mark}" fill="#18181b" fill-rule="{rule}"/>'
            variants = dict.fromkeys(variants, svg_mark)
        if name in hazmat_originals:
            variants['original'] = hazmat_originals[name]
        # Ligature text and PUA codepoint are identical in all three fonts: U+E000 + build order.
        codepoint = f'U+{0xe000 + len(rows) - 1:04X}'
        font = {style: dict(family=family, ligature=name, codepoint=codepoint) for style, family in FONT_FAMILIES.items()}
        records.append(dict(name=name,category=category,keys=keys,variants=variants,font=font))
        for style,inner in variants.items():
            directory=svg_dir/style
            directory.mkdir(parents=True,exist_ok=True)
            notice = placard_source if style == 'original' else license_note
            if name in platform_marks:
                source = 'LobeHub, MIT' if name == 'chatgpt' else 'Simple Icons, CC0'
                notice = f'<!-- Platform mark via {source}. The mark belongs to its owner. -->'
            (directory/f'{name}.svg').write_text(f'<svg xmlns="http://www.w3.org/2000/svg" width="24" height="24" viewBox="0 0 24 24">{notice}{inner}</svg>')
(out/'catalog.json').write_text(json.dumps(records,ensure_ascii=False,separators=(',',':')))
# Generate a compact machine-readable index without duplicating SVG markup.
ai_records = []
for record in records:
    name = record['name']
    keys = record['keys']
    ai_records.append(dict(name=name, category=record['category'],
        label=name.replace('-', ' '), keywords=keys,
        styles=list(record['variants']),
        font=record['font'],
        svg={style: f'svg/{style}/{name}.svg' for style in record['variants']}))
(out/'icons.json').write_text(json.dumps(dict(schemaVersion=2, release=RELEASE, count=len(ai_records),
    font=dict(families=FONT_FAMILIES, codepointRange='U+E000-U+F8FF (Private Use Area)',
              ligatureSyntax='icon name as lowercase text, e.g. folder-open',
              cssUrl='https://www.neybarao.com/baroni-icons/fonts/baroni.css',
              docs='https://www.neybarao.com/baroni-icons/ai-ready.html#font-usage'),
    icons=ai_records), ensure_ascii=False, separators=(',', ':')))
(out/'llms-full.txt').write_text((out/'llms.txt').read_text() + '\n## Icon inventory\nFormat: name | category | keywords | font codepoint (same in Line, Filled and Duotone; the ligature is the name).\n' + '\n'.join(f"- {r['name']} | {r['category']} | {r['keywords']} | {r['font']['line']['codepoint']}" for r in ai_records) + '\n')

fonts=out/'fonts'
fonts.mkdir(exist_ok=True)
for style in ('line', 'filled', 'duotone'):
    (fonts / f'{style}.ttf').unlink(missing_ok=True)
css=''
for style in ['line','filled','duotone']:
    chars=sorted(set(''.join(n for n,*_ in rows)))
    cmap={ord(c):'char'+str(ord(c)) for c in chars}
    glyphs={n:TTGlyphPen(None).glyph() for n in ['.notdef',*cmap.values()]}
    colors={}
    rules=[]
    for i,(name,line,filled,face) in enumerate(rows):
        n='icon'+str(i)
        cmap[0xe000+i]=n
        glyphs[n]=glyph(filled if style=='filled' else line)
        rules.append('sub '+' '.join(cmap[ord(c)] for c in name)+' by '+n+';')
        if style=='duotone':
            glyphs[n+'base']=glyph(face)
            glyphs[n+'ink']=glyph(line)
            colors[n]=[(n+'base',0),(n+'ink',65535)]
    fb=FontBuilder(1152,isTTF=True)
    fb.setupGlyphOrder(list(glyphs))
    fb.setupCharacterMap(cmap)
    fb.setupGlyf(glyphs)
    fb.setupHorizontalMetrics({n:(1152,getattr(g,'xMin',0)) for n,g in glyphs.items()})
    fb.setupHorizontalHeader(ascent=1152,descent=0)
    family='Baroni '+style.title()
    fb.setupNameTable(dict(familyName=family,styleName='Regular',psName=family.replace(' ',''),fullName=family, copyright="Copyright (c) 2026 Ney Barão",
                           licenseDescription=(root/'LICENSE').read_text(),
                           licenseInfoURL="https://www.neybarao.com/baroni-icons/LICENSE.txt"))
    fb.setupOS2(sTypoAscender=1152,sTypoDescender=0,usWinAscent=1152,usWinDescent=0)
    fb.setupPost()
    if colors:
        fb.font['COLR']=buildCOLR(colors)
        fb.font['CPAL']=buildCPAL([[(.10,.10,.11,.26)]])
    ligatures = 'feature liga {\n'+'\n'.join(rules)+'\n} liga;'
    addOpenTypeFeaturesFromString(fb.font, ligatures)
    write_desktop_font(fonts / f'{style}.otf', fb.font, family, ligatures)
    if style == 'line':
        write_stroke_font(fonts / 'stroke.otf', stroke_artwork, cmap, list(glyphs), ligatures, (root / 'LICENSE').read_text())
    if colors:
        bases = {name: layers[0][0] for name, layers in colors.items()}
        write_desktop_font(fonts / 'duotone-base.otf', fb.font, 'Baroni Duotone Base', ligatures, bases)
    fb.font.flavor='woff2'
    fb.save(fonts/f'{style}.woff2')
    css+=f"@font-face{{font-family:'{family}';src:url('{style}.woff2') format('woff2')}}\n.baroni-{style}{{font:normal 24px/1 '{family}';font-feature-settings:'liga';direction:ltr;white-space:nowrap}}\n"
# Web builds of the variable Stroke font and of the Duotone fill layer (Stroke over Duotone Base = variable duotone).
for source_name in ('stroke', 'duotone-base'):
    web_font = TTFont(fonts / f'{source_name}.otf')
    web_font.flavor = 'woff2'
    web_font.save(fonts / f'{source_name}.woff2')
css += (
    "@font-face{font-family:'Baroni Stroke';src:url('stroke.woff2') format('woff2');font-weight:100 900;font-display:block}\n"
    ".baroni-stroke{font-family:'Baroni Stroke';font-size:24px;line-height:1;font-style:normal;font-feature-settings:'liga';direction:ltr;white-space:nowrap}\n"
    "@font-face{font-family:'Baroni Duotone Base';src:url('duotone-base.woff2') format('woff2');font-display:block}\n"
    ".baroni-duotone-base{font-family:'Baroni Duotone Base';font-size:24px;line-height:1;font-style:normal;font-weight:400;font-feature-settings:'liga';direction:ltr;white-space:nowrap;opacity:.26}\n"
    ".baroni-stroke-duotone{display:inline-grid;font-size:24px;line-height:1}\n"
    ".baroni-stroke-duotone>*{grid-area:1/1;font-size:inherit}\n"
)
(fonts/'baroni.css').write_text(css)
(fonts / 'README.txt').write_text(
    'For desktop apps and Figma, unzip the package and install the OTF fonts. '
    'Select Baroni Line or Baroni Filled, enable standard ligatures and type an icon name.\n'
    'For a two-tone icon in Figma, use the Duotone SVG or overlay two text layers '
    'with the same ligature, size and alignment: Baroni Line above Baroni Duotone Base at 26% opacity. '
    'The single-layer Baroni Duotone font requires COLR/CPAL support.\n'
    'To adjust the outline, install stroke.otf (Baroni Stroke) and use its Weight axis. '
    'Weights 100, 287.5, 400 and 900 represent strokes of 1.0, 1.5, 1.8 and 3.0 px at 24 px. '
    'For two-tone icons, combine Baroni Stroke with Baroni Duotone Base.\n'
    'For the web, load baroni.css and keep the WOFF2 files in the same folder. '
    'Example: <span class="baroni-line" aria-hidden="true">folder</span>.\n'
    'Variable stroke on the web: stroke.woff2 (Baroni Stroke) has a wght axis 100-900 (default 400) driven by CSS font-weight, '
    'e.g. <span class="baroni-stroke" style="font-weight:300" aria-hidden="true">folder</span>. '
    'The class does not set font-weight, so the icon follows the surrounding text weight. '
    'Variable duotone: stack Baroni Stroke over Baroni Duotone Base (duotone-base.woff2, drawn at 26% opacity): '
    '<span class="baroni-stroke-duotone" aria-hidden="true"><span class="baroni-duotone-base">folder</span><span class="baroni-stroke">folder</span></span>.\n\n'
    + '\n'.join(f'{n} U+{0xe000+i:04X}' for i,(n,*_) in enumerate(rows))
)
for directory in ['fonts','svg']:
    with zipfile.ZipFile(out/f'baroni-{directory}.zip','w',zipfile.ZIP_DEFLATED) as z:
        z.write(root/'LICENSE', 'LICENSE.txt')
        z.write(out/'LOBEHUB-LICENSE.txt', 'LOBEHUB-LICENSE.txt')
        for f in (out/directory).rglob('*'):
            if f.is_file(): z.write(f,f.relative_to(out))
