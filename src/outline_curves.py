"""Fit cubic segments using the same knot positions in all variable masters."""

from math import dist

TOLERANCE = 0.022  # 24 px design grid; about one font unit.


def controls(points):
    first, last = points[0], points[-1]
    terms = [(i / (len(points) - 1), point) for i, point in enumerate(points[1:-1], 1)]
    basis = [(t, 3 * (1-t)**2 * t, 3 * (1-t) * t**2, p) for t, p in terms]
    aa = sum(a*a for _,a,_,_ in basis)
    ab = sum(a*b for _,a,b,_ in basis)
    bb = sum(b*b for _,_,b,_ in basis)
    determinant = aa*bb - ab*ab
    c1, c2 = [], []
    for dim in (0, 1):
        rhs = [(a, b, p[dim]-(1-t)**3*first[dim]-t**3*last[dim]) for t,a,b,p in basis]
        ax = sum(a*x for a,_,x in rhs)
        bx = sum(b*x for _,b,x in rhs)
        c1.append((bb*ax-ab*bx)/determinant)
        c2.append((aa*bx-ab*ax)/determinant)
    return first, tuple(c1), tuple(c2), last


def position(curve, t):
    return tuple((1-t)**3*a+3*(1-t)**2*t*b+3*(1-t)*t**2*c+t**3*d for a,b,c,d in zip(*curve))


def derivative(curve, t):
    return tuple(3*((1-t)**2*(b-a)+2*(1-t)*t*(c-b)+t**2*(d-c)) for a,b,c,d in zip(*curve))


def fits(curve, points):
    step = 1/(len(points)-1)
    start = curve[0]
    tangent = derivative(curve, 0)
    for i,(p,q) in enumerate(zip(points, points[1:]), 1):
        end = position(curve, i*step)
        next_tangent = derivative(curve, i*step)
        if dist(end, q) > TOLERANCE:
            return False
        # Compare the cubic subsegment to the degree-elevated source line.
        # The convex-hull property bounds their separation between knots.
        for j, sign, edge, slope in ((1,1,start,tangent),(2,-1,end,next_tangent)):
            actual = tuple(x+sign*v*step/3 for x,v in zip(edge,slope))
            expected = tuple(a+(b-a)*j/3 for a,b in zip(p,q))
            if dist(actual, expected) > TOLERANCE:
                return False
        start, tangent = end, next_tangent
    return True


def fit_rings(rings):
    """Return per-master contour commands sharing the same segment types."""
    samples = [ring + ring[:1] for ring in rings]
    commands = [[('moveTo', ring[0])] for ring in rings]

    def segment(start, end):
        parts = [points[start:end+1] for points in samples]
        span = end-start
        if span == 1 or all(
            all(dist(point, tuple(a+(b-a)*i/span for a,b in zip(part[0],part[-1]))) <= TOLERANCE
                for i,point in enumerate(part[1:-1],1))
            for part in parts
        ):
            for command,part in zip(commands,parts):
                command.append(('lineTo',part[-1]))
            return
        if span >= 5:
            curves = [controls(part) for part in parts]
            if all(fits(curve, part) for curve,part in zip(curves,parts)):
                for command,curve in zip(commands,curves):
                    command.append(('curveTo',curve[1:]))
                return
        mid = (start+end)//2
        segment(start,mid)
        segment(mid,end)

    segment(0,len(rings[0]))
    return commands
