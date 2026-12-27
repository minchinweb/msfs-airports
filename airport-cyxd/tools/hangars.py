"""CYXD hangars on the east line (3-8, 11), Hangar 14 (museum), Hangar 18 (Flying Club), Hangar 20 (Esso) and the west-side hangars 30 / 38 / 39 / 40.

Imported by gen_buildings.py (main() calls place()).  Footprints, centres and headings come from the OSM outlines as they were
mapped in 2016 (Overpass `date:` query) cross-checked against Esri World Imagery Wayback 2014-02 tiles; see
docs/cyxd/hangar-footprints.md.  Hangar 9 has no footprint and no photo (the old "Hangar 9" photos are Hangar 8).

Model frame (same as the tower / Hangar 15 models): origin on the ground at the footprint centre, +Z = front = object heading,
+X = bearing heading + 90 (to the right looking along +Z; to the LEFT when you stand in front and face the building).  Models are
mirrored once at the end (Mesh.mirror_x) because the sim places model +X to the west.
"""

import math

from gen_buildings import *  # noqa: F401,F403  (Mesh, number_disc, palette constants, MODELLIB helpers)


# helpers ------------------------------------------------------------------------------------
def fmesh():
    """A textured mesh whose windows get a projecting grey surround and sill (user, 2026-10-21: the windows looked painted flat on the wall)."""
    m = Mesh(textured=True)
    m.frame = GREY
    return m


def rows_z(m, sgn, zplane, x0, x1, y, n, w, h):
    """n windows between x0..x1 on a wall whose outward normal is (0, 0, sgn), wall plane z = zplane."""
    gap = (x1 - x0 - n * w) / (n + 1)
    for i in range(n):
        m.window((0, 0, sgn), (x0 + gap + i * (w + gap), y, zplane), (1, 0, 0), w, h)


def rows_x(m, sgn, xplane, z0, z1, y, n, w, h):
    """n windows between z0..z1 on a wall whose outward normal is (sgn, 0, 0), wall plane x = xplane."""
    gap = (z1 - z0 - n * w) / (n + 1)
    for i in range(n):
        m.window((sgn, 0, 0), (xplane, y, z0 + gap + i * (w + gap)), (0, 0, 1), w, h)


def leaves(m, zplane, xs, y0, y1, sw, front=1, depth=0.25, post=None, post_w=0.18):
    """Sliding-door leaves between the x edges `xs` proud of the wall at zplane (front=+1 for the +Z face, -1 for -Z)."""
    for a, b in zip(xs[:-1], xs[1:]):
        if front > 0:
            m.box(a + 0.05, b - 0.05, y0, y1, zplane, zplane + depth, sw)
        else:
            m.box(a + 0.05, b - 0.05, y0, y1, zplane - depth, zplane, sw)
    if post is not None:
        for x in xs:
            if front > 0:
                m.box(
                    x - post_w / 2,
                    x + post_w / 2,
                    y0,
                    y1 + 0.1,
                    zplane,
                    zplane + depth + 0.07,
                    post,
                )
            else:
                m.box(
                    x - post_w / 2,
                    x + post_w / 2,
                    y0,
                    y1 + 0.1,
                    zplane - depth - 0.07,
                    zplane,
                    post,
                )


def louvres(m, zplane, xs, rows, front=1, sw=DGREY, off=0.3):
    """Window / louvre panels (flat quads) on door leaves: rows = [(y0, y1), ...] for every leaf between consecutive `xs`."""
    for a, b in zip(xs[:-1], xs[1:]):
        for y0, y1 in rows:
            z = zplane + (off if front > 0 else -off)
            n = (0, 0, front)
            m.poly(
                [
                    (a + 0.7, y0, z),
                    (b - 0.7, y0, z),
                    (b - 0.7, y1, z),
                    (a + 0.7, y1, z),
                ],
                sw,
                (a, y0, z - front),
            )


def pane_x(m, sgn, xplane, zc, y0, w, h, cols=2, rows=2, fw=0.08, sw=TEAL, depth=0.1):
    """Framed window on a wall with outward normal (sgn, 0, 0): dark glass, a frame of width fw and cols x rows panes (zc = centre along z)."""
    xa, xb = (
        (xplane - 0.05, xplane + depth) if sgn > 0 else (xplane - depth, xplane + 0.05)
    )
    za, zb = zc - w / 2, zc + w / 2
    if m.blocked(
        xplane - 0.5, xplane + 0.5, y0 - 0.2, y0 + h + 0.2, za - 0.2, zb + 0.2
    ):
        return
    m.window((sgn, 0, 0), (xplane, y0, za), (0, 0, 1), w, h)
    for z in (za, zb - fw):
        m.box(xa, xb, y0, y0 + h, z, z + fw, sw)
    for y in (y0, y0 + h - fw):
        m.box(xa, xb, y, y + fw, za, zb, sw)
    for i in range(1, cols):
        z = za + w * i / cols
        m.box(xa, xb, y0, y0 + h, z - fw / 2, z + fw / 2, sw)
    for j in range(1, rows):
        y = y0 + h * j / rows
        m.box(xa, xb, y - fw / 2, y + fw / 2, za, zb, sw)


def pane_z(m, sgn, zplane, xc, y0, w, h, cols=2, rows=2, fw=0.08, sw=TEAL, depth=0.1):
    """Same as pane_x on a wall with outward normal (0, 0, sgn); xc = centre along x."""
    za, zb = (
        (zplane - 0.05, zplane + depth) if sgn > 0 else (zplane - depth, zplane + 0.05)
    )
    xa, xb = xc - w / 2, xc + w / 2
    if m.blocked(
        xa - 0.2, xb + 0.2, y0 - 0.2, y0 + h + 0.2, zplane - 0.5, zplane + 0.5
    ):
        return
    m.window((0, 0, sgn), (xa, y0, zplane), (1, 0, 0), w, h)
    for x in (xa, xb - fw):
        m.box(x, x + fw, y0, y0 + h, za, zb, sw)
    for y in (y0, y0 + h - fw):
        m.box(xa, xb, y, y + fw, za, zb, sw)
    for i in range(1, cols):
        x = xa + w * i / cols
        m.box(x - fw / 2, x + fw / 2, y0, y0 + h, za, zb, sw)
    for j in range(1, rows):
        y = y0 + h * j / rows
        m.box(xa, xb, y - fw / 2, y + fw / 2, za, zb, sw)


def door_x(m, sgn, xplane, zc, w, h, leaf=TEAL, frame=WHITE, y0=0.0):
    """Door on a wall with outward normal (sgn, 0, 0): white frame, leaf with two rails and a small glazed light."""
    xa, xb = (xplane, xplane + 0.12) if sgn > 0 else (xplane - 0.12, xplane)
    xo = (xplane + 0.1, xplane + 0.16) if sgn > 0 else (xplane - 0.16, xplane - 0.1)
    za, zb = zc - w / 2, zc + w / 2
    m.box(xa, xb, y0, y0 + h + 0.15, za - 0.1, zb + 0.1, frame)
    m.box(xo[0], xo[1], y0, y0 + h, za, zb, leaf)
    for y in (y0 + 0.3, y0 + h * 0.55):
        m.box(xo[0], xo[1] + 0.03, y, y + 0.07, za, zb, DGREY)
    m.window(
        (sgn, 0, 0),
        (xo[1] if sgn > 0 else xo[0], y0 + h * 0.62, za + w * 0.2),
        (0, 0, 1),
        w * 0.6,
        h * 0.28,
        off=0.0,
    )


def door_z(m, sgn, zplane, xc, w, h, leaf=TEAL, frame=WHITE):
    """Door on a wall with outward normal (0, 0, sgn); see door_x."""
    za, zb = (zplane, zplane + 0.12) if sgn > 0 else (zplane - 0.12, zplane)
    zo = (zplane + 0.1, zplane + 0.16) if sgn > 0 else (zplane - 0.16, zplane - 0.1)
    xa, xb = xc - w / 2, xc + w / 2
    m.box(xa - 0.1, xb + 0.1, 0, h + 0.15, za, zb, frame)
    m.box(xa, xb, 0, h, zo[0], zo[1], leaf)
    for y in (0.3, h * 0.55):
        m.box(xa, xb, y, y + 0.07, zo[0], zo[1] + 0.03, DGREY)
    m.window(
        (0, 0, sgn),
        (xa + w * 0.2, h * 0.62, zo[1] if sgn > 0 else zo[0]),
        (1, 0, 0),
        w * 0.6,
        h * 0.28,
        off=0.0,
    )


def win_x(m, sgn, xplane, zc, y0, w, h):
    """Double-hung window on a clapboard wall with outward normal (sgn, 0, 0): white frame, dark glass, meeting rail and a projecting sill."""
    pane_x(m, sgn, xplane, zc, y0, w, h, cols=1, rows=2, fw=0.1, sw=WHITE)
    xa, xb = sorted((xplane, xplane + 0.22 * sgn))
    m.box(xa, xb, y0 - 0.1, y0, zc - w / 2 - 0.1, zc + w / 2 + 0.1, WHITE)


def win_z(m, sgn, zplane, xc, y0, w, h):
    """Same as win_x on a wall with outward normal (0, 0, sgn); xc = centre along x."""
    pane_z(m, sgn, zplane, xc, y0, w, h, cols=2, rows=2, fw=0.1, sw=WHITE)
    za, zb = sorted((zplane, zplane + 0.22 * sgn))
    m.box(xc - w / 2 - 0.1, xc + w / 2 + 0.1, y0 - 0.1, y0, za, zb, WHITE)


def barrel(m, x0, x1, z0, z1, spring, rise, wall_sw, roof_sw, n=14):
    """Barrel-vault hall along Z: straight walls to `spring`, circular-arc roof, arched end caps.  Returns the arch height function."""
    W = x1 - x0
    xm = (x0 + x1) / 2
    R = (W * W / 4 + rise * rise) / (2 * rise)
    cy = spring + rise - R

    def arch(x):
        return cy + math.sqrt(max(R * R - (x - xm) ** 2, 0.0))

    prof = [(x0 + W * i / n, arch(x0 + W * i / n)) for i in range(n + 1)]
    prof[0] = (x0, spring)
    prof[-1] = (x1, spring)
    m.box(x0, x1, 0, spring, z0, z1, wall_sw, top=False)
    zc = (z0 + z1) / 2
    for i in range(n):
        (xa, ya), (xb, yb) = prof[i], prof[i + 1]
        m.poly(
            [(xa, ya, z0), (xb, yb, z0), (xb, yb, z1), (xa, ya, z1)],
            roof_sw,
            (xm, spring - 8, zc),
        )
    for z, sgn in ((z1, 1), (z0, -1)):
        m.poly([(x, y, z) for x, y in prof], wall_sw, (xm, spring - 1, z - sgn * 5))
    return arch


def stripes(m, x0, x1, y0, y1, plane, front, cols, w=1.7, axis="x", depth=0.08):
    """Vertical colour stripes on a wall (plane = z for axis 'x', = x for axis 'z')."""
    a = x0
    i = 0
    while a < x1 - 1e-6:
        b = min(a + w, x1)
        sw = cols[i % len(cols)]
        if axis == "x":
            z0, z1 = (plane, plane + depth) if front > 0 else (plane - depth, plane)
            m.box(a, b, y0, y1, z0, z1, sw, top=False)
        else:
            xa, xb = (plane, plane + depth) if front > 0 else (plane - depth, plane)
            m.box(xa, xb, y0, y1, a, b, sw, top=False)
        a = b
        i += 1


def rod(m, x, y0, z0, y1, z1, w, sw):
    """Square rod of side w leaning from (x, y0, z0) to (x, y1, z1) (a canopy strut); built from four side quads."""
    b = [(x, y0, z0), (x + w, y0, z0), (x + w, y0, z0 + w), (x, y0, z0 + w)]
    t = [(px, y1, pz + (z1 - z0)) for px, _, pz in b]
    c = (x + w / 2, (y0 + y1) / 2, (z0 + z1) / 2 + w / 2)
    for i in range(4):
        j = (i + 1) % 4
        m.poly([b[i], b[j], t[j], t[i]], sw, c)


def curtain(
    m, axis, nrm, plane, a0, a1, y0, row_h, ncol, glass=GLASSB, top_sw=DARK, frame=DARK
):
    """Curtain wall (user, 2026-10-21: Hangar 5's office is mostly glass with thin framing): panes in a grid of ncol columns between a0..a1 and rows
    of heights row_h from y0, each pane a quad 5 cm off the wall, the top row a dark spandrel; thin mullions stand 18 cm proud of the glass so the
    glazing reads as set back.  axis "x": wall runs along x at z = plane (normal (0, 0, nrm)); axis "z": runs along z at x = plane (normal (nrm, 0, 0)).
    """
    ys = [y0]
    for h in row_h:
        ys.append(ys[-1] + h)
    cs = [a0 + (a1 - a0) * i / ncol for i in range(ncol + 1)]
    mw, md = 0.07, 0.18

    def P(a, y, d):
        return (a, y, plane + nrm * d) if axis == "x" else (plane + nrm * d, y, a)

    def bar(a_lo, a_hi, y_lo, y_hi):
        p0, p1 = P(a_lo, y_lo, 0.0), P(a_hi, y_hi, md)
        m.box(
            min(p0[0], p1[0]),
            max(p0[0], p1[0]),
            y_lo,
            y_hi,
            min(p0[2], p1[2]),
            max(p0[2], p1[2]),
            frame,
        )

    centre = P((a0 + a1) / 2, (ys[0] + ys[-1]) / 2, -3.0)
    for r in range(len(row_h)):
        sw = top_sw if r == len(row_h) - 1 else glass
        for c in range(ncol):
            m.poly(
                [
                    P(cs[c], ys[r], 0.05),
                    P(cs[c + 1], ys[r], 0.05),
                    P(cs[c + 1], ys[r + 1], 0.05),
                    P(cs[c], ys[r + 1], 0.05),
                ],
                sw,
                centre,
                tex=m.night_key(P(cs[c], ys[r], 0.05)) if sw == GLASSB else None,
            )
    for a in cs:
        bar(a - mw, a + mw, ys[0], ys[-1])
    for y in ys:
        bar(a0, a1, y - mw, y + mw)


def roof_vents(m, pts, y, sw=DGREY):
    for x, z in pts:
        yy = (
            y(x, z) if callable(y) else y
        )  # a function of (x, z) for vents on a sloped roof (the Hangar 14 units floated above the pitch)
        m.box(x - 0.4, x + 0.4, yy, yy + 0.9, z - 0.4, z + 0.4, sw)


# Hangar 4 -----------------------------------------------------------------------------------
def hangar4():
    """Pale-yellow ribbed hangar whose long wall faces the runway (west, heading 270; the user's call: it must not face north).  The wide
    arched door opening, "4" roundel and Government of Alberta sign from the Wikimedia photo are on that front (+Z) wall, which has two doors
    (dark open one north, white closed one south, orange bay between; 1989 archive photo EA-207-425); that wall is the gable end
    (user, 2026-10-21): the ridge runs E-W back from the door wall.  Brick block at the north end (viewer-left of
    the front).  OSM 325273554: 71 (N-S) x 33.5 m."""
    m = fmesh()
    W, D, wh, rise = (
        71.1,
        33.5,
        8.2,
        2.8,
    )  # was 9.0 + 4.4: the 2010 photo's gable is far flatter, and the 2017 shadow gives about 8 m
    x0, x1, z0, z1 = -W / 2, W / 2, -D / 2, D / 2
    t = 1.3  # depth of the door-wall frontage: the openings are real recesses with the dark hall behind them (user, 2026-10-21: flat and cartoony)
    zi = z1 - t
    m.box(x0, x1, 0, wh, z0, zi, YELLOWR, top=False)
    m.gable(
        x0, x1, wh, rise, z0, z1, along_z=True, sw_roof=METAL, sw_wall=YELLOWR
    )  # gable end = the west (door) wall (user, 2026-10-21)
    for x in (x0 - 0.12, x1):
        m.box(x, x + 0.12, wh - 0.5, wh + 0.05, z0, z1, RWHITE)
    hd, top = 5.7, 7.3
    zf = z1 + 0.06
    cn, an = (
        18.5,
        13.5,
    )  # north door, x 5..32 (a 1.5 m yellow strip, as in the 2010 photo, separates it from the orange bay)
    cs, as_ = -17.25, 12.75  # south door, x -30..-4.5

    def head(cx, a):
        """Door head outline: level in the middle, straight slopes down to the jambs (2010 photo)."""
        return [
            (cx - a, hd),
            (cx - 0.35 * a, top),
            (cx + 0.35 * a, top),
            (cx + a, hd),
        ]

    def arch_h(cx, a, x):
        return min(top, hd + (top - hd) * (1 - abs(x - cx) / a) / 0.65)

    def frontage(cx, a, hall=True):
        """The wall above one opening, cut through the full thickness, with a white surround; dark hall behind."""
        pts = head(cx, a)
        for (xa, ya), (xb, yb) in zip(pts[:-1], pts[1:]):
            _xy_slab(m, [(xa, ya), (xb, yb), (xb, wh), (xa, wh)], zi, z1, YELLOWR)
            _bar_xy(m, xa, ya + 0.2, xb, yb + 0.2, z1, z1 + 0.2, 0.2, RWHITE)
        if not hall:
            return
        # the dark hall behind the opening (x cx-a..cx+a, up to the crown) with maroon roof columns
        m.poly(
            [
                (cx - a, 0, zi + 0.02),
                (cx + a, 0, zi + 0.02),
                (cx + a, hd, zi + 0.02),
                (cx + 0.35 * a, top, zi + 0.02),
                (cx - 0.35 * a, top, zi + 0.02),
                (cx - a, hd, zi + 0.02),
            ],
            DARK,
            (cx, 3, zi - 5),
        )
        for fx in (-0.62, -0.3, 0.3, 0.62):
            m.box(
                cx + fx * a - 0.3,
                cx + fx * a + 0.3,
                0,
                hd + 0.8,
                zi + 0.02,
                zi + 0.5,
                BRICK,
            )
        m.box(
            cx - a, cx + a, hd, hd + 0.5, zi + 0.02, zi + 0.4, BRICK
        )  # first roof truss across the opening

    def wall_piece(xa, xb):
        m.box(xa, xb, 0, wh, zi, z1, YELLOWR, top=False)

    # solid wall between and beside the doors, then the two recessed openings
    wall_piece(x0, cs - as_)
    wall_piece(cs + as_, cn - an)
    wall_piece(cn + an, x1)
    # two doors on the runway wall (1989 City of Edmonton archive photo EA-207-425): a dark open one at the north (viewer-left) end,
    # a white closed one at the south end, with a two-storey orange-panelled bay between them
    frontage(cn, an)
    frontage(cs, as_, hall=False)
    zc = z1 - 0.7  # the closed door's white leaves stand inside the reveal
    pts = [(cs - as_, 0, zc), (cs + as_, 0, zc)] + [
        (x, y, zc) for x, y in head(cs, as_)[::-1]
    ]
    m.poly(pts, RWHITE, (cs, 3, zi - 4))
    for k in range(1, 5):  # panel joints on the closed door
        jx = cs - as_ + 2 * as_ * k / 5
        m.box(
            jx - 0.06, jx + 0.06, 0.2, arch_h(cs, as_, jx) - 0.2, zc, zc + 0.04, DGREY
        )
    for sx in (
        cn - an - 0.5,
        cn + an,
    ):  # door-track posts proud of the wall, a pale post and a dark one
        m.box(sx, sx + 0.5, 0, hd + 0.4, z1, z1 + 0.28, RWHITE)
    for sx in (cs - as_ - 0.5, cs + as_):
        m.box(sx, sx + 0.5, 0, hd + 0.4, z1, z1 + 0.23, DGREY)
    # white trim up both rakes of the gable, as in the 2010 photo (it was a level band across the wall at eave height)
    for xe in (x0, x1):
        _bar_xy(m, xe, wh - 0.12, 0.0, wh + rise - 0.12, z1, z1 + 0.24, 0.17, RWHITE)
    m.box(-4.5, 3.0, 0, wh + 0.1, z1, z1 + 0.3, SALMON)  # orange bay between the doors
    for y in (1.2, 5.0):
        m.window((0, 0, 1), (-1.75, y, z1 + 0.3), (1, 0, 0), 2.0, 1.6)
    rx = 6.0  # the "4" roundel sits on the yellow wall above the door's south shoulder, next to the orange bay (2010 photo)
    m.box(rx - 1.45, rx + 1.45, 6.75, 9.65, z1, z1 + 0.12, RWHITE)
    number_disc(m, rx, 8.2, z1 + 0.12, (0, 1), 1.3, "4")
    # Government of Alberta sign over the north shoulder (viewer-left): white board with the blue Alberta box and the name
    rect_sign(m, cn + an - 5.2, 7.75, z1 + 0.1, (0, 1), 4.6, 0.55, "goa")
    m.box(x1, x1 + 10.0, 0, 4.6, z1 - 16.0, z1, BRICKD)
    roof_deck(m, x1 + 0.2, x1 + 9.7, z1 - 15.7, z1 - 0.3, 4.6, GRAVEL)
    # landside (east, -Z), Street View 47 (2012): the "4" roundel high on the wall near the south end (next to Hangar 5) with a grey man door under it
    number_disc(m, x0 + 4.5, 6.9, z0 - 0.0, (0, -1), 0.9, "4")
    m.box(x0 + 3.9, x0 + 5.1, 0, 2.1, z0 - 0.08, z0, GREY)
    m.box(x0 + 3.8, x0 + 5.2, 2.1, 2.25, z0 - 0.12, z0, DGREY)
    m.box(
        x1 - 6.0, x1 - 4.8, 0, 2.1, z0 - 0.08, z0, GREY
    )  # second man door toward the brick block
    m.box(x1 - 6.1, x1 - 4.7, 2.1, 2.25, z0 - 0.12, z0, DGREY)
    roof_vents(m, [(0, -10), (0, 0), (0, 10)], wh + rise)
    m.mirror_x()
    return m


# Hangar 5 -----------------------------------------------------------------------------------
def hangar5():
    """Tan ribbed hangar, cream upper band, white sliding doors on the west gable end (+Z, heading 270), two-storey bronze
    curtain-wall office wing on the south side (11 m wide, full depth), "5" roundels airside and landside.  OSM 325270299: 53.1 x 43.3 m.
    """
    m = fmesh()
    m.night = 0.3
    W, D, wh, rise = 53.1, 43.3, 8.6, 3.2
    x0, x1, z0, z1 = -W / 2, W / 2, -D / 2, D / 2
    m.box(
        x0, x1, 0, wh - 2.4, z0, z1, BRONZE, top=False
    )  # charcoal-brown ribbed lower wall, cream band above (Street View)
    m.box(x0, x1, wh - 2.4, wh, z0, z1, CREAM, top=False)
    m.gable(x0, x1, wh, rise, z0, z1, along_z=True, sw_roof=METAL, sw_wall=CREAM)
    for x in (x0 - 0.12, x1):
        m.box(x, x + 0.12, wh - 0.4, wh + 0.05, z0, z1, DGREY)
    xs = [-22.0 + 11.0 * i for i in range(5)]
    m.box(-22.4, 22.4, 0, 8.0, z1, z1 + 0.05, DARK)
    leaves(m, z1, xs, 0, 7.5, RWHITE, post=GREEN)
    louvres(m, z1, xs, [(1.8, 3.4), (4.4, 6.0)])
    m.box(-22.4, 22.4, 7.5, 7.9, z1, z1 + 0.35, DGREY)
    # office wing on the SOUTH side (-X), 11 m wide (half the earlier 22 m) and the FULL depth of the hangar, flush with both the west (runway)
    # and the east (landside) walls (user, 2026-10-21).  Two storeys of bronze glazing on the west face, the south end and round the landside.
    ox = x0 - 11.0
    m.box(ox, x0, 0, 7.6, z0, z1, DARK)
    rh = [
        2.4,
        2.4,
        1.7,
        0.9,
    ]  # three bronze panes high and a dark spandrel under the roof (Wikimedia 11094269004, Street View 50)
    curtain(m, "z", -1, ox, z0 + 0.15, z1 - 0.15, 0.2, rh, 18)  # south end
    curtain(m, "x", 1, z1, ox + 0.15, x0 - 0.15, 0.2, rh, 5)  # west (airside) face
    curtain(
        m, "x", -1, z0, ox + 0.15, x0 - 0.15, 0.2, rh, 5
    )  # east (landside) face: the glazing goes round to the back
    m.box(ox - 0.4, x0, 7.6, 7.9, z0 - 0.4, z1 + 0.4, DGREY)
    m.box(
        ox - 1.8, ox, 3.1, 3.4, -(D / 2) + 14.0, -(D / 2) + 22.0, DGREY
    )  # entrance canopy on the south end
    # "5" roundels (user, 2026-10-21): airside on the cream band beside the door header at the south corner; landside high at the south end
    # of the east wall next to the offices, as in Street View 2010 (h5-office-50 / 51)
    number_disc(m, x0 + 2.2, 7.4, z1, (0, 1), 0.85, "5")
    number_disc(m, x0 + 3.2, 7.4, z0, (0, -1), 0.85, "5")
    # landside (east, -Z), Street View 48 / 49 (2012): plain ribbed wall with a few small wall packs, and a low dark-grey annex at the north end
    # (+X) with a grey man door and two round vents; a second man door near the south end beside the office
    m.box(x1 - 12.0, x1, 0, 4.2, z0 - 4.5, z0, DGREY)
    m.box(x1 - 12.2, x1, 4.2, 4.45, z0 - 4.7, z0, DARK)
    m.box(x1 - 7.2, x1 - 6.0, 0, 2.1, z0 - 4.58, z0 - 4.5, GREY)
    m.box(x1 - 7.4, x1 - 5.8, 2.1, 2.3, z0 - 4.7, z0 - 4.5, DARK)
    for vx in (x1 - 10.0, x1 - 8.4):
        m.box(vx - 0.4, vx + 0.4, 4.45, 5.15, z0 - 3.4, z0 - 2.6, GREY)
    m.box(x0 + 5.0, x0 + 6.2, 0, 2.1, z0 - 0.08, z0, GREY)
    m.box(x0 + 4.9, x0 + 6.3, 2.1, 2.25, z0 - 0.12, z0, DARK)
    roof_vents(m, [(0, -8), (0, 8), (0, 0)], wh + rise)
    m.mirror_x()
    return m


# Hangar 6 -----------------------------------------------------------------------------------
def hangar6():
    """White hangar in two parts (2017 zoom-20 aerial): a taller west hall across the whole airside front (44 m N-S, 7 m eave) with the
    sliding doors facing the runway, a lower white-roofed main part behind it on 109 St (36.5 x 25.3 m, 5.6 m eave, ridge E-W), and a low
    ribbed annex along the south side of that part with a blue door.  Green north wall, navy trim, "6" roundels airside and high on the
    east gable.  Heights from the shadows (+-10 %).  Frame: heading 270, +X = north, +Z = west; origin at the centre of the 44.3 x 41.7 m plan.
    """
    m = fmesh()
    W, D = 44.3, 41.7
    x0, x1, z0, z1 = -W / 2, W / 2, -D / 2, D / 2
    zs = 4.45  # line between the two parts
    xm = -14.35  # south wall of the main part = north side of the annex
    # west hall: blue-grey roof, ridge E-W over the middle of the door front
    wh, rise = 7.0, 1.1
    m.box(x0, x1, 0, wh, zs, z1, RWHITE, top=False)
    m.box(x1, x1 + 0.06, 0, wh - 0.4, zs, z1, GREEN, top=False)
    m.gable(x0, x1, wh, rise, zs, z1, along_z=True, sw_roof=RBLUE, sw_wall=RWHITE)
    for x in (x0 - 0.12, x1):
        m.box(x, x + 0.12, wh - 0.4, wh + 0.05, zs, z1, NAVY)
    xs = [-15.0 + 7.5 * i for i in range(5)]
    m.box(-15.4, 15.4, 0, 6.0, z1, z1 + 0.04, DARK)
    leaves(m, z1, xs, 0, 5.8, RWHITE, post=DGREY)
    m.box(-15.4, 15.4, 5.8, 6.2, z1, z1 + 0.4, DGREY)
    number_disc(
        m, 18.6, 5.4, z1, (0, 1), 0.95, "6"
    )  # beside the door (user, 2026-10-21)
    for k in range(5):  # tall dark strips in the south face
        m.window((-1, 0, 0), (x0, 1.0, zs + 2.2 + 3.0 * k), (0, 0, 1), 0.9, 4.6)
    # main part, white roof; its walls stop at the hall
    eh, er = 5.6, 1.0
    m.box(xm, x1 - 0.12, 0, eh, z0, zs, RWHITE, top=False)
    m.box(x1 - 0.12, x1 - 0.06, 0, eh - 0.4, z0, zs, GREEN, top=False)
    m.gable(xm, x1 - 0.12, eh, er, z0, zs, along_z=True, sw_roof=RWHITE, sw_wall=RWHITE)
    m.box(x1 - 0.12, x1, eh - 0.4, eh + 0.05, z0, zs - 0.05, NAVY)
    m.box(xm - 0.12, xm, eh - 0.4, eh + 0.05, z0, zs - 0.05, NAVY)
    xg = (xm + x1 - 0.12) / 2
    for xe in (xm, x1 - 0.12):  # navy trim up the east gable
        _bar_xy(m, xe, eh - 0.1, xg, eh + er - 0.1, z0 - 0.12, z0, 0.14, NAVY)
    number_disc(m, x1 - 3.2, 4.5, z0, (0, -1), 0.95, "6")
    rows_z(m, -1, z0, xm + 2.0, x1 - 6.0, 1.3, 5, 1.8, 1.2)
    door_z(m, -1, z0, x1 - 4.0, 1.0, 2.1, leaf=NAVY)
    m.box(xg - 4.0, xg + 4.0, 3.2, 4.1, z0 - 0.08, z0, NAVY)  # company sign
    rows_x(m, 1, x1 - 0.06, z0 + 2.0, zs - 2.0, 3.2, 5, 1.6, 1.0)
    # south annex: single slope down from the main part's wall
    ax0 = -21.25
    c = ((ax0 + xm) / 2, 1.5, (z0 + zs) / 2)
    ys = lambda x: 3.6 + (4.2 - 3.6) * (x - ax0) / (xm - ax0)
    prof = [(ax0, 0.0), (xm, 0.0), (xm, ys(xm)), (ax0, ys(ax0))]
    for z in (z0 + 0.1, zs):
        m.poly([(x, y, z) for x, y in prof], RWHITE, c)
    m.poly(
        [(ax0, 0, z0 + 0.1), (ax0, 0, zs), (ax0, 3.6, zs), (ax0, 3.6, z0 + 0.1)],
        RWHITE,
        c,
    )
    m.poly(
        [
            (ax0 - 0.2, 3.62, z0),
            (xm, 4.24, z0),
            (xm, 4.24, zs),
            (ax0 - 0.2, 3.62, zs),
        ],
        ACGREY,
        c,
    )
    m.box(ax0 - 0.22, ax0 - 0.02, 3.35, 3.6, z0, zs, NAVY)
    m.box(ax0 - 0.1, ax0, 0, 2.3, -9.0, -7.8, BLUE)
    rows_x(m, -1, ax0, z0 + 2.0, -10.0, 1.2, 3, 1.4, 1.0)
    rows_x(m, -1, ax0, -6.5, zs - 1.0, 1.2, 3, 1.4, 1.0)
    roof_vents(m, [(0, 9.0), (0, 16.0)], wh + rise)
    roof_vents(m, [(xg, -14.0), (xg, -4.0)], eh + er)
    m.mirror_x()
    return m


# Hangar 7 -----------------------------------------------------------------------------------
def hangar7():
    """Steel-blue ribbed hangar; west gable end (heading 270) has a wide white two-tier sliding door with the "7" roundel on the
    blue wall beside it; darker slate-blue annex with awning at the east end.  OSM 325271251: 36.4 x 39.3 m.
    """
    m = fmesh()
    # 6.5 m eave and 1.5 m rise from the 2017 shadow (was 8.4 + 2.4), against the Twin Otter and the people in the photos
    W, D, wh, rise = 36.4, 39.3, 6.5, 1.5
    x0, x1, z0, z1 = -W / 2, W / 2, -D / 2, D / 2
    m.box(x0, x1, 0, wh, z0, z1, STEEL, top=False)
    m.gable(x0, x1, wh, rise, z0, z1, along_z=True, sw_roof=RBLUE, sw_wall=STEEL)
    for x in (x0 - 0.12, x1):
        m.box(x, x + 0.12, wh - 0.4, wh + 0.05, z0, z1, RWHITE)
    xs = [-8.0 + 6.0 * i for i in range(5)]
    m.box(-8.4, 16.4, 0, 6.0, z1, z1 + 0.05, DARK)
    leaves(m, z1, xs, 0, 5.8, RWHITE, post=DGREY)
    m.box(-8.4, 16.4, 5.8, 6.15, z1, z1 + 0.32, DGREY)
    m.box(
        -8.4, 16.4, 3.0, 3.15, z1 + 0.25, z1 + 0.3, DGREY
    )  # leaf joint between the two tiers
    number_disc(m, -13.2, 5.0, z1, (0, 1), 0.95, "7")
    # landside (z0 wall, 109 St), Street View 54-56 (2026-10-21 pass): the roundel sits high at the corner (+x); seven awning windows (1.3 x 1.0 m,
    # sill 3.9 m, small white awning over each): four left of the glazed entrance, three right; the entrance has a white awning and a blue/gold
    # crest sign over it, a window above the sign; one pale man door low at the left under the second window.  No annex on this wall: the two
    # white lean-tos stand on the adjacent +x wall (photo 56).  Positions measured along the wall with perspective corrected (+/- 1 m).
    number_disc(
        m, 14.0, 5.35, z0, (0, -1), 0.95, "7"
    )  # landside roundel high at the corner (Street View 54-56)
    for xc in (15.65, 10.55, 5.45, 1.1, -3.3, -5.5, -8.7):
        m.window((0, 0, -1), (xc - 0.65, 2.95, z0), (1, 0, 0), 1.3, 1.0)
        m.box(
            xc - 0.95, xc + 0.95, 4.1, 4.3, z0 - 0.5, z0 + 0.02, RWHITE
        )  # awning over the window (clear of the roundel above); heights scaled to the 6.5 m wall, 2026-12
    door_z(m, -1, z0, 13.1, 0.9, 2.1, leaf=DOORG, frame=WHITE)
    m.box(-0.6, 1.6, 0, 2.3, z0 - 0.12, z0, DGREY)  # entrance: glazed double door
    m.window((0, 0, -1), (-0.5, 0.1, z0), (1, 0, 0), 2.0, 2.1, frame=DGREY)
    m.box(-1.3, 2.5, 2.3, 2.6, z0 - 1.1, z0, RWHITE)  # entrance awning
    m.box(-1.2, 2.4, 2.75, 3.45, z0 - 0.08, z0, NAVY)  # crest sign
    m.box(-0.5, 1.7, 3.0, 3.2, z0 - 0.14, z0 - 0.08, YELLOW)
    for zz in (z0 + 9.0, z0 + 19.0):  # white lean-to annexes on the +x wall
        m.poly(
            [
                (x1, 3.8, zz),
                (x1, 3.8, zz + 5.5),
                (x1 + 3.2, 3.0, zz + 5.5),
                (x1 + 3.2, 3.0, zz),
            ],
            RWHITE,
            (x1 + 1, -4, zz + 2),
        )
        m.poly(
            [(x1, 3.8, zz), (x1 + 3.2, 3.0, zz), (x1 + 3.2, 0, zz), (x1, 0, zz)],
            RWHITE,
            (x1 + 1, 1, zz + 10),
        )
        m.poly(
            [
                (x1 + 3.2, 3.0, zz + 5.5),
                (x1, 3.8, zz + 5.5),
                (x1, 0, zz + 5.5),
                (x1 + 3.2, 0, zz + 5.5),
            ],
            RWHITE,
            (x1 + 1, 1, zz - 5),
        )
        m.box(x1 + 3.2, x1 + 3.3, 0, 3.0, zz, zz + 5.5, RWHITE)
        door_x(m, 1, x1 + 3.3, zz + 2.75, 0.9, 2.0, leaf=BLUE, frame=WHITE)
    roof_vents(m, [(0, -8), (0, 0), (0, 8)], wh + rise)
    m.mirror_x()
    return m


# Hangar 8 -----------------------------------------------------------------------------------
def hangar8():
    """Hangar 8, rebuilt 2026-12 from the 2017 zoom-20 aerial (release 784), Street View 44 / 45 / 57 / 59-61 (2012) and the Commons and
    Flickr photos: one hall over the full length, 38.2 m wide and 62.4 m long, low gable with the ridge N-S on a tan-grey gravel roof, and
    glazed sliding doors under a green-edged canopy across BOTH ends (the main one faces north; user, 2026-10-21: not the runway).  Two-storey
    flat-roofed wings run down both long sides, the hall's upper wall standing over them as a glazed clerestory.  Blocks close the four
    corners: the "8" roundel slab (11 m) with the taller plain tower behind it at the SE, an "8" block with a dark downpipe at the NW, lower
    ones at the SW and NE, and a tall narrow store standing out toward the street at the NE.  Landside from Street View 59: ground-floor
    windows and doors, a first-floor ribbon, the LAW OFFICE and AVIATION boards on the wing's roof edge, a one-storey skirt north of the
    middle.  Heights from the shadows: eave 9.2 m, ridge 12.4 m, wings 6.9 m.  OSM 325268698: 66.3 (N-S) x 52.9 m (E-W).
    Frame: heading 270, +X = north, +Z = west; the local helpers take (east, north) metres about the placement.
    """
    m = fmesh()
    m.frame = NAVY  # the window surrounds are navy in the photos
    m.night = 0.25
    E0, E1, S, N = -20.7, 17.5, -34.7, 27.7  # hall
    WW, WE = -26.3, 24.0  # outer faces of the west and east wings
    wh, rise, hw = 9.2, 3.2, 6.9

    def bx(e0, e1, y0, y1, n0, n1, sw, top=True):
        m.box(n0, n1, y0, y1, -e1, -e0, sw, top=top)

    def deck(e0, e1, n0, n1, y, sw):
        roof_deck(m, n0, n1, -e1, -e0, y, sw)

    # hall
    bx(E0, E1, 0, wh, S, N, RWHITE, top=False)
    m.gable(S, N, wh, rise, -E1, -E0, along_z=False, sw_roof=GRAVEL, sw_wall=RWHITE)
    er = (E0 + E1) / 2
    ytop = lambda e: wh + rise * (1 - abs(e - er) / ((E1 - E0) / 2))
    for x in (S - 0.1, N):  # white verge along both gables
        for e in (E0, E1):
            zc, yc = -(e + er) / 2, (ytop(e) + ytop(er)) / 2
            m.poly(
                [
                    (x + (0.1 if x > 0 else 0.0), ytop(e) - 0.35, -e),
                    (x + (0.1 if x > 0 else 0.0), ytop(er) - 0.35, -er),
                    (x + (0.1 if x > 0 else 0.0), ytop(er) + 0.06, -er),
                    (x + (0.1 if x > 0 else 0.0), ytop(e) + 0.06, -e),
                ],
                LROOF,
                (0.0, yc, zc),
            )
    # door walls at both ends: eight leaves, each two tiers of small panes in pale wire glass over a solid foot
    d0, d1, dh = E0 + 0.4, E1 - 0.4, 7.9
    es = [d0 + (d1 - d0) * i / 8 for i in range(9)]
    for f, xw, proj in ((1, N, 2.0), (-1, S, 1.0)):

        def face(e0, e1, y0, y1, o0, o1, sw, top=True):
            a, b = sorted((xw + f * o0, xw + f * o1))
            bx(e0, e1, y0, y1, a, b, sw, top=top)

        for a, b in zip(es[:-1], es[1:]):
            face(a + 0.04, b - 0.04, 0, dh, 0, 0.2, RWHITE)
            for y0, y1 in ((1.5, 3.9), (4.2, 7.6)):
                g0, g1 = a + 0.35, b - 0.35
                xg = xw + f * 0.23
                m.poly(
                    [(xg, y0, -g0), (xg, y0, -g1), (xg, y1, -g1), (xg, y1, -g0)],
                    SLATE if y0 > 4 else ACGREY,
                    (0.0, y0, -(a + b) / 2),
                    tex="glass",
                )
                xb = xw + f * 0.25
                rows = 3 if y0 < 4 else 4
                bars = [
                    (
                        g0,
                        g1,
                        y0 + (y1 - y0) * k / rows - 0.03,
                        y0 + (y1 - y0) * k / rows + 0.03,
                    )
                    for k in range(1, rows)
                ] + [
                    (
                        g0 + (g1 - g0) * k / 6 - 0.03,
                        g0 + (g1 - g0) * k / 6 + 0.03,
                        y0,
                        y1,
                    )
                    for k in range(1, 6)
                ]
                for k, (u0, u1, v0, v1) in enumerate(bars):
                    xk = xb + f * (0.01 if k < rows - 1 else 0.0)
                    m.poly(
                        [(xk, v0, -u0), (xk, v0, -u1), (xk, v1, -u1), (xk, v1, -u0)],
                        RWHITE,
                        (0.0, y0, -(a + b) / 2),
                    )
        for e in es[1:-1]:  # dark guide posts
            face(e - 0.09, e + 0.09, 0, dh + 0.1, 0, 0.34, DGREY)
        face(d0, d1, dh, dh + 0.45, 0, 0.45, GREY)  # track beam
        c = (xw + f * 0.3, dh, -er)
        xo = xw + f * proj
        m.poly(
            [
                (xw, wh + 0.15, -E0),
                (xw, wh + 0.15, -E1),
                (xo, 8.65, -E1),
                (xo, 8.65, -E0),
            ],
            METAL,
            (c[0], 5.0, c[2]),
        )
        m.poly(  # its underside
            [
                (xw, 8.45, -E0),
                (xw, 8.45, -E1),
                (xo, 8.35, -E1),
                (xo, 8.35, -E0),
            ],
            DGREY,
            (c[0], 20.0, c[2]),
        )
        face(E0, E1, 8.33, 8.7, proj, proj + 0.1, GREEN)  # fascia
    # two-storey wings: west (dark roof, two re-roofed patches) and east (white roof)
    bx(WW, E0, 0, hw, S + 3.7, N - 1.0, RWHITE, top=False)
    bx(E1, WE, 0, hw, S + 3.7, N, RWHITE, top=False)
    bx(WW - 0.15, E0, hw, hw + 0.2, S + 3.7, N, NAVY)
    bx(E1, WE + 0.15, hw, hw + 0.2, S + 3.7, N, NAVY)
    deck(WW + 0.05, E0 - 0.05, S + 3.7, -14.3, hw + 0.2, DGREY)
    deck(WW + 0.05, E0 - 0.05, -14.3, -4.2, hw + 0.2, METAL)
    deck(WW + 0.05, E0 - 0.05, -4.2, N, hw + 0.2, DGREY)
    deck(E1 + 0.05, E1 + 2.0, S + 3.7, N, hw + 0.2, DGREY)
    deck(E1 + 2.0, WE - 0.05, S + 3.7, N, hw + 0.2, RWHITE)
    # clerestory in the hall's side walls over the wings
    for sgn, xp in ((-1, -E1), (1, -E0)):
        rows_z(m, sgn, xp, S + 5.0, N - 1.0, 7.45, 22, 2.35, 1.35)
    # corner blocks.  SE: the roundel slab on the street and the plain tower behind it
    bx(20.7, WE + 0.1, 0, 11.0, S - 0.5, S + 3.7, RWHITE)
    bx(20.6, WE + 0.2, 11.0, 11.2, S - 0.6, S + 3.8, DGREY)
    bx(17.0, 20.7, 0, 13.2, S - 0.5, S + 4.6, RWHITE)
    bx(16.9, 20.8, 13.2, 13.4, S - 0.6, S + 4.7, DGREY)
    for e, n in ((17.9, S + 0.6), (19.6, S + 0.6), (17.9, S + 3.0), (19.6, S + 3.0)):
        deck(e - 0.6, e + 0.6, n - 0.8, n + 0.8, 13.4, DARK)  # its four roof openings
    m.box(S + 0.4, S + 3.0, 6.5, 6.6, -WE - 0.16, -WE - 0.1, GREY)
    number_disc(m, S + 1.6, 9.5, -WE - 0.1, (0, -1), 0.8, "8")
    m.window((0, 0, -1), (S + 1.1, 4.0, -WE - 0.1), (1, 0, 0), 0.9, 2.2)
    m.window((-1, 0, 0), (S - 0.5, 4.2, -23.2), (0, 0, 1), 1.0, 1.8)
    m.window((-1, 0, 0), (S - 0.5, 4.2, -21.9), (0, 0, 1), 0.9, 1.8)
    # SW
    bx(WW, E0 - 0.02, 0, 8.3, S - 0.5, S + 3.7, RWHITE)
    bx(WW - 0.1, E0, 8.3, 8.5, S - 0.6, S + 3.8, DGREY)
    # NW: roundel on the airside face, dark downpipe beside it
    bx(WW, E0 + 0.4, 0, 9.7, N - 1.0, N + 2.0, RWHITE)
    bx(WW - 0.1, E0 + 0.5, 9.7, 9.9, N - 1.1, N + 2.1, DGREY)
    number_disc(m, N + 0.5, 8.2, -WW, (0, 1), 1.0, "8")
    m.box(N - 1.5, N - 1.05, 0, 9.9, -WW, -WW + 0.4, DARK)
    # NE, and the tall narrow store toward the street
    bx(E1 - 0.4, WE - 0.1, 0, 9.7, N - 1.0, N + 2.0, RWHITE)
    bx(E1 - 0.5, WE, 9.7, 9.9, N - 1.1, N + 2.1, DGREY)
    bx(WE - 0.1, 28.7, 0, 6.5, N - 0.2, N + 3.0, RWHITE)
    bx(WE, 28.8, 6.5, 6.7, N - 0.3, N + 3.1, DGREY)
    m.window((0, 0, -1), (N + 0.9, 3.6, -28.7), (1, 0, 0), 0.9, 1.5)
    # landside (east) wall
    zl = -WE
    sk0, sk1 = -7.0, 5.0  # the skirt
    for n, w, h, y in (
        (-30.0, 2.2, 1.7, 1.1),
        (-22.6, 4.2, 1.5, 1.2),
        (-13.6, 2.2, 1.7, 1.1),
        (7.0, 2.2, 1.7, 1.1),
        (13.6, 3.6, 1.7, 1.1),
        (20.4, 3.6, 1.7, 1.1),
    ):
        m.window((0, 0, -1), (n, y, zl), (1, 0, 0), w, h)
    door_z(m, -1, zl, -25.6, 1.0, 2.2, leaf=NAVY)
    door_z(m, -1, zl, -16.4, 1.6, 2.3, leaf=DGREY, frame=NAVY)
    door_z(m, -1, zl, 11.0, 1.1, 2.2, leaf=NAVY)
    m.box(10.2, 11.8, 2.75, 3.3, zl - 0.12, zl, GREEN)  # small sign over the north door
    rows_z(m, -1, zl, S + 4.4, N - 1.6, 4.0, 22, 2.35, 1.9)  # first-floor ribbon
    m.box(S + 3.7, N - 1.0, 3.7, 3.82, zl - 0.06, zl, NAVY)
    m.box(sk0, sk1, 0, 3.2, zl - 2.8, zl, RWHITE)
    m.box(sk0 - 0.1, sk1 + 0.1, 3.2, 3.4, zl - 2.9, zl, METAL)
    m.window((0, 0, -1), (-5.6, 1.1, zl - 2.8), (1, 0, 0), 2.2, 1.4)
    door_z(m, -1, zl - 2.8, 0.2, 1.0, 2.1, leaf=DGREY)
    door_z(m, -1, zl - 2.8, 3.4, 1.0, 2.1, leaf=DGREY)
    m.box(-1.0, 0.8, 3.4, 4.0, zl - 1.8, zl - 0.6, GREY)  # unit on its roof
    for n in (-17.6, -9.0, 9.7, 18.5):
        m.box(n - 0.08, n + 0.08, 0, hw, zl - 0.14, zl, GREY)  # downpipes
    # LAW OFFICE and AVIATION boards on the roof edge, next to the tower
    for sx, sw_, sh_, v0, v1 in (
        (S + 6.6, 5.0, 0.8, 0.0, 0.5),
        (S + 12.0, 4.4, 0.65, 0.5, 1.0),
    ):
        yb = hw + 0.28 + sh_ / 2
        m.box(
            sx - sw_ / 2 - 0.06,
            sx + sw_ / 2 + 0.06,
            hw + 0.2,
            yb + sh_ / 2 + 0.06,
            zl - 0.1,
            zl + 0.05,
            GREY,
        )
        rect_sign(m, sx, yb, zl - 0.13, (0, -1), sw_, sh_, "lawoffice", v0, v1)
    # airside (west) wall
    zw = -WW
    rows_z(m, 1, zw, S + 4.4, N - 2.4, 4.0, 14, 2.2, 1.7)
    for n in (-28.0, -21.0, -8.0, 1.0, 14.0, 20.5):
        m.window((0, 0, 1), (n, 1.1, zw), (1, 0, 0), 2.0, 1.5)
    for n in (-15.0, 8.0):
        door_z(m, 1, zw, n, 1.0, 2.2, leaf=NAVY)
    m.box(S + 3.7, N - 1.6, 3.7, 3.82, zw, zw + 0.06, NAVY)
    # on the hall roof: a brick flue and a vent by the ridge
    yr = ytop(-14.0)
    bx(-15.0, -13.0, yr - 0.6, yr + 1.0, -1.4, 0.6, BRICKD)
    roof_vents(m, [(-4.2, -er)], wh + rise - 0.05)
    m.mirror_x()
    return m


# Hangar 3, the dark-blue hangar, Hangar 20 (Esso), Hangar 40 (Canadian Helicopters) ----------------
def parapet(m, x0, x1, z0, z1, y0, y1, t, sw):
    """Four thin boxes round a rectangle (flat-roof parapet / fascia band), outer size x0..x1, z0..z1."""
    m.box(x0, x1, y0, y1, z0, z0 + t, sw)
    m.box(x0, x1, y0, y1, z1 - t, z1, sw)
    m.box(x0, x0 + t, y0, y1, z0 + t, z1 - t, sw)
    m.box(x1 - t, x1, y0, y1, z0 + t, z1 - t, sw)


def hangar3():
    """Hangar 3: long low flat-roofed building of painted pale-blue block (heading 90, landside long wall faces 109 St).  Dark-blue fascia with
    a red line below it, cream roller doors, tall window columns, a blank-fronted bump, the "3" roundel beside the south door (Street View
    38-45, 2007-2014, 3 109 St NW).  Re-measured 2026-12 on the 2017 zoom-20 aerial: 75.0 x 18.3 m plus a 10 x 6.2 m bump, one height
    throughout, 4.6 m from the shadow and the roller doors (the old 81.6 x 25.7 m, 8.2 m high plan had traced the shadow as well).
    Model x = south (viewer-left from the landside).
    """
    m = fmesh()
    m.night = 0.2
    L, D, H = 75.0, 18.3, 4.6
    x0, x1, z0, z1 = -L / 2, L / 2, -D / 2, D / 2
    bx0, bx1, bz = -18.0, -8.0, z1 + 6.2  # the bump
    m.box(x0, x1, 0, H, z0, z1, PBFLAT, top=False)
    m.box(bx0, bx1, 0, H, z1, bz, PBFLAT, top=False)
    # fascia as slabs under the roof decks; the bump's stands 3 cm higher, so the two tops do not share a plane where they meet
    for a, b, c, d, t in (
        (x0 - 0.1, x1 + 0.1, z0 - 0.1, z1 + 0.1, H + 0.1),
        (bx0 - 0.1, bx1 + 0.1, z1 - 0.3, bz + 0.1, H + 0.13),
    ):
        m.box(a, b, H - 0.4, t, c, d, NAVY)
        m.box(a + 0.05, b - 0.05, H - 0.62, H - 0.5, c + 0.05, d - 0.05, RED)
    roof_deck(m, x0 + 0.2, 9.0, z0 + 0.2, z1 - 0.4, H + 0.1, METAL)
    roof_deck(m, 9.0, x1 - 0.2, z0 + 0.2, z1 - 0.4, H + 0.1, ACGREY)  # newer south half
    roof_deck(m, bx0 + 0.2, bx1 - 0.2, z1 - 0.1, bz - 0.2, H + 0.13, METAL)

    def column(x, w=1.3):
        """Tall window: teal-framed glass from knee height to the red line, on a white sill."""
        m.window((0, 0, 1), (x - w / 2, 0.45, z1), (1, 0, 0), w, 3.3, frame=TEAL)

    def roller(xc, w, h, band=False):
        m.box(xc - w / 2 - 0.2, xc + w / 2 + 0.2, 0, h + 0.15, z1, z1 + 0.1, WHITE)
        m.box(xc - w / 2, xc + w / 2, 0, h, z1 + 0.1, z1 + 0.18, CREAM)
        if band:
            m.window(
                (0, 0, 1), (xc - w / 2 + 0.5, 1.1, z1 + 0.18), (1, 0, 0), w - 1.0, 0.45
            )
        for x in (xc - w / 2 - 0.5, xc + w / 2 + 0.35):  # red bollards
            m.box(x, x + 0.15, 0, 1.1, z1 + 0.5, z1 + 0.65, RED)

    # landside (+Z, east) wall, south to north
    roller(33.7, 4.6, 3.5, band=True)
    number_disc(m, 29.6, 3.0, z1, (0, 1), 0.75, "3")
    for x in (27.2, 25.2):
        column(x)
    for x in (21.0, 17.0, 13.0, 9.0):
        m.window((0, 0, 1), (x - 0.8, 1.5, z1), (1, 0, 0), 1.6, 1.1)
    door_z(m, 1, z1, 15.0, 1.0, 2.1, leaf=BLUE)
    door_z(m, 1, z1, 6.0, 1.0, 2.1, leaf=BLUE)
    roller(-2.0, 4.2, 3.4)
    for x in (-19.6, -22.2, -24.8):
        column(x)
    roller(-29.6, 4.4, 3.4)
    column(-34.0)
    door_z(m, 1, z1, -36.0, 0.9, 2.1, leaf=BLUE)
    # the bump's street face is blank block with a small hatch; windows in its north side
    m.box(-11.2, -10.3, 1.3, 2.3, bz, bz + 0.05, LROOF)
    m.window((-1, 0, 0), (bx0, 0.45, z1 + 1.2), (0, 0, 1), 1.3, 3.3, frame=TEAL)
    m.window((-1, 0, 0), (bx0, 0.45, z1 + 3.6), (0, 0, 1), 1.3, 3.3, frame=TEAL)
    # north end wall
    m.window((-1, 0, 0), (x0, 0.45, 4.0), (0, 0, 1), 1.3, 3.3, frame=TEAL)
    rows_x(m, -1, x0, -8.0, 2.0, 1.5, 2, 1.6, 1.1)
    # airside (-Z, west) wall: no photo, doors and windows kept generic
    for xd in (-20.0, 7.0):
        m.box(xd, xd + 1.1, 0, 2.1, z0 - 0.1, z0, DGREY)
    for xr in (-8.0, 24.0):
        m.box(xr, xr + 4.2, 0, 3.4, z0 - 0.12, z0, CREAM)
        m.box(xr - 0.15, xr + 4.35, 3.4, 3.55, z0 - 0.18, z0, DGREY)
    m.keepout(-20.5, 28.7, 0, 3.6, z0 - 0.5, z0 + 0.5)
    rows_z(m, -1, z0, -36.0, 36.0, 1.6, 12, 1.6, 1.1)
    for x, z, w in ((26.0, -2.0, 1.6), (4.0, 1.5, 1.2), (-22.0, 0.5, 1.6)):
        m.box(x - w, x + w, H + 0.16, H + 1.1, z - 0.9, z + 0.9, GREY)  # roof units
    roof_vents(m, [(30, 4), (14, -4), (-8, 3), (-30, -3)], H + 0.16)
    m.mirror_x()
    return m


def hangar3_annex():
    """Tan concrete-block annex off the south end of Hangar 3 (heading 90): 16.2 x 6.7 m, 3.8 m high with a pale coping (2017 zoom-20
    aerial and shadow; it was drawn 13 m deep), two service cabinets on the street face, the brown double gate in the gap to Hangar 3
    (Street View 43, 2012).  +X = south."""
    m = fmesh()
    L, D, h = 16.2, 6.7, 3.8
    x0, x1, z0, z1 = -L / 2, L / 2, -D / 2, D / 2
    m.box(x0, x1, 0, h, z0, z1, TANBLK, top=False)
    m.box(x0 - 0.1, x1 + 0.1, h - 0.7, h + 0.15, z0 - 0.1, z1 + 0.1, BEIGE)  # coping
    roof_deck(m, x0 + 0.25, x1 - 0.25, z0 + 0.25, z1 - 0.25, h + 0.15, GRAVEL)
    for x in (-1.6, 3.2):  # cabinets
        m.box(x - 0.9, x + 0.9, 0.35, 1.25, z1, z1 + 0.45, LROOF)
    m.box(x0 - 1.7, x0, 0, 2.4, z1 - 1.0, z1 - 0.85, BRONZE)  # brown gate
    m.box(x0 - 0.9, x0 - 0.8, 0, 2.5, z1 - 1.05, z1 - 0.8, DGREY)
    m.box(x1 - 1.4, x1 + 1.0, 0, 1.0, z0 - 1.2, z0, GREY)  # steps at the SW corner
    door_z(m, -1, z0, 0.0, 1.0, 2.1, leaf=DGREY)
    roof_vents(m, [(-4.0, 0.0), (5.0, 1.0)], h + 0.2)
    m.mirror_x()
    return m


def bluehangar():
    """Low dark-blue gabled hangar north of Hangar 3 (5 109 St NW; Street View 33-38, 2007-2014): cobalt ribbed side walls, light
    grey-green metal roof, white south gable with a white roller door, a lean-to on the west side, a small blue hood on the east (street)
    wall and two vent pipes near the ridge.  15.6 x 24.7 m, 3.6 m eave, 5.4 m ridge from the 2017 zoom-20 aerial and its shadow (was
    20.7 m wide and 9.5 m high).  Frame: heading 180, +Z = south (the door end), +X = west.
    """
    m = fmesh()
    W, D, wh, rise = 15.6, 24.7, 3.6, 1.8
    x0, x1, z0, z1 = -W / 2, W / 2, -D / 2, D / 2
    m.box(x0, x1, 0, wh, z0, z1, COBALT, top=False)
    m.gable(
        x0 - 0.3,
        x1 + 0.3,
        wh,
        rise,
        z0 - 0.2,
        z1 + 0.2,
        along_z=True,
        sw_roof=RGREEN,
        sw_wall=COBALT,
    )
    m.box(x0, x1, 0, wh, z1, z1 + 0.06, RWHITE, top=False)
    m.poly(
        [
            (x0 - 0.3, wh, z1 + 0.26),
            (x1 + 0.3, wh, z1 + 0.26),
            (0.0, wh + rise, z1 + 0.26),
        ],
        RWHITE,
        (0.0, wh - 1, z1 - 2),
    )
    m.box(x0 - 0.3, x1 + 0.3, wh - 0.12, wh, z1, z1 + 0.26, RWHITE)
    # roller door with depth (user, 2026-10-21): the leaf sits behind projecting jambs and a header beam, with ribs and a bottom rail
    dw, dh = 2.3, 3.0
    m.box(-dw, dw, 0, dh, z1 + 0.06, z1 + 0.2, WHITE)
    for k in range(1, 5):
        m.box(-dw, dw, k * 0.6 - 0.03, k * 0.6 + 0.03, z1 + 0.2, z1 + 0.26, GREY)
    for jx0, jx1 in ((-dw - 0.3, -dw), (dw, dw + 0.3)):
        m.box(jx0, jx1, 0, dh + 0.3, z1 + 0.06, z1 + 0.38, DGREY)
    m.box(-dw, dw, dh, dh + 0.3, z1 + 0.06, z1 + 0.42, DGREY)
    door_z(m, 1, z1 + 0.06, 5.4, 0.9, 2.1, leaf=COBALT)
    # west lean-to, over the southern 11.3 m
    _lean_to_x(m, 1.05, 12.35, x1, x1 + 4.7, 3.4, 2.5, COBALT, RGREEN)
    m.box(x0 - 0.9, x0, 1.9, 2.9, 7.6, 9.6, BLUE)  # hood on the street wall
    for zz in (-3.0, -1.5):
        m.box(-1.2, -0.95, wh + 1.0, wh + 3.0, zz, zz + 0.25, DGREY)
    m.mirror_x()
    return m


def tanbuilding():
    """Tan building in the yard west of the dark-blue hangar (Street View 2007 to 2014; 2017 zoom-20 aerial): 16.8 x 16.3 m, 5.4 m
    ribbed walls, near-flat charcoal roof, one tall white roller door in the south wall on a concrete pad.  Use unknown.  Frame: heading
    180, +Z = south, +X = west."""
    m = fmesh()
    W, D, wh, rise = 16.8, 16.3, 5.4, 0.5
    x0, x1, z0, z1 = -W / 2, W / 2, -D / 2, D / 2
    m.box(x0, x1, 0, wh, z0, z1, TAN, top=False)
    m.gable(x0, x1, wh, rise, z0, z1, along_z=True, sw_roof=DGREY, sw_wall=TAN)
    parapet(m, x0 - 0.1, x1 + 0.1, z0 - 0.1, z1 + 0.1, wh - 0.3, wh + 0.02, 0.1, BRONZE)
    dc, dw, dh = -1.2, 2.75, 4.5
    m.box(dc - dw, dc + dw, 0, dh, z1, z1 + 0.12, WHITE)
    for k in range(1, 6):
        yk = k * 0.75
        m.box(dc - dw, dc + dw, yk - 0.03, yk + 0.03, z1 + 0.12, z1 + 0.17, GREY)
    for jx in (dc - dw - 0.2, dc + dw):
        m.box(jx, jx + 0.2, 0, dh + 0.2, z1, z1 + 0.24, BRONZE)
    m.box(dc - dw, dc + dw, dh, dh + 0.2, z1, z1 + 0.24, BRONZE)
    door_z(m, 1, z1, 5.2, 1.0, 2.1, leaf=BRONZE, frame=TAN)
    m.box(dc - dw - 0.6, dc + dw + 0.6, 0, 0.06, z1, z1 + 5.0, GREY)  # door pad
    door_x(m, -1, x0, 3.0, 1.0, 2.1, leaf=BRONZE, frame=TAN)
    m.mirror_x()
    return m


def deicer_tank():
    """White ribbed plastic potassium acetate (runway de-icer) tank inside the 109 St fence, north of Hangar 3 (Street View 2010-04, gone by
    2012-06): 3.0 m long, 1.6 m across, lettered on both ends, lid and pipe near the north end.  Placed from three camera bearings.  The
    fence hides the base in the photos: the steel cradle is a guess.  Frame: heading 0, +Z = north.
    """
    m = Mesh()  # no siding or shingles on the plastic
    r, yc, n = 0.8, 1.55, 24
    c = (0.0, yc, 0.0)
    ring_at = lambda z, q: [(x, yc + y, z) for x, y in _circ(0, 0, q, n)]

    def band(z0, r0, z1, r1, centre=c):
        a, b = ring_at(z0, r0), ring_at(z1, r1)
        for i in range(n):
            j = (i + 1) % n
            m.poly([a[i], a[j], b[j], b[i]], WHITE, centre)
            if r0 == r1:  # smooth round the barrel
                m.nrm[-4:] = [(x / r0, (y - yc) / r0, 0.0) for x, y, _ in m.pos[-4:]]

    band(-1.28, r, 1.28, r)
    for s in (1, -1):
        band(s * 1.28, r, s * 1.42, 0.74)
        band(s * 1.42, 0.74, s * 1.5, 0.6)
        ux = -s  # reading direction seen from outside, as in number_disc
        m.poly(
            ring_at(s * 1.5, 0.6),
            WHITE,
            c,
            tex="roundels",
            uvs=[
                ((0.5 + 0.46 * ux * x / 0.6) / 8, (3.5 - 0.46 * y / 0.6) / 4)
                for x, y in _circ(0, 0, 0.6, n)
            ],
        )
    for k in range(7):  # moulded ribs
        z = -1.14 + k * 0.38
        for s in (1, -1):
            band(z + s * 0.03, r - 0.01, z + s * 0.015, r + 0.025, (0.0, yc, z))
        band(z - 0.015, r + 0.025, z + 0.015, r + 0.025)
    # filler neck with a black lid, and the brown pipe elbow beside it
    prism(m, _circ(0, 0.6, 0.36, 16), yc + r - 0.12, yc + r + 0.14, WHITE)
    prism(m, _circ(0, 0.6, 0.27, 16), yc + r + 0.14, yc + r + 0.2, DARK)
    m.box(-0.05, 0.05, yc + r - 0.05, yc + r + 0.2, 1.05, 1.15, BRONZE)
    # cradle: two saddles on skids
    for z in (-0.95, 0.95):
        m.box(-0.7, 0.7, 0.12, yc - 0.45, z - 0.06, z + 0.06, DGREY)
    for x in (-0.55, 0.55):
        m.box(x - 0.06, x + 0.06, 0, 0.12, -1.4, 1.4, DGREY)
    m.mirror_x()
    return m


def radio_masts():
    """The three red and white lattice masts and the equipment shelter in the fenced compound by the airside road (Street View 41, 2007;
    positions from the 2017 zoom-20 aerial, heights scaled on the shelter in the photo).  (east, north) metres about the compound.
    """
    m = Mesh(textured=True)
    lattice_mast(m, -2.0, -12.5, 20.0, 0.3, 20.0 / 7)
    m.box(-2.03, -1.97, 20.0, 23.0, -12.53, -12.47, WHITE)
    lattice_mast(m, -1.5, 1.5, 13.0, 0.22, 13.0 / 7)
    m.box(-1.53, -1.47, 13.0, 15.0, 1.47, 1.53, WHITE)
    # north mast: antenna platform with a railing and four whips
    lattice_mast(m, 0.0, 18.0, 12.4, 0.4, 12.4 / 7)
    m.box(-1.3, 1.3, 12.4, 12.55, 16.7, 19.3, RED)
    rail_ring(m, [(-1.3, 16.7), (1.3, 16.7), (1.3, 19.3), (-1.3, 19.3)], 13.6, RED)
    for x, z in ((-1.3, 16.7), (1.3, 16.7), (1.3, 19.3), (-1.3, 19.3)):
        m.box(x - 0.05, x + 0.05, 12.5, 16.6, z - 0.05, z + 0.05, WHITE)
    # equipment shelter: white ribbed box on skids
    m.box(7.3, 10.7, 0.25, 3.0, -5.5, 5.5, RWHITE)
    for z in (-4.0, 0.0, 4.0):
        m.box(7.4, 10.6, 0, 0.25, z - 0.2, z + 0.2, DGREY)
    door_x(m, -1, 7.3, 3.6, 0.9, 2.0, leaf=GREY, y0=0.25)
    m.box(10.7, 11.3, 1.2, 2.0, -1.0, 0.0, GREY)  # air conditioner
    m.mirror_x()
    return m


def _circ(cx, cz, r, n=24, a0=0.0, a1=360.0):
    """Points (x, z) on a circle (or an arc a0..a1 in degrees, measured from +x toward +z; the full circle leaves out the repeat)."""
    k = n if a1 - a0 >= 360.0 else n + 1
    return [
        (
            cx + r * math.cos(math.radians(a0 + (a1 - a0) * i / n)),
            cz + r * math.sin(math.radians(a0 + (a1 - a0) * i / n)),
        )
        for i in range(k)
    ]


def _xy_slab(m, pts, z0, z1, sw):
    """A convex outline in the (x, y) plane extruded along z from z0 to z1 (a raised parapet, an arched gable)."""
    c = (
        sum(p[0] for p in pts) / len(pts),
        sum(p[1] for p in pts) / len(pts),
        (z0 + z1) / 2,
    )
    for z in (z0, z1):
        m.poly([(x, y, z) for x, y in pts], sw, c)
    for (xa, ya), (xb, yb) in zip(pts, pts[1:] + pts[:1]):
        m.poly([(xa, ya, z0), (xb, yb, z0), (xb, yb, z1), (xa, ya, z1)], sw, c)


def hangar19():
    """Hangar 19 = the General Aviation Centre, 77 Airport Rd (user, 2026-10-21; Commons EDMONTON_MUNI_(11094203585) and (11094283326), Street
    View 07-08 (2012), the airside end of the Hangar 18 video woodys_11395521785).  Rebuilt 2026-10-22 from the Esri Wayback 2014 imagery
    (zoom 17, 0.71 m/px, measuring only), which shows an 83 x 32 m plan, not the old symmetric 65 x 29 m box with a brick centre:
    - a two-storey red-brown brick block over the NW half and the whole airside depth (the roof casts a long shadow; 9.1 m to the parapet),
      with an open landscaped courtyard in front of it (trees in the aerial and the Commons photo).  On the courtyard face: a glazed ground
      floor, upper windows, a pinkish-tan stucco drum porch with a grey band and a railing on top, and above it a raised arched brick parapet
      carrying the arched GENERAL AVIATION CENTRE board (blue airliner).  A taller round brick stair tower on glazing at the courtyard's SE
      back corner (Street View 08) and a glazed slot at its NW corner; a blue "19" roundel high at the brick block's NW end (Street View 07/08);
    - a one-storey stucco wing on each side of the courtyard: the SE wing (two roof sections) has shop fronts with white mullions, a darker
      taupe fascia band with stepped raised panels and fascia signs (Street View 08); the NW wing ends in a D-shaped pavilion 25 m across
      (the round end in the aerial), the "77 Airport Rd." entrance: a curved stucco fascia over recessed glazing between two red columns;
    - airside (video): brick above a stucco ground floor on the SE part, an upper window band and a grey glazed panel.
    The landside "19" roundel was already on the model; the airside one (user, 2026-10-21) stays on the brick block.  Heading 232 (front faces SW
    to Airport Rd); origin at the plan centre; +x = NW."""
    m = fmesh()
    m.night = 0.3
    hb = 9.1  # brick parapet top
    bx0, bx1, bz0, bz1 = (
        -6.5,
        27.5,
        -16.0,
        -1.5,
    )  # brick block; its front (bz1) is the courtyard's back wall
    m.box(bx0, bx1, 0, hb - 0.5, bz0, bz1, BRICKD, top=False)
    roof_deck(m, bx0 + 0.3, bx1 - 0.3, bz0 + 0.3, bz1 - 0.3, hb - 0.5, GRAVEL)
    parapet(m, bx0, bx1, bz0, bz1, hb - 0.5, hb, 0.35, BRICKD)
    parapet(
        m, bx0 - 0.08, bx1 + 0.08, bz0 - 0.08, bz1 + 0.08, hb, hb + 0.1, 0.5, CREAM
    )  # coping
    # courtyard face: storefront glazing and doors on the ground floor, two upper window groups and a small window over the porch
    for xc, w, n in ((0.0, 3.8, 3), (10.4, 5.8, 4)):
        pane_z(m, 1, bz1, xc, 0.05, w, 2.45, cols=n, rows=1, sw=BRONZE)
        pane_z(m, 1, bz1, xc, 5.1, w, 1.65, cols=n, rows=1, sw=BRONZE)
    pane_z(m, 1, bz1, 5.0, 5.6, 1.3, 1.6, cols=1, rows=1, sw=BRONZE)
    # drum porch (5.6 m across), grey band, railing
    dr = _circ(5.0, bz1 + 1.0, 2.8)
    frustum(m, dr, 0.0, dr, 2.3, STUCCO)
    db = _circ(5.0, bz1 + 1.0, 2.84)
    frustum(m, db, 2.3, db, 2.8, DGREY)
    frustum(m, dr, 2.8, dr, 5.3, STUCCO)
    dc = _circ(5.0, bz1 + 1.0, 2.9)
    frustum(m, dc, 5.3, dc, 5.45, CREAM, top=True, bottom=True)
    rail_ring(m, _circ(5.0, bz1 + 1.0, 2.75, 16), 5.45 + 1.0, WHITE)
    # raised arched parapet and the arched GENERAL AVIATION CENTRE board (tex "gac", top half)
    arch = [(5.0 - 3.05, hb - 0.5), (5.0 + 3.05, hb - 0.5)] + [
        (
            5.0 + 3.05 * math.cos(math.radians(180 * k / 12)),
            hb + 0.25 + 0.65 * math.sin(math.radians(180 * k / 12)),
        )
        for k in range(13)
    ]
    sb, st, sa, c = 7.8, 9.25, 9.7, 2.85
    R = (c * c + (sa - st) ** 2) / (2 * (sa - st))
    t0 = math.asin(c / R)
    outline = [(-c, sb), (c, sb)] + [
        (
            R * math.sin(t0 * (1 - 2 * k / 12)),
            sa - R + R * math.cos(t0 * (1 - 2 * k / 12)),
        )
        for k in range(13)
    ]
    # the same board on the airside wall (user, 2026-10-22: the arch over the roof in the Hangar 18 video is a second board, not the back of this one)
    for zw, s in ((bz1, 1), (bz0, -1)):
        _xy_slab(m, arch, zw - 0.35 * s, zw, BRICKD)
        zs = zw + 0.12 * s
        m.poly(
            [(5.0 + u, y, zs) for u, y in outline],
            WHITE,
            (5.0, 8.5, zs - s),
            tex="gac",
            uvs=[
                (0.5 - s * u / (2 * c), 0.5 * (sa - y) / (sa - sb)) for u, y in outline
            ],
        )
        m.box(
            5.0 - c - 0.1, 5.0 + c + 0.1, sb - 0.1, sb, min(zw, zs), max(zw, zs), DGREY
        )  # board edge under the sign
    # stair tower at the courtyard's SE back corner: glazed shaft, brick drum rising above the parapet
    st_ = _circ(-4.6, bz1 + 0.2, 2.5)
    frustum(m, st_, 0.0, st_, 7.2, SLATE)
    for y in (2.4, 4.8):
        sb_ = _circ(-4.6, bz1 + 0.2, 2.53)
        frustum(m, sb_, y, sb_, y + 0.15, DGREY)
    frustum(m, st_, 7.2, st_, hb + 1.0, BRICKD, top=True)
    frustum(
        m,
        _circ(-4.6, bz1 + 0.2, 2.6),
        hb + 1.0,
        _circ(-4.6, bz1 + 0.2, 2.6),
        hb + 1.1,
        CREAM,
        top=True,
    )
    # glazed slot at the courtyard's NW back corner
    m.box(13.6, 15.5, 0, hb - 0.6, bz1, bz1 + 0.9, SLATE)
    m.box(13.5, 15.5, hb - 0.6, hb - 0.4, bz1, bz1 + 1.0, DGREY)
    number_disc(
        m, 24.6, 7.3, bz1, (0, 1), 0.8, "19"
    )  # landside roundel high at the NW end, above the NW wing (Street View 07/08)
    # airside: stucco ground floor on the SE part, upper window band, grey glazed panel, doors; airside roundel
    m.box(bx0, 12.0, 0, 4.0, bz0 - 0.1, bz0, STUCCO)
    m.box(bx0, 12.0, 4.0, 4.15, bz0 - 0.18, bz0, CREAM)
    m.window((0, 0, -1), (-5.5, 5.3, bz0), (1, 0, 0), 15.0, 1.3)
    m.box(12.6, 20.4, 4.6, 7.0, bz0 - 0.12, bz0, SLATE)
    rows_z(m, -1, bz0 - 0.1, -5.0, 11.0, 1.2, 3, 2.4, 1.6)
    rows_z(m, -1, bz0, 20.8, 27.0, 5.3, 2, 2.0, 1.3)
    door_z(m, -1, bz0, 15.0, 1.0, 2.2, leaf=DGREY)
    door_z(m, -1, bz0, 24.0, 1.8, 2.4, leaf=DGREY)
    number_disc(m, 16.5, 8.0, bz0, (0, -1), 0.8, "19")
    rows_x(m, -1, bx0, -14.5, -5.0, 5.6, 3, 2.0, 1.3)  # SE end above the SE wing
    rows_x(m, 1, bx1, -15.5, -12.3, 5.6, 1, 2.0, 1.3)  # NW end, behind the pavilion
    for x0, x1, z0, z1 in (
        (0.0, 4.0, -12.0, -9.0),
        (16.0, 19.0, -10.0, -7.0),
        (22.0, 24.0, -14.0, -12.0),
    ):  # roof plant
        m.box(x0, x1, hb - 0.5, hb + 0.7, z0, z1, GREY)

    def low_wing(x0, x1, z0, z1):
        """One-storey stucco block: walls to 3.4 m, a taupe fascia band to 4.9 m, flat roof at 4.6 m."""
        m.box(x0, x1, 0, 3.4, z0, z1, STUCCO, top=False)
        parapet(m, x0 - 0.15, x1 + 0.15, z0 - 0.15, z1 + 0.15, 3.4, 4.9, 0.4, TAUPE)
        m.poly(
            [(x0, 4.6, z0), (x1, 4.6, z0), (x1, 4.6, z1), (x0, 4.6, z1)],
            GRAVEL,
            ((x0 + x1) / 2, 0.0, (z0 + z1) / 2),
        )

    # SE wing (two roof sections, the outer one 1.5 m further forward)
    low_wing(-24.5, bx0, -15.0, 14.0)
    low_wing(-41.5, -24.5, -15.0, 15.5)
    for xc in (-9.6, -14.0, -19.6):
        pane_z(m, 1, 14.0, xc, 0.15, 3.4, 2.9, cols=3, rows=2, sw=WHITE)
    for xc in (-28.0, -32.6, -38.0):
        pane_z(m, 1, 15.5, xc, 0.15, 3.4, 2.9, cols=3, rows=2, sw=WHITE)
    door_z(m, 1, 14.0, -22.6, 1.0, 2.3, leaf=DGREY)
    door_z(m, 1, 15.5, -35.3, 1.0, 2.3, leaf=DGREY)
    for x, zf in ((-21.0, 14.0), (-39.3, 15.5)):  # stepped raised fascia panels
        m.box(x - 2.2, x + 2.2, 4.9, 5.45, zf - 0.6, zf + 0.35, TAUPE)
        m.box(x - 1.4, x + 1.4, 5.45, 6.0, zf - 0.6, zf + 0.35, TAUPE)
    m.box(-15.2, -10.8, 3.75, 4.55, 14.15, 14.25, DGREY)  # fascia signs
    m.box(-34.8, -29.8, 3.75, 4.55, 15.65, 15.75, WHITE)
    rows_z(m, -1, -15.0, -40.0, -8.0, 1.2, 4, 2.0, 1.4)
    door_z(m, -1, -15.0, -25.5, 1.0, 2.2, leaf=DGREY)
    rows_x(m, -1, -41.5, -12.0, 13.0, 1.0, 3, 2.4, 1.6)
    rows_x(m, 1, bx0, 1.0, 12.5, 0.9, 2, 2.4, 2.0)  # into the courtyard
    m.box(-36.0, -33.0, 4.6, 5.6, -8.0, -5.0, GREY)
    # NW wing between the courtyard and the pavilion
    low_wing(15.5, 29.5, bz1, 15.5)
    m.box(27.5, 29.5, 0, 4.9, -12.0, bz1, STUCCO)
    pane_z(m, 1, 15.5, 24.6, 0.3, 5.6, 2.9, cols=6, rows=3, sw=BRONZE)
    door_z(m, 1, 15.5, 18.4, 1.0, 2.3, leaf=DGREY)
    rows_x(m, -1, 15.5, 1.0, 13.5, 0.9, 2, 2.4, 2.0)  # into the courtyard
    # D-shaped entrance pavilion, 6 m high: curved fascia over recessed glazing between two red columns, facing NW toward the car park
    pc, pz, pr, hd, ae, hw = 29.5, 0.5, 12.5, 6.0, 30.0, 16.0
    arc = _circ(pc, pz, pr, 24, -90.0, 90.0)
    m.poly([(x, hd, z) for x, z in arc], GREY, (pc + 5.0, 0.0, pz))
    m.poly(
        [(pc, 0.0, pz - pr), (pc, 0.0, pz + pr), (pc, hd, pz + pr), (pc, hd, pz - pr)],
        STUCCO,
        (pc + 1.0, hd / 2, pz),
    )  # back (chord) wall
    for (xa, za), (xb, zb) in zip(arc, arc[1:]):
        a = math.degrees(math.atan2((za + zb) / 2 - pz, (xa + xb) / 2 - pc))
        y0 = 3.7 if abs(a - ae) < hw else 0.0
        m.poly(
            [(xa, y0, za), (xb, y0, zb), (xb, hd, zb), (xa, hd, za)],
            STUCCO,
            (pc, hd / 2, pz),
        )
    ring_ = _circ(pc, pz, pr + 0.08, 24, -90.0, 90.0)
    for (xa, za), (xb, zb) in zip(ring_, ring_[1:]):
        m.poly(
            [(xa, hd, za), (xb, hd, zb), (xb, hd + 0.15, zb), (xa, hd + 0.15, za)],
            CREAM,
            (pc, hd / 2, pz),
        )
    m.poly([(x, hd + 0.15, z) for x, z in ring_], CREAM, (pc + 5.0, 0.0, pz))
    inner = _circ(pc, pz, pr - 1.6, 8, ae - hw, ae + hw)
    outer = _circ(pc, pz, pr, 8, ae - hw, ae + hw)
    for (xa, za), (xb, zb) in zip(inner, inner[1:]):
        m.poly(
            [(xa, 0.0, za), (xb, 0.0, zb), (xb, 3.7, zb), (xa, 3.7, za)],
            GLASS,
            (pc, 1.8, pz),
        )
    for i in range(8):
        m.poly(
            [
                (inner[i][0], 3.7, inner[i][1]),
                (inner[i + 1][0], 3.7, inner[i + 1][1]),
                (outer[i + 1][0], 3.7, outer[i + 1][1]),
                (outer[i][0], 3.7, outer[i][1]),
            ],
            CREAM,
            (
                pc + (pr - 0.8) * math.cos(math.radians(ae)),
                9.0,
                pz + (pr - 0.8) * math.sin(math.radians(ae)),
            ),
        )
    for i, a in (
        (0, ae - hw - 8.0),
        (8, ae + hw + 8.0),
    ):  # side returns of the recess, facing into it
        m.poly(
            [
                (inner[i][0], 0.0, inner[i][1]),
                (outer[i][0], 0.0, outer[i][1]),
                (outer[i][0], 3.7, outer[i][1]),
                (inner[i][0], 3.7, inner[i][1]),
            ],
            STUCCO,
            (
                pc + (pr - 0.8) * math.cos(math.radians(a)),
                1.8,
                pz + (pr - 0.8) * math.sin(math.radians(a)),
            ),
        )
    for k in range(1, 8):  # mullions in the recessed glazing
        x, z = inner[k]
        m.box(x - 0.05, x + 0.05, 0.0, 3.7, z - 0.05, z + 0.05, BRONZE)
    for a in (ae - 10.0, ae + 10.0):  # red columns
        col = _circ(
            pc + (pr - 0.5) * math.cos(math.radians(a)),
            pz + (pr - 0.5) * math.sin(math.radians(a)),
            0.35,
            12,
        )
        frustum(m, col, 0.0, col, 3.7, RED)
    ang = math.radians(ae)
    rect_sign(
        m,
        pc + (pr + 0.2) * math.cos(ang),
        4.85,
        pz + (pr + 0.2) * math.sin(ang),
        (math.cos(ang), math.sin(ang)),
        4.0,
        0.56,
        "gac",
        0.5,
        1.0,
    )
    band = _circ(pc, pz, pr + 0.04, 8, ae + hw, 90.0)
    for (xa, za), (xb, zb) in zip(
        band, band[1:]
    ):  # grey band right of the entrance (Commons 11094283326)
        m.poly(
            [(xa, 3.0, za), (xb, 3.0, zb), (xb, 3.45, zb), (xa, 3.45, za)],
            DGREY,
            (pc, 3.2, pz),
        )
    # brick stub wall off the pavilion's NW side with an Esso oval, then a chain-link gate to the Esso building (Street View 2012, 802 Airport Rd;
    # user, 2026-10-22: the faded oval is shown in its proper colours, as on Hangar 20).  Hangar 20's SE wall is about x 58 in this frame.
    wz, wx0, wx1 = -6.0, 39.8, 47.0
    m.box(wx0, wx1, 0, 3.4, wz - 0.4, wz, BRICKD)
    m.box(wx0, wx1 + 0.1, 3.4, 3.52, wz - 0.48, wz + 0.08, CREAM)
    m.box(wx1 - 0.5, wx1 + 0.1, 0, 3.4, wz - 0.45, wz + 0.05, STUCCO)  # pale end pier
    oval_sign(m, 44.0, 2.1, wz + 0.12, (0, 1), 2.8, 1.25, "esso")
    for x in (47.4, 51.7, 56.0):  # gate posts
        m.box(x - 0.06, x + 0.06, 0, 2.2, wz - 0.26, wz - 0.14, GREY)
    for y in (0.15, 2.0):  # gate rails
        m.box(47.4, 56.0, y, y + 0.06, wz - 0.23, wz - 0.17, GREY)
    m.mirror_x()
    return m


# stock MSFS 2024 trees (fs24-asobo-modellib-vegetation, GUIDs read from its bglindex; sizes not checked in the sim yet)
POPULUS = (
    "{5269E5F0-4CB5-4E81-828A-61169D850DF4}",
    "{70080A01-E271-45DC-9F70-3488BA9DDA6C}",
)
BETULA = (
    "{191FAD7E-E94C-40A3-ADC0-902A5A1F3CB7}",
    "{81D19B30-F45D-47CB-9787-2BEF376C64CA}",
    "{4A576EEF-CFA0-47DB-91F9-526718AE5950}",
    "{2C5B485B-06A8-4E8E-B86D-23711DB64A8D}",
)
# trees round Hangar 19 in its model frame (x NW, z toward Airport Rd), from the crowns in the 2014 aerial (x = -(X + 6.5), z = -Y on the
# measuring grid), the Commons courtyard photo (11094203585: a big deciduous tree each side of the drum) and Street View (07, 08 and 802 Airport Rd)
H19_TREES = [
    (11.0, 6.0, POPULUS[0]),
    (-1.0, 7.5, POPULUS[1]),
    (6.0, 11.0, BETULA[0]),
    (13.5, 12.0, BETULA[1]),  # courtyard
    (34.5, 14.0, POPULUS[0]),  # big tree in front of the round entrance
    (15.5, 29.5, BETULA[2]),
    (12.5, 29.5, BETULA[3]),
    (10.2, 29.5, BETULA[0]),
    (7.2, 29.5, BETULA[1]),  # along Airport Rd
    (-0.2, 29.5, POPULUS[1]),
    (-15.2, 29.5, BETULA[2]),
    (-20.2, 29.5, POPULUS[0]),
    (-23.5, 29.5, BETULA[3]),
]


def gs_hut():
    """ILS glideslope shelter in the infield beside the old runway 16/34 (west-lineup photo, 2014 aerial): a small flat-roofed hut painted
    in red and white checks on all four walls, a door on the east face, and a mast with a small antenna box 5.7 m north.  Heading 0.
    """
    m = fmesh()
    hx, hz, h = 2.75, 2.25, 3.0
    m.box(-hx, hx, 0, h, -hz, hz, WHITE)
    m.box(-hx - 0.1, hx + 0.1, h, h + 0.2, -hz - 0.1, hz + 0.1, LROOF)
    for row in range(2):
        y0 = row * 1.5
        for i in range(5):  # N and S walls
            if (i + row) % 2 == 0:
                xa = -hx + i * 2 * hx / 5
                m.box(xa, xa + 2 * hx / 5, y0, y0 + 1.5, hz, hz + 0.04, RED)
                m.box(xa, xa + 2 * hx / 5, y0, y0 + 1.5, -hz - 0.04, -hz, RED)
        for i in range(4):  # E and W walls
            if (i + row) % 2 == 0:
                za = -hz + i * 2 * hz / 4
                m.box(hx, hx + 0.04, y0, y0 + 1.5, za, za + 2 * hz / 4, RED)
                m.box(-hx - 0.04, -hx, y0, y0 + 1.5, za, za + 2 * hz / 4, RED)
    m.box(hx, hx + 0.1, 0, 2.1, -0.5, 0.5, DGREY)  # door
    m.box(-1.6, -1.45, 0, 9.0, 5.6, 5.75, DGREY)  # mast
    m.box(-2.0, -1.05, 8.0, 8.9, 5.5, 5.85, WHITE)  # antenna box
    m.mirror_x()
    return m


def hangar20():
    """Hangar 20 = the Esso / Imperial Oil building (user, 2026-10-21; Street View 2012, 83 Airport Rd NW).  Two tiers of tan horizontal-ribbed
    cladding: a 45 x 45 m two-storey upper tier with a ribbon window and a quarter-round roll from the roof into the NW and SE end walls,
    wrapped on the SW (front, Airport Rd) and SE sides, and by a narrow strip on the NW, by a lower one-storey tier with a long dark glazed
    band and two Esso ovals (front and SE face).  Blue "20"
    roundel high on the upper tier's front at the NW end.
    Measured on the 2014 imagery (not in OSM).  Heading 228 (front faces SW); origin at the upper tier's centre.
    """
    m = fmesh()
    m.night = 0.3
    U, hu, hl, r = 45.0, 10.5, 4.6, 2.0
    a = U / 2
    # upper tier: square in plan; the roof rolls over into the NW and SE end walls in a quarter-round of radius r (Street View 09-11: the curve
    # shows in elevation at both ends of the front, and as a ribbed bullnose along the SE end in 09); the front and back roof edges are square
    prof = (
        [(-a, 0.0), (a, 0.0)]
        + [
            (
                a - r + r * math.cos(math.radians(15 * k)),
                hu - r + r * math.sin(math.radians(15 * k)),
            )
            for k in range(7)
        ]
        + [
            (
                -a + r + r * math.cos(math.radians(90 + 15 * k)),
                hu - r + r * math.sin(math.radians(90 + 15 * k)),
            )
            for k in range(7)
        ]
    )
    c = (0.0, hu / 2, 0.0)
    for zf in (-a, a):
        m.poly([(x, y, zf) for x, y in prof], BEIGE, c)
    for i in range(1, len(prof)):  # every edge but the bottom one (0 -> 1)
        (xa, ya), (xb, yb) = prof[i], prof[(i + 1) % len(prof)]
        flat = abs(ya - hu) < 1e-6 and abs(yb - hu) < 1e-6
        m.poly(
            [(xa, ya, -a), (xb, yb, -a), (xb, yb, a), (xa, ya, a)],
            RGREEN if flat else BEIGE,
            c,
        )  # flat roof membrane, clad curves
    # lower tier wrapping the SE (-X) and SW (+Z) sides
    m.box(
        -a - 10.0, -a, 0, hl, -a, a + 8.0, BEIGE, top=False
    )  # the dark roof slab below covers the tops
    m.box(-a, a, 0, hl, a, a + 8.0, BEIGE, top=False)
    # NW end: a narrow strip of the lower tier (user, 2026-10-22: it wraps the NW end too); Street View 10 and 11 show its front only
    # about 1.5-2 m past the upper tier's NW wall
    m.box(a, a + 2.0, 0, hl, -a, a + 8.0, BEIGE, top=False)
    m.box(-a - 10.2, a + 2.2, hl, hl + 0.3, -a - 0.2, a + 8.2, DGREY)
    roof_deck(m, -a - 9.9, a + 1.9, -a + 0.1, a + 7.9, hl + 0.3, RGREEN)
    # entrance vestibule on the front at the NW end: one storey, a strip window and a door (Street View 10 and 11)
    m.box(a - 7.0, a, 0, 3.3, a + 8.0, a + 10.5, BEIGE, top=False)
    m.box(a - 7.1, a + 0.1, 3.3, 3.5, a + 8.0, a + 10.6, DGREY)
    m.window((0, 0, 1), (a - 5.3, 1.7, a + 10.5), (1, 0, 0), 3.6, 0.65)
    m.box(a - 6.6, a - 5.5, 0, 2.2, a + 10.5, a + 10.56, DGREY)
    # glazing: upper tier front, one dark ribbon from about 7 m in from the NW end to 6 m short of the SE end (solid panel there, Street
    # View 10 and 11), between two thin dark bands that run the full width; ribbons on the end walls; lower tier dark band
    m.window((0, 0, 1), (-a + 6.0, 5.9, a), (1, 0, 0), 2 * a - 13.0, 1.8)
    for yb in (5.75, 7.75):
        m.box(-a, a, yb, yb + 0.12, a, a + 0.04, DGREY)
    rows_x(m, 1, a, -a + 5.0, a - 5.0, 6.4, 3, 8.0, 2.0)
    m.window(
        (-1, 0, 0), (-a, 5.9, -a + 7.0), (0, 0, 1), 2 * a - 9.0, 1.8
    )  # SE end: one ribbon from near the front corner (Street View 09)
    # lower tier, front band, split in two so no window or frame touches the Esso oval (x -6 +- 2.3, y 2.4..4.4; model x before mirror_x)
    m.window((0, 0, 1), (-a, 1.0, a + 8.0), (1, 0, 0), (-6.0 - 3.0) - (-a), 2.0)
    m.window(
        (0, 0, 1), (-3.0, 1.0, a + 8.0), (1, 0, 0), (a - 7.5) - (-3.0), 2.0
    )  # stops short of the vestibule
    # lower tier, SE band, split around the second Esso oval (z a - 3 +- 2.3)
    m.window((-1, 0, 0), (-a - 10.0, 1.0, -a), (0, 0, 1), 2 * a - 6.0, 2.0)
    m.window((-1, 0, 0), (-a - 10.0, 1.0, a), (0, 0, 1), 8.0, 2.0)
    # NE (airside) wall, west-lineup photo: long ribbon window over the SE half, big dark hangar-type door in the NW half
    m.window((0, 0, -1), (-20.0, 6.0, -a), (1, 0, 0), 22.0, 2.2)
    m.box(3.0, 18.0, 0, 7.6, -a - 0.12, -a, DGREY)
    # Esso oval (white, blue rim, red lettering bar) on the lower tier's front wall
    ox, oy, oz = -6.0, 3.4, a + 8.0
    oval_sign(
        m, ox, oy, oz + 0.12, (0, 1), 4.6, 2.0, "esso"
    )  # texture from tools/make_signs.py: blue-rimmed white oval, red "Esso"
    # second oval on the lower tier's SE face, about 11 m back from the front corner (Street View 09: lit side, right of the corner)
    oval_sign(m, -a - 10.0 - 0.12, oy, a - 3.0, (-1, 0), 4.6, 2.0, "esso")
    # airside roundel (user, 2026-10-21): the dark spot at the upper right of the airside face in the west line-up photo, about 2.5 m in
    # from the NW end, up and to the right of the big door (user, 2026-10-22)
    number_disc(m, a - 2.5, 8.8, -a, (0, -1), 1.0, "20")
    # landside roundel high on the upper tier's front at the NW end, just inside the curve (Street View 10 and 11; it was on the NW end
    # wall, where the curve now leaves no room above the ribbon)
    number_disc(m, a - 3.4, 8.7, a, (0, 1), 0.9, "20")
    m.box(-4.0, 4.0, hu, hu + 1.2, -6.0, 6.0, DGREY)  # plant on the roof
    m.mirror_x()
    return m


def hangar40():
    """Hangar 40 = Canadian Helicopters (user, 2026-10-21; Street View 29-32, 2010-2012, 12039 / 12043 121 St NW; Flickr woodhead 13207130405).
    Faces SW to 121 St and its car park (heading 228); the airside is the NE face.  Three masses side by side, measured 2026-11-03 on the
    Esri Wayback aerials of 2017-05 (release 784, zoom 19) and 2014-02 (release 10), which agree to about 1 m (the site is cleared by 2026):
      * NW (+X): flat-roofed white block, 29.0 m wide and 36.7 m deep, white membrane roof; its SW face carries two window pairs and doors
        (Street View 31), its NW face doors and a louvre.
      * middle: the two-storey brick office, 12.7 m wide, flush with the white block's front: red fascia, red awnings, glass-block panels and
        the white gabled entrance canopy at its SE end, beside the hall (Flickr; Street View 29).  Behind it a lower grey link block runs to
        the airside.
      * SE (-X): the gabled hall, 31.0 m wide and 51.4 m deep, white ribbed walls and a pale-blue roof, ridge running SW-NE.  Its SW gable
        end stands 14.7 m forward of the office (aerials; Street View 29 shows its side wall beside the entrance) and carries the blue "40"
        roundel just inside the NW corner.
    All three share the airside (NE) face, where both halls have big doors (user, 2026-10-21) with roundels above.  Flags: the Canadian
    flag on a roof pole over the office and the Alberta flag on a bracket at the white block's corner (Street View 29).
    """
    import display_aircraft as da

    m = fmesh()
    za, zw, zh = (
        -25.7,
        11.0,
        25.7,
    )  # airside face, front of the white block and office, front of the hall
    xw0, xw1 = 7.4, 36.4  # white block
    xo0, xo1 = -5.4, 7.4  # brick office
    xh0, xh1 = -36.4, -5.4  # hall
    # white block: ribbed walls, flat white roof behind a low parapet
    hw = 7.2
    m.box(xw0, xw1, 0, hw, za, zw, RWHITE, top=False)
    m.box(xw0, xw1, hw - 0.3, hw - 0.2, za, zw, WHITE)
    parapet(m, xw0, xw1, za, zw, hw - 0.2, hw + 0.4, 0.25, RWHITE)
    for x0, x1, x2 in ((25.0, 27.0, 1.2), (16.0, 22.0, 4.0), (11.0, 12.6, 2.0)):
        m.box(
            x0,
            x1,
            hw - 0.2,
            hw + 0.2 + x2 * 0.5,
            -10.0 + x0 * 0.3,
            -6.0 + x0 * 0.3,
            DGREY,
        )  # roof units and stacks (2017 aerial)
    # SW face (Street View 31): two window pairs toward the office, a red door and a grey door
    for xw in (12.0, 15.0):
        m.window((0, 0, 1), (xw, 3.6, zw), (1, 0, 0), 2.4, 1.8)
    m.box(22.5, 23.5, 0, 2.2, zw, zw + 0.08, RED)
    m.box(9.4, 10.4, 0, 2.2, zw, zw + 0.08, DGREY)
    # NW face (Street View 31, in shade): two doors with small canopies, a high louvre near the front corner
    for zc in (-4.0, -11.0):
        m.box(xw1, xw1 + 0.08, 0, 2.2, zc - 0.5, zc + 0.5, DGREY)
        m.box(xw1, xw1 + 1.0, 2.5, 2.7, zc - 0.9, zc + 0.9, DGREY)
    m.box(xw1, xw1 + 0.1, 4.2, 5.6, 4.0, 6.2, DGREY)
    # brick office: two storeys, red fascia round a flat grey roof
    ho = 7.6
    m.box(xo0, xo1, 0, ho, 1.0, zw, BRICKD, top=False)
    m.box(xo0, xo1, ho - 0.1, ho, 1.0, zw, DGREY)
    parapet(m, xo0 - 0.1, xo1 + 0.1, 0.9, zw + 0.15, ho - 0.1, ho + 0.4, 0.3, RED)
    m.box(xo0 + 0.1, xo1 - 0.1, 0, 0.9, zw, zw + 0.05, PANEL)  # light base course
    m.window((0, 0, 1), (-3.0, 0.0, zw), (1, 0, 0), 1.2, 2.3)  # glazed entrance door
    m.box(-3.4, -0.4, 2.6, 3.1, zw, zw + 1.4, RWHITE)  # white gabled canopy over it
    m.gable(
        -3.4, -0.4, 3.1, 0.9, zw, zw + 1.4, along_z=True, sw_roof=RWHITE, sw_wall=RWHITE
    )
    for xg, wg in ((-5.2, 1.8), (-0.3, 1.4), (5.6, 1.6)):  # glass-block panels
        m.window((0, 0, 1), (xg, 0.5, zw), (1, 0, 0), wg, 2.1, frame=PANEL)
    for xa0, xa1 in ((-0.4, 1.4), (5.4, 7.4)):  # red standing-seam awnings
        m.box(xa0, xa1, 2.6, 3.2, zw, zw + 1.0, RED)
    for xw, ww in ((-2.6, 2.4), (1.8, 2.0), (5.4, 1.8)):  # first-floor windows
        m.window((0, 0, 1), (xw, 4.0, zw), (1, 0, 0), ww, 2.2)
    m.box(-1.0, 1.4, ho, ho + 1.1, 4.0, 6.0, DGREY)  # roof unit
    # link block behind the office, to the airside
    m.box(xo0, xo1, 0, 7.0, za, 1.0, RWHITE, top=False)
    m.box(xo0, xo1, 6.9, 7.0, za, 1.0, DGREY)
    for zu in (-6.0, -14.0, -20.0):
        m.box(-1.5, 1.5, 7.0, 8.0, zu - 1.0, zu + 1.0, DGREY)
    # SE hall: white ribbed walls, pale-blue gabled roof
    wh, rise = 8.0, 1.8
    m.box(xh0, xh1, 0, wh, za, zh, RWHITE, top=False)
    m.gable(xh0, xh1, wh, rise, za, zh, along_z=True, sw_roof=PBFLAT, sw_wall=RWHITE)
    number_disc(
        m, xh1 - 2.4, 6.3, zh, (0, 1), 1.15, "40"
    )  # landside roundel by the NW corner (Street View 29)
    m.box(-10.0, -9.0, 0, 2.2, zh, zh + 0.08, DGREY)  # personnel door on the gable end
    m.box(
        xh1, xh1 + 0.08, 0, 2.2, 18.0, 19.0, DGREY
    )  # door on the side wall beside the office
    # big doors on the airside (NE) face, one per hall, four leaves each, roundels above
    for dx0, dx1, top in ((9.5, 34.0, 5.8), (-34.0, -7.6, 6.4)):
        m.box(dx0, dx1, 0, top + 0.2, za - 0.05, za, DARK)
        leaves(
            m,
            za,
            [dx0 + (dx1 - dx0) * i / 4 for i in range(5)],
            0,
            top,
            GREY,
            front=-1,
            post=DGREY,
        )
        m.box(dx0 - 0.3, dx1 + 0.3, top, top + 0.5, za - 0.5, za, DGREY)  # header
    number_disc(m, (xw0 + xw1) / 2, 6.6, za, (0, -1), 0.6, "40")
    number_disc(m, (xh0 + xh1) / 2, 7.6, za, (0, -1), 0.8, "40")
    # flags (Street View 29): Canadian flag on a roof pole over the office, Alberta flag on a bracket at the white block's front corner
    m.box(1.9, 2.1, ho, 13.0, 3.9, 4.1, GREY)
    da.tex_flag(
        m,
        [(2.1, 12.9, 4.0), (2.1, 12.9, 5.9), (2.1, 11.95, 5.9), (2.1, 11.95, 4.0)],
        "canada",
        (3.0, 12.4, 5.0),
    )
    da.rod3(m, da.ID, (8.3, 5.4, zw), (8.3, 7.6, zw + 1.4), 0.07, GREY)
    da.tex_flag(
        m,
        [
            (8.3, 7.55, zw + 1.35),
            (10.1, 7.55, zw + 1.35),
            (10.1, 6.65, zw + 1.35),
            (8.3, 6.65, zw + 1.35),
        ],
        "alberta",
        (9.2, 7.1, zw),
    )
    m.mirror_x()
    return m


def _lean_to(m, x0, x1, z_wall, z_out, h_hi, h_lo, sw_wall, sw_roof):
    """Mono-pitch annex against a wall at z = z_wall (x0..x1 wide), sloping down to its eave h_lo at z = z_out."""
    za, zb = min(z_wall, z_out), max(z_wall, z_out)
    m.box(x0, x1, 0, h_lo, za, zb, sw_wall, top=False)
    c = ((x0 + x1) / 2, h_lo - 1.0, (za + zb) / 2)
    for x in (x0, x1):  # gable triangles on the two ends
        m.poly([(x, h_lo, z_out), (x, h_lo, z_wall), (x, h_hi, z_wall)], sw_wall, c)
    o = 0.3 if z_out > z_wall else -0.3  # roof sheet overhangs the eave
    m.poly(
        [
            (x0 - 0.15, h_lo - 0.05, z_out + o),
            (x1 + 0.15, h_lo - 0.05, z_out + o),
            (x1 + 0.15, h_hi + 0.06, z_wall),
            (x0 - 0.15, h_hi + 0.06, z_wall),
        ],
        sw_roof,
        c,
    )


def _lean_to_x(m, z0, z1, x_wall, x_out, h_hi, h_lo, sw_wall, sw_roof):
    """As _lean_to, against a wall at x = x_wall (z0..z1 long), sloping down to h_lo at x = x_out."""
    xa, xb = min(x_wall, x_out), max(x_wall, x_out)
    m.box(xa, xb, 0, h_lo, z0, z1, sw_wall, top=False)
    c = ((xa + xb) / 2, h_lo - 1.0, (z0 + z1) / 2)
    for z in (z0, z1):
        m.poly([(x_out, h_lo, z), (x_wall, h_lo, z), (x_wall, h_hi, z)], sw_wall, c)
    o = 0.3 if x_out > x_wall else -0.3
    m.poly(
        [
            (x_out + o, h_lo - 0.05, z0 - 0.15),
            (x_out + o, h_lo - 0.05, z1 + 0.15),
            (x_wall, h_hi + 0.06, z1 + 0.15),
            (x_wall, h_hi + 0.06, z0 - 0.15),
        ],
        sw_roof,
        c,
    )


def _tyre(m, cx, cy, cz, r_out, r_in, half_w, n=28):
    """Upright tyre with its axle along X (a giant haul-truck tyre on show): tread, sidewalls and a grey hub."""
    P = lambda x, r, a: (x, cy + r * math.sin(a), cz + r * math.cos(a))
    for k in range(n):
        a0, a1 = 2 * math.pi * k / n, 2 * math.pi * (k + 1) / n
        m.poly(
            [
                P(cx - half_w, r_out, a0),
                P(cx + half_w, r_out, a0),
                P(cx + half_w, r_out, a1),
                P(cx - half_w, r_out, a1),
            ],
            DARK,
            (cx, cy, cz),
        )
        for s in (-1, 1):
            x = cx + s * half_w
            m.poly(
                [P(x, r_in, a0), P(x, r_out, a0), P(x, r_out, a1), P(x, r_in, a1)],
                DARK,
                (cx - s * 5.0, cy, cz),
            )
            m.poly(
                [
                    P(x - s * 0.15, 0.0, a0),
                    P(x - s * 0.15, r_in, a0),
                    P(x - s * 0.15, r_in, a1),
                ],
                GREY,
                (cx - s * 5.0, cy, cz),
            )  # hub


def hangar30():
    """Hangar 30: the blue-grey steel hangar with the "30" roundels and the KMC sign, 60 Flight Rd NW / 41 Flight Line Rd NW, between the
    west turning loop and the terminal car park (OSM 2016 way 325241205).  Doors face SE to its apron slab (heading 138.5); Flight Line Rd
    runs along the NW (back) face.  Plan measured 2026-11-08 on the Esri Wayback 2017-05-03 zoom-20 tiles (release 784) and checked against
    the OSM 2016 outline, which has the same parts and sizes to 0.5 m (it sits ~4 m further NW, a registration offset).  The raw roof outline
    is used with no lean correction: the D-shaped pad at the front E corner is ground-level and touches the roof's front edge, so the lean
    here is under ~1 m (the garage's 0.2-0.3 m per metre does not fit this spot).
      * hall: 37.4 x 33.2 m, low-pitch gable, ridge front to back on its centre line (the 2017 roof is two-tone either side of it)
      * NE office strip: 10.0 m wide, two storeys, flat roof with five units; it stops 3.6 m short of the door wall, where a low L-shaped
        block takes over and runs 3.9 m out in front of the door wall at the E corner (an entrance), with the D-shaped pad beside it
      * NW (back) face: a mono-pitch annex, 13.0 x 5.8 m, flush with the SW wall (lower blue office, four windows: Street View h30-13, -07)
      * SW face: a low lean-to strip, 3.0 m deep along the front 18 m and 1.6 m deep further back (OSM; containers in h30-07)
      * a pale-blue portable office off the S corner (OSM 325243243; h30-07), the big tyre on its plinth by Flight Line Rd (h30-08, the
        "dome" in h30-09), and the KMC pylon at the yard entrance (h30-12; aerial)
    Heights from the 2010-04 Street View photos (user: use the measurements), scaled on the upper-floor door (2.1 m) on the stair in h30-13
    and cross-checked by the eave / ridge / strip ratios in h30-07: hall eave 8.5 m, ridge 11.2 m, strip 7.5 m (upper floor at 3.5 m), back
    annex 3.0 -> 4.4 m, the roll-up door in the back face 4.2 m.
    The SE (apron) face is not in any photo: plain full-width sliding doors and a roundel on the gable are a GUESS (STATUS.md).
    Pre-mirror +X = bearing 228.5 (SW), +Z = bearing 138.5 (front)."""
    m = fmesh()
    m.night = 0.3
    hx0, hx1, z0, z1 = -13.7, 23.7, -16.6, 16.6  # hall
    sx0, sx1, sz1 = -23.7, -13.7, 13.0  # office strip (NE), ends at sz1
    wh, rise, sh = 8.5, 2.7, 7.5
    # hall: ribbed steel-blue walls, pale metal gable roof, dark eave trim
    m.box(hx0, hx1, 0, wh, z0, z1, STEEL, top=False)
    m.gable(hx0, hx1, wh, rise, z0, z1, along_z=True, sw_roof=LROOF, sw_wall=STEEL)
    # the NE half of the roof is bluish, the SW half near white (2017 aerial): a sheet 6 cm over the NE slope
    xr = (hx0 + hx1) / 2
    m.poly(
        [
            (hx0, wh + 0.06, z0),
            (xr, wh + rise + 0.06, z0),
            (xr, wh + rise + 0.06, z1),
            (hx0, wh + 0.06, z1),
        ],
        RSTEEL,
        (xr, 0.0, 0.0),
    )
    for x in (hx0 - 0.12, hx1):
        m.box(x, x + 0.12, wh - 0.35, wh + 0.05, z0, z1, NAVY)
    # front (SE) face: GUESS, no photo.  Six sliding leaves across 34.8 m, 7.0 m high, header, roundel on the gable above
    dx0, dx1, DH = -12.4, 22.4, 7.0
    m.box(dx0, dx1, 0, DH + 0.2, z1, z1 + 0.05, DARK)
    leaves(
        m, z1, [dx0 + (dx1 - dx0) * i / 6 for i in range(7)], 0, DH, STEEL, post=DGREY
    )
    m.box(dx0 - 0.3, dx1 + 0.3, DH, DH + 0.5, z1, z1 + 0.5, DGREY)
    number_disc(m, (hx0 + hx1) / 2, 9.6, z1, (0, 1), 0.9, "30")
    # back (NW) face: roll-up door, roundel high by the strip (h30-13: 1.25 m disc, centre 7.0 m), two wall lamps
    m.box(-7.9, -4.3, 0, 4.2, z0 - 0.1, z0, RWHITE)
    m.box(-8.1, -4.1, 4.2, 4.5, z0 - 0.35, z0, DGREY)
    number_disc(m, hx0 + 1.0, 7.0, z0, (0, -1), 0.62, "30")
    for xl in (-9.0, 6.0):
        m.box(xl - 0.25, xl + 0.25, 6.6, 6.9, z0 - 0.3, z0, DGREY)
    # SW face: roundel near the W corner and a round exhaust fan further along (h30-07)
    number_disc(m, hx1, 7.3, z0 + 3.0, (1, 0), 0.62, "30")
    fan = [
        (
            hx1 + 0.25,
            6.3 + 0.55 * math.sin(2 * math.pi * k / 16),
            9.0 + 0.55 * math.cos(2 * math.pi * k / 16),
        )
        for k in range(16)
    ]
    m.poly(fan, DGREY, (hx1 - 1.0, 6.3, 9.0))
    m.box(hx1, hx1 + 0.25, 5.7, 6.9, 8.4, 9.6, STEEL)
    # NE office strip: two storeys, flat roof behind a navy fascia; ground floor open for 2 m at the N corner (a post; h30-13)
    m.box(sx0, sx1, 0, sh, z0 + 2.0, sz1, STEEL, top=False)
    m.box(sx0 + 2.0, sx1, 0, 3.4, z0, z0 + 2.0, STEEL, top=False)
    m.box(sx0, sx1, 3.4, sh, z0, z0 + 2.0, STEEL, top=False)
    m.box(sx0 + 0.1, sx0 + 0.35, 0, 3.4, z0 + 0.1, z0 + 0.35, DGREY)
    m.box(sx0, sx1, sh - 0.12, sh - 0.02, z0, sz1, LROOF)
    parapet(m, sx0 - 0.08, sx1, z0 - 0.08, sz1 + 0.08, sh - 0.3, sh + 0.35, 0.22, NAVY)
    for x, z in (
        (-19.0, -8.8),
        (-15.6, -5.4),
        (-15.8, 1.9),
        (-18.6, 7.6),
        (-15.6, 11.4),
    ):  # roof units (2017 aerial)
        m.box(x - 0.8, x + 0.8, sh, sh + 1.1, z - 0.9, z + 0.9, WHITE)
    m.box(-15.9, -14.7, sh, sh + 0.4, -0.8, 1.4, PBFLAT)
    # strip NE face (h30-08 / -09): eleven tall upper windows, a ground-floor row and two doors
    rows_x(m, -1, sx0, z0 + 1.0, sz1 - 1.0, 4.1, 11, 1.15, 2.6)
    rows_x(m, -1, sx0, z0 + 3.0, sz1 - 1.0, 1.0, 8, 1.5, 1.3)
    for zd in (-12.0, 4.5):
        m.box(sx0 - 0.08, sx0, 0, 2.2, zd, zd + 1.0, NAVY)
    # strip NW face (h30-13): upper door at the stair head, a square two-pane window, a steel stair down toward the hall
    m.box(-20.8, -19.8, 3.5, 5.6, z0 - 0.08, z0, NAVY)
    m.window((0, 0, -1), (-16.1, 4.2, z0), (-1, 0, 0), 2.6, 2.3)
    m.box(-22.0, -19.0, 3.35, 3.5, z0 - 1.3, z0, DGREY)  # landing
    for xa in (-21.95, -19.05):
        m.box(xa - 0.04, xa + 0.04, 0, 3.5, z0 - 1.26, z0 - 1.18, DGREY)  # landing legs
    for zs in (
        z0 - 0.15,
        z0 - 1.15,
    ):  # stringers and rails, landing to the ground at x -13.8
        _bar_xy(m, -19.0, 3.45, -13.8, 0.0, zs - 0.06, zs, 0.1, DGREY)
        _bar_xy(m, -19.0, 4.45, -13.8, 1.0, zs - 0.04, zs, 0.03, DGREY)
    for k in range(18):
        xs = -19.0 + 5.2 * (k + 0.5) / 18
        ys = 3.5 * (1 - (k + 0.5) / 18)
        m.box(xs - 0.15, xs + 0.15, ys - 0.04, ys, z0 - 1.12, z0 - 0.18, DGREY)
    _bar_xy(m, -22.0, 4.45, -19.0, 4.45, z0 - 1.3, z0 - 1.26, 0.03, DGREY)
    # low L-shaped block at the E corner: across the strip's end and out 3.9 m past the door wall (2017 aerial, OSM), entrance door
    lh = 3.6
    m.box(sx0 - 2.8, sx1, 0, lh, sz1, z1, STEEL, top=False)
    m.box(sx0 - 2.8, sx0, 0, lh, z1, z1 + 3.9, STEEL, top=False)
    m.box(sx0 - 2.8, sx1, lh - 0.1, lh, sz1, z1, LROOF)
    m.box(sx0 - 2.8, sx0, lh - 0.1, lh, z1, z1 + 3.9, LROOF)
    parapet(m, sx0 - 2.9, sx0 + 0.1, sz1, z1 + 4.0, lh - 0.2, lh + 0.3, 0.18, NAVY)
    m.box(sx0 - 2.8, sx1, lh - 0.2, lh + 0.3, z1 - 0.18, z1, NAVY)
    m.window(
        (0, 0, 1), (-25.0, 0.0, z1 + 3.9), (1, 0, 0), 1.0, 2.2, frame=None
    )  # glazed door on the leg's front
    rows_z(m, 1, z1, sx0, sx1, 1.0, 3, 1.4, 1.3)
    # D-shaped pad by the entrance (2017 aerial): a low curved concrete kerb round a dark infill
    D = [
        (
            -19.7 + 3.2 * math.cos(math.pi * k / 12),
            z1 + 0.05 + 3.2 * math.sin(math.pi * k / 12),
        )
        for k in range(13)
    ]
    for (xa, za_), (xb, zb_) in zip(D[:-1], D[1:]):
        obox(m, (xa, za_), (xb, zb_), 0.0, 0.5, 0.12, PANEL)
    m.poly([(x, 0.06, z) for x, z in D], DGREY, (-19.7, -1.0, z1 + 1.0))
    # back annex (h30-13, -07): mono-pitch, blue walls, pale-blue metal roof, four windows on its NW face, a door on its SW end
    ax0, ax1, az = 10.7, 23.7, z0 - 5.8
    _lean_to(m, ax0, ax1, z0, az, 4.4, 3.0, STEEL, PBFLAT)
    for xw in (13.0, 15.6, 18.8, 21.3):
        m.window((0, 0, -1), (xw + 1.1, 1.7, az), (-1, 0, 0), 1.1, 0.9)
    m.box(ax1, ax1 + 0.08, 0, 2.2, az + 1.0, az + 2.0, YELLOW)
    # SW lean-to strip (OSM 2016; the 2017 roof): 3.0 m deep along the front, 1.6 m deep further back
    _lean_to_x(m, -2.5, 15.7, hx1, hx1 + 3.0, 3.2, 2.6, STEEL, METAL)
    _lean_to_x(m, -15.7, -3.9, hx1, hx1 + 1.6, 3.0, 2.6, STEEL, METAL)
    m.box(hx1 + 3.0, hx1 + 3.08, 0, 2.2, 6.0, 7.0, NAVY)
    # pale-blue portable office off the S corner (OSM 325243243; h30-07, right)
    m.box(21.3, 27.1, 0, 2.7, z1 + 1.2, z1 + 3.6, PBLUE)
    m.box(21.2, 27.2, 2.7, 2.85, z1 + 1.1, z1 + 3.7, GREY)
    rows_z(m, 1, z1 + 3.6, 21.3, 27.1, 1.1, 3, 0.9, 0.9)
    # roof vents on the hall (2017 aerial)
    slope = lambda x, z: wh + rise * (1 - abs(x - (hx0 + hx1) / 2) / ((hx1 - hx0) / 2))
    roof_vents(
        m,
        [
            (-5.3, -10.4),
            (-5.1, 7.8),
            (-9.7, 11.3),
            (8.5, -10.2),
            (14.6, 1.0),
            (8.7, 12.1),
            (19.4, 12.1),
        ],
        slope,
    )
    # the giant tyre on its gravel plinth inside the yard fence by Flight Line Rd (h30-08; aerial), axle along the road (seen face-on from
    # up the road in h30-09).  Its centre is 35.2 m from runway 04/22's centre line, 4.7 m outside the runway edge (user: keep it off the runway)
    m.box(-15.4, -12.2, 0, 0.35, -41.6, -37.6, PANEL)
    _tyre(m, -13.8, 0.35 + 1.8, -39.5, 1.8, 0.75, 0.65)
    # KMC pylon on the grass at the north end of the yard's sliding gate, off the W corner (h30-08 / -12; 2017 aerial): grey frame, cream
    # face; the lettering is suggested with red bars
    px, pz = 39.5, -39.0
    m.box(px - 1.1, px + 1.1, 0, 0.4, pz - 0.5, pz + 0.5, PANEL)
    m.box(px - 1.0, px + 1.0, 0.4, 4.2, pz - 0.3, pz + 0.3, GREY)
    for s in (-1, 1):
        m.box(px - 0.85, px + 0.85, 1.0, 3.8, pz + s * 0.3, pz + s * 0.36, CREAM)
        m.box(px - 0.6, px + 0.6, 3.0, 3.5, pz + s * 0.36, pz + s * 0.4, RED)
    m.mirror_x()
    return m


# Hangar 11 ----------------------------------------------------------------------------------
def hangar11():
    """USAAF T3 (1942-43) as it looked in the 1950s-60s: white barrel-vault hall with seven peach sliding-door leaves on the north end
    (+Z, heading 0), a three-storey white-clapboard annex across the south end carrying the "11" roundel, a control cab and the big
    roof sign, a two-storey east wing and a low west annex.  OSM 325268748: 86 x 64 m footprint.
    """
    m = fmesh()
    z0, z1 = -32.0, 32.0
    bx0, bx1 = -29.0, 26.0
    arch = barrel(m, bx0, bx1, z0, z1, 7.6, 6.4, RWHITE, RWHITE)
    xs = [-24.0 + 48.0 / 7 * i for i in range(8)]
    m.box(-24.4, 24.4, 0, 8.2, z1, z1 + 0.05, DARK)
    leaves(m, z1, xs, 0, 8.0, PEACH, post=DGREY)
    for i in range(5):
        x = bx0 + 8 + i * 9.5
        if 9.8 + 1.3 < arch(x) - 0.4:
            m.window((0, 0, 1), (x - 0.7, 9.8, z1), (1, 0, 0), 1.4, 1.3)
    m.box(-24.4, 24.4, 8.0, 8.35, z1, z1 + 0.3, DGREY)
    # south annex: three storeys across the whole south end, flush with the landside (+X) wall so the long wing's wall runs on from its corner
    # (photos 11094273884, h11-annex-63..66).  Wall relief: corner boards, belt courses at the floor lines, framed double-hung windows with sills.
    ax0, ax1, az0, az1 = -29.0, 43.15, -46.0, z0
    m.box(ax0, ax1, 0, 11.2, az0, az1, WHITE, top=False)
    m.box(ax0 - 0.2, ax1 + 0.2, 11.2, 11.6, az0 - 0.2, az1, GREEN)
    m.box(ax0, ax1, 11.2, 11.3, az0, az1, DGREY)
    for y in (4.7, 8.0):
        m.box(ax0, ax1 + 0.1, y - 1.5, y - 1.3, az0 - 0.1, az1, WHITE)  # belt course
        m.box(ax0 - 0.1, ax1, y - 1.5, y - 1.3, az0 - 0.1, az1, WHITE)
    for x in (ax0 - 0.1, ax1 - 0.1):  # corner boards
        m.box(x, x + 0.25, 0, 11.2, az0 - 0.1, az0 + 0.2, WHITE)
    for y in (1.4, 4.7, 8.0):
        for x in [ax0 + 2.5 + 3.4 * k for k in range(20)]:
            if x < ax1 - 4.0 and not (y > 7.0 and abs(x - 37.0) < 2.8):
                win_z(m, -1, az0, x, y, 1.6, 1.5)
        for i in range(5):  # landside face of the annex (beside the fire escape)
            win_x(m, 1, ax1, az0 + 4.2 + 1.9 * i, y, 1.0, 1.5)
        for i in range(3):
            win_x(m, -1, ax0, az0 + 3.0 + 4.0 * i, y, 1.6, 1.5)
    number_disc(m, 37.0, 8.6, az0, (0, -1), 1.0, "11")
    # roof sign board and control cab stand on the annex roof (y 11.3); the roof vents and the cab were floating 0.3-0.9 m above it
    m.box(-26.0, 4.0, 11.3, 14.4, az0 + 0.4, az0 + 0.6, WHITE)
    rect_sign(
        m, -11.0, 12.85, az0 + 0.38, (0, -1), 28.0, 2.8, "nwi", 0.0, 0.5
    )  # NORTHWEST INDUSTRIES LTD. (1956 photo)
    rect_sign(
        m, -11.0, 3.8, az0 - 0.1, (0, -1), 26.0, 1.5, "nwi", 0.5, 1.0
    )  # COMMERCIAL AIRCRAFT SERVICE on the second-floor band
    m.box(-9.0, -4.0, 11.3, 14.6, az0 + 6.0, az0 + 11.0, DGREY)  # control cab
    m.box(-9.1, -3.9, 12.4, 13.9, az0 + 5.9, az0 + 11.1, GLASS)
    m.box(-9.4, -3.6, 14.6, 14.9, az0 + 5.6, az0 + 11.4, DGREY)
    # landside (109 St) fire escape, one only (11094273884): a steel ladder up the south face beside the corner, two white landings with
    # green doors on the landside face next to it, stringers down from each landing, and the ladder carried 1 m above the roof
    lx = ax1 - 1.0
    for rx in (lx - 0.27, lx + 0.27):
        m.box(
            rx - 0.03, rx + 0.03, 0, 12.6, az0 - 0.32, az0 - 0.26, DGREY
        )  # ladder rails
    for k in range(40):
        m.box(
            lx - 0.27,
            lx + 0.27,
            0.3 + k * 0.3,
            0.34 + k * 0.3,
            az0 - 0.3,
            az0 - 0.27,
            DGREY,
        )  # rungs
    for y in (0.5, 4.0, 7.5, 11.0):
        for rx in (lx - 0.27, lx + 0.27):
            m.box(
                rx - 0.04, rx + 0.04, y, y + 0.1, az0 - 0.3, az0 - 0.03, DGREY
            )  # wall brackets
    for ly in (3.5, 6.8):
        m.box(
            ax1, ax1 + 1.7, ly, ly + 0.15, az0 + 0.1, az0 + 2.3, WHITE
        )  # landing deck
        m.box(
            ax1 + 1.6, ax1 + 1.7, ly + 0.15, ly + 1.1, az0 + 0.1, az0 + 2.3, WHITE
        )  # rails
        m.box(ax1, ax1 + 1.7, ly + 0.15, ly + 1.1, az0 + 2.2, az0 + 2.3, WHITE)
        m.box(
            ax1, ax1 + 1.7, ly + 0.95, ly + 1.1, az0 + 0.1, az0 + 0.2, WHITE
        )  # top rail toward the ladder
        door_x(m, 1, ax1, az0 + 1.2, 0.9, 2.1, leaf=GREEN, y0=ly + 0.15)
        m.box(
            ax1 + 0.05, ax1 + 0.15, ly - 0.7, ly, az0 + 0.3, az0 + 2.1, WHITE
        )  # underside bracket
    door_x(m, 1, ax1, az0 + 3.0, 0.9, 2.1, leaf=WHITE)  # ground door under the escape
    for zc in (az0 + 11.2, az0 + 12.0):  # U-HAUL double doors
        door_x(m, 1, ax1, zc, 0.8, 2.2, leaf=GREEN)
    # low one-storey block in front of the long wall (h11-annex-65/66): ten big windows and a door under a green-trimmed roof
    bz0, bz1 = z0 + 1.0, -8.0
    m.box(ax1, ax1 + 3.5, 0, 4.0, bz0, bz1, WHITE, top=True)
    m.box(ax1 - 0.1, ax1 + 3.7, 4.0, 4.25, bz0 - 0.2, bz1 + 0.2, GREEN)
    m.box(ax1, ax1 + 3.55, 3.55, 3.65, bz0 - 0.05, bz1 + 0.05, WHITE)  # belt course
    for k in range(10):
        win_x(m, 1, ax1 + 3.5, bz0 + 2.6 + 2.0 * k, 1.2, 1.4, 1.9)
    door_x(m, 1, ax1 + 3.5, bz0 + 1.2, 0.9, 2.1, leaf=WHITE)
    # east (landside) wing: two storeys, 27 framed double-hung windows per floor on the 2.3 m pitch counted from photos 63/64, belt course,
    # corner boards, the ground row under the low block left out
    m.box(26.0, 43.15, 0, 8.6, z0, z1, WHITE, top=True)
    m.box(25.8, 43.35, 8.6, 8.9, z0 - 0.2, z1 + 0.2, GREEN)
    m.box(26.0, 43.25, 3.3, 3.5, z0, z1, WHITE)  # belt course between the floors
    for k in range(27):
        zc = z0 + 2.2 + 2.3 * k
        win_x(m, 1, 43.15, zc, 5.0, 1.0, 1.7)
        if zc > bz1 + 1.0:
            win_x(m, 1, 43.15, zc, 1.4, 1.0, 1.7)
    for z in (z0, z1 - 0.25):
        m.box(43.0, 43.25, 0, 8.6, z, z + 0.25, WHITE)
    # west annex
    m.box(-43.15, bx0, 0, 6.0, -30.0, -4.0, WHITE)
    rows_x(m, -1, -43.15, -28.0, -6.0, 2.4, 5, 1.2, 1.5)
    for vx, vz in (
        (-12, -10),
        (-12, 6),
        (10, -10),
        (10, 6),
    ):  # sit on the barrel roof (was a flat 13.8 m, up to 0.9 m above it)
        roof_vents(m, [(vx, vz)], arch(vx) - 0.15)
    m.mirror_x()
    return m


# Hangar 14 (Alberta Aviation Museum) ----------------------------------------------------------
def hangar14():
    """Hangar 14 (BCATP 1941, Alberta Aviation Museum), reworked from the 2011 Commons photo (Alberta_Aviation_Museum.jpg), the 2012-2024
    Street View frames, the 2026-10-21 frontage set and the 2014 aerial (hangar17-tower-photos/EDMONTON_MUNI_AIRPORT__15439598181_.jpg).
    OSM 230718920 says 90.8 (E-W) x 100 (N-S) m, but the aerials give 82 m (see the note below); front = the SOUTH gable (+Z, heading 180, facing Kingsway and the Bomarc).
    Windows counted from photos.  A perspective fit of the 2012 Street View frame (h14-kingsway-81) puts the west wall's 18 upper windows on an
    even 5.1 m pitch, the first 7.8 m north of the south corner (fit residual under 0.1 %).  The aerial gives the east wall the same 18 bays
    from 7.2 m; its porch block covers the three at 59-78 m, so 15 show.  Both long walls: tall four-pane upper windows over a row of small
    ones (2.85 m pitch west, 2.55 m east).
    South face from the west end (viewer-left, +X): the end of the two-storey white clapboard west wing (6.8 m wide, 7.2 m); then the hall
    front under a white band with the dark-green ALBERTA AVIATION MUSEUM lettering and a V wing mark either side (aerial crop; positions below are on the old 80.8 m hall, scaled by S()): glazed door
    bay (10-23.5 m), solid green bay with four small windows, glazed bay with the teal awning, white pilaster (48-50), glazed lobby with the
    entrance doors and small canopy (70 m), a second pilaster (78-79.5), glazed bay, white corner post.  West wall: lean-to ledge, doors at 14
    and 45 m, a one-storey block at 47-67 m with two doors.  East wall: low lean-to (3.4 m high, 5.5 m deep) and a porch block at 59-78 m.
    """
    m = Mesh(textured=True)
    # Reviewed 2026-11-03 (user agreed): the 2017 and 2026 Wayback aerials both put the roof at about 82 m east-west, not the OSM 90.8 m
    # (west wing strip 6.2-6.9 m, hall 69-69.5 m, east lean-to 5.4-6.7 m; north-south 99.5 m agrees).  W is now the hall plus the west wing;
    # the lean-to (LEAN deep) stands outside it on the east.  The south-face bays, measured on the old 80.8 m hall, are scaled by S().
    W, D, H = 76.5, 100.0, 8.8
    WING, WH, LEAN = 6.8, 7.2, 5.5
    x0, x1, z0, z1 = -W / 2, W / 2, -D / 2, D / 2
    xm = x1 - WING  # west edge of the hall
    U = lambda u: x1 - u  # x of a point u metres in from the west end
    S = (
        lambda u: WING + (u - 10.0) * (W - WING) / 80.8
    )  # old south-face position (hall 10..90.8 m from the west end) -> new
    Z = lambda t: z1 - t  # z of a point t metres north of the south corner
    m.box(x0, xm, 0, 4.4, z0, z1, TEAL, top=False)
    m.box(x0, xm, 4.4, H, z0, z1, WHITE, top=True)
    m.box(x0 - 0.2, xm, H, H + 0.5, z0 - 0.2, z1 + 0.3, TEAL)
    m.gable(x0, xm, H + 0.5, 2.6, z0, z1, along_z=True, sw_roof=ACGREY, sw_wall=WHITE)
    # west wing: white clapboard, flat roof, projects 0.6 m beyond the door face
    zw = z1 + 0.6
    m.box(xm, x1, 0, WH, z0, zw, WHITE, top=True)
    m.box(xm, x1 + 0.2, WH, WH + 0.3, z0 - 0.2, zw + 0.2, TEAL)
    roof_deck(m, xm + 0.1, x1 - 0.1, z0 + 0.1, zw - 0.1, WH + 0.3, METAL)
    for k in range(18):  # 18 tall upper windows, 2 x 2 panes (photos 79-81)
        pane_x(m, 1, x1, Z(7.8 + 5.1 * k), 3.9, 1.7, 2.8)
    LOW = [
        t
        for t in (7.9 + 2.85 * j for j in range(33))
        if t < 98 and not (12.2 < t < 16.0 or 43.3 < t < 46.2 or 46.0 < t < 68.5)
    ]
    for t in LOW:  # small lower windows
        pane_x(m, 1, x1, Z(t), 1.1, 1.0, 1.1)
    m.box(
        x1, x1 + 0.9, 3.4, 3.55, z0, Z(68.5), WHITE
    )  # lean-to ledge between the storeys
    m.box(x1, x1 + 0.9, 3.4, 3.55, Z(46.0), z1, WHITE)
    door_x(m, 1, x1, Z(14.1), 1.0, 2.1)
    door_x(m, 1, x1, Z(44.7), 1.0, 2.1, leaf=DGREY)
    m.box(
        x1, x1 + 3.0, 0, 3.7, Z(67.0), Z(47.0), WHITE
    )  # one-storey block against the wall (photo 81)
    m.box(x1 - 0.1, x1 + 3.2, 3.7, 3.95, Z(67.2), Z(46.8), TEAL)
    door_x(m, 1, x1 + 3.0, Z(52.8), 1.0, 2.1)
    door_x(m, 1, x1 + 3.0, Z(61.1), 1.0, 2.1)
    pane_x(m, 1, x1 + 3.0, Z(57.0), 1.1, 1.0, 1.1)
    # wing end (south face): two tall upper windows, door and small window below
    for xc in (x1 - 1.9, x1 - 4.9):
        pane_z(m, 1, zw, xc, 3.9, 1.7, 2.8)
    door_z(m, 1, zw, x1 - 1.5, 1.0, 2.1)
    pane_z(m, 1, zw, x1 - 4.2, 1.1, 1.0, 1.1)
    # roof-access ladder on the wing's west wall, 4.5 m from the south corner, from the lean-to ledge up past the eave (Street View 2022-10,
    # frontage/210410)
    for dz in (-0.25, 0.25):
        m.box(
            x1 + 0.15,
            x1 + 0.22,
            3.55,
            WH + 1.1,
            Z(4.5) + dz - 0.03,
            Z(4.5) + dz + 0.03,
            WHITE,
        )
    for k in range(int((WH + 1.0 - 3.7) / 0.3) + 1):
        m.box(
            x1 + 0.16,
            x1 + 0.21,
            3.7 + 0.3 * k,
            3.74 + 0.3 * k,
            Z(4.5) - 0.25,
            Z(4.5) + 0.25,
            WHITE,
        )
    for y in (WH + 0.4, WH + 1.05):  # hoop stays back to the wall above the eave
        m.box(x1, x1 + 0.2, y, y + 0.05, Z(4.5) - 0.28, Z(4.5) + 0.28, WHITE)

    # south face of the hall
    def solid(ua, ub, wins=False):
        xa, xb = U(ub), U(ua)
        m.box(xa, xb, 0, 5.5, z1, z1 + 0.12, TEAL)
        n = max(1, int(round((xb - xa) / 3.4)))
        for k in range(1, n):
            m.box(
                xa + (xb - xa) * k / n - 0.04,
                xa + (xb - xa) * k / n + 0.04,
                0,
                5.5,
                z1 + 0.12,
                z1 + 0.15,
                DGREY,
            )
        if wins:
            for k in range(4):
                pane_z(
                    m,
                    1,
                    z1 + 0.12,
                    xa + (xb - xa) * (k + 1) / 5,
                    1.4,
                    1.1,
                    0.55,
                    cols=2,
                    rows=1,
                    fw=0.06,
                )

    def glazed(ua, ub, sill=2.2, pitch=1.15):
        xa, xb = U(ub), U(ua)
        m.box(xa, xb, 0, sill, z1, z1 + 0.12, TEAL)
        m.box(xa, xb, sill, 5.5, z1, z1 + 0.05, DARK)
        n = max(2, int(round((xb - xa) / pitch)))
        for i in range(n + 1):
            x = xa + (xb - xa) * i / n
            m.box(x - 0.05, x + 0.05, sill, 5.5, z1, z1 + 0.14, TEAL)
        y = sill
        while y < 5.5:
            m.box(xa, xb, y - 0.04, y + 0.04, z1, z1 + 0.14, TEAL)
            y += 0.8
        m.box(xa, xb, 5.42, 5.55, z1, z1 + 0.16, TEAL)

    glazed(S(10.0), S(23.5))
    solid(S(23.5), S(37.0), wins=True)
    glazed(S(37.0), S(48.0))
    m.box(
        U(S(50.0)), U(S(48.0)), 0, 6.3, z1, z1 + 0.25, WHITE
    )  # pilaster under the lettering; stops below the sign band (6.4-7.8) so it no longer hides the middle of AVIATION
    glazed(S(50.0), S(78.0), sill=1.1, pitch=2.5)  # lobby glazing (2014 aerial)
    m.box(U(S(79.5)), U(S(78.0)), 0, H, z1, z1 + 0.25, WHITE)  # second pilaster
    glazed(S(79.5), W - 1.2, sill=1.1, pitch=2.5)
    xa, xb = U(S(70.2) + 1.6), U(
        S(70.2) - 1.6
    )  # glass entrance doors in the lobby (3.2 m): frame, centre post, push bars
    m.box(xa, xb, 0.0, 2.6, z1 + 0.04, z1 + 0.2, DARK)
    for x in (xa, (xa + xb) / 2 - 0.05, xb - 0.1):
        m.box(x, x + 0.1, 0.0, 2.7, z1 + 0.04, z1 + 0.24, WHITE)
    for y in (0.0, 2.6):
        m.box(xa, xb, y, y + 0.1, z1 + 0.04, z1 + 0.24, WHITE)
    for x in ((xa + xb) / 2 - 0.35, (xa + xb) / 2 + 0.25):
        m.box(x, x + 0.1, 0.9, 1.1, z1 + 0.2, z1 + 0.3, DGREY)
    m.box(
        U(S(70.2) + 2.4), U(S(70.2) - 2.4), 2.85, 3.0, z1, z1 + 1.3, TEAL
    )  # small canopy over them
    m.box(x0, x0 + 1.2, 0, H, z1, z1 + 0.2, WHITE)  # corner post
    m.box(x0, xm, 5.5, 5.6, z1, z1 + 0.3, TEAL)  # door header
    # teal awning over the door in the third glazed bay (Commons photo; aerial)
    ac, aw, ad = U(S(40.0)), 3.2, 1.9
    q = lambda x, y, z: (x, y, z)
    m.poly(
        [
            q(ac - aw, 3.9, z1),
            q(ac + aw, 3.9, z1),
            q(ac + aw, 3.15, z1 + ad),
            q(ac - aw, 3.15, z1 + ad),
        ],
        TEAL,
        (ac, 0, z1 + 1),
    )
    m.poly(
        [
            q(ac - aw, 3.5, z1 + 0.1),
            q(ac + aw, 3.5, z1 + 0.1),
            q(ac + aw, 3.0, z1 + ad - 0.1),
            q(ac - aw, 3.0, z1 + ad - 0.1),
        ],
        DARK,
        (ac, 6, z1 + 1),
    )
    m.poly(
        [q(ac - aw, 3.9, z1), q(ac - aw, 3.15, z1 + ad), q(ac - aw, 3.0, z1 + ad)],
        TEAL,
        (ac, 3, z1 + 1),
    )
    m.poly(
        [q(ac + aw, 3.9, z1), q(ac + aw, 3.0, z1 + ad), q(ac + aw, 3.15, z1 + ad)],
        TEAL,
        (ac, 3, z1 + 1),
    )
    rect_sign(
        m,
        U(S(48.8)),
        7.1,
        z1 + 0.06,
        (0, 1),
        36.0 * 0.863,
        1.4 * 0.863,
        "museum",
        0.0,
        0.5,
    )  # ALBERTA AVIATION MUSEUM with the two V marks (scaled with the face)
    # east wall (-X): 15 tall upper windows (18 bays from 7.2 m at 5.1 m; the porch block hides k = 11-13), a low lean-to with small windows
    for k in list(range(0, 11)) + list(range(14, 18)):
        pane_x(m, -1, x0, Z(7.2 + 5.1 * k), 4.6, 1.7, 2.8)
    m.box(
        x0 - LEAN, x0, 0, 3.4, z0, z1, WHITE, top=True
    )  # lean-to, full length from the south face (LEAN deep, 2017 aerial)
    m.box(x0 - LEAN - 0.2, x0, 3.4, 3.65, z0 - 0.2, z1 + 0.2, TEAL)
    roof_deck(m, x0 - LEAN + 0.1, x0 - 0.02, z0 + 0.1, z1 - 0.1, 3.65, METAL)
    LOWE = [
        t
        for t in (6.0 + 2.55 * j for j in range(38))
        if t < 98 and not (56.0 < t < 80.0)
    ]
    for t in LOWE:
        pane_x(m, -1, x0 - LEAN, Z(t), 1.3, 1.0, 1.1)
    door_z(m, 1, z1, x0 - 1.0, 1.0, 2.1)  # lean-to south end: door and window
    pane_z(m, 1, z1, x0 - 2.6, 1.3, 1.0, 1.1)
    m.box(x0 - LEAN, x0, 3.65, 7.2, Z(78.0), Z(59.0), WHITE)  # porch block at 59-78 m
    m.box(x0 - LEAN - 0.2, x0, 7.2, 7.45, Z(78.2), Z(58.8), TEAL)
    door_x(m, -1, x0 - LEAN, Z(68.5), 1.0, 2.1)
    for t in (62.5, 74.0):
        pane_x(m, -1, x0 - LEAN, Z(t), 1.3, 1.0, 1.1)
    for xc in [
        x0 + 3 + 6.7 * i for i in range(int((xm - x0 - 6) / 6.7) + 1)
    ]:  # north end: tall upper windows
        pane_z(m, -1, z0, xc, 4.6, 1.7, 2.8)
    cx, hw = (x0 + xm) / 2, (xm - x0) / 2  # vents sit on the gable pitch
    roof_vents(
        m,
        [(cx + dx, dz) for dx in (-20, 20) for dz in (-30, 0, 30)],
        lambda x, z: H + 0.5 + 2.6 * (1 - abs(x - cx) / hw) - 0.1,
    )
    m.mirror_x()
    return m


# Hangar 18 (Edmonton Flying Club) -----------------------------------------------------------
def hangar18():
    """Edmonton Flying Club complex, rebuilt (user, 2026-10-21) as THREE BLOCKS stacked from the road to the apron, like wings stuck together.
    Frame (before the shift and mirror): +Z = bearing 48 (NE, away from Airport Rd), +X = bearing 138 (SE, toward the tower); the shift at
    the end puts the origin at the centre of the whole 70 x 84 m footprint.  Footprints are from the 2014 Wayback aerial (about 0.7 m / px,
    docs/cyxd/footprints/hangar18-three-blocks.png): shadows and lit wall edges give A and B well, C is the least certain.
      C  landside club block, x -20..44, z -62..-49 (13 m deep, the narrowest): long white pilastered wall on Airport Rd with dark window
         slots, the FLYING CLUB entrance, a taller glazed club room at the SE end with a roof overhang and a viewing deck over the
         lower ground floor, looking toward the tower; the "18" roundel on the landside wall (Flickr 11094398653, Street View 31 / 50 Airport Rd).
      B  middle block, x -12..40, z -49..-17: teal base with small windows under a striped (cream / mauve / tan / grey) upper wall, a cream
         block pier with a door at its NE end (Flickr 11094307134).
      A  airside block, x -26..27, z -17..22: the olive-green hangar (two white leaves on the SE face, black band above) then a cream
         pier with a door and the long white wing with the swoosh and the "18" at its NE corner (airside video, 11165054745).
    """
    m = fmesh()
    m.night = 0.3
    # ---- A: airside block -------------------------------------------------------------------
    # Reviewed 2026-11-02 (Opus): the whole SE face (z -17..22) is the green door face, with the cream block pier at its EAST corner; the white
    # wall with the swoosh is the NE face (the runway side), not a wing on the SE face.  Evidence: from the tower (11094307134) the green face
    # ends at the pier with open apron beyond, and no white wall shows; straight on (11165054745) the pier is the right-hand (NE) corner of the
    # green face; in the video and on JetPhotos 5873800 the white wall turns away from the pier with the swoosh curving up beside it and the
    # "18" at its far (north) corner.  Door position from 11165054745, perspective-corrected (the face recedes to the right): the two leaves
    # span 22-78 % of the green face, so they are centred; 5.6 m high, black band at 6.1..6.5 m, pier door 2.1 m gives the 9.3 m wall.
    ax0, ax1, az0, az1, H = -26.0, 27.0, -17.0, 22.0, 9.3
    zq = 18.8  # green face z -17..18.8, pier z 18.8..22
    m.box(ax0, ax1, 0, H, az0, az1, RWHITE, top=False)
    m.box(ax0 - 0.1, ax1 + 0.1, H, H + 0.3, az0, az1 + 0.1, DGREY)  # roof and coping
    roof_deck(m, ax0 + 0.2, ax1 - 0.2, az0 + 0.1, az1 - 0.2, H + 0.3, METAL)
    xd = ax1 + 0.02
    m.box(
        ax1, xd + 0.08, 0, H, az0, zq, GREEN
    )  # ribbed green cladding over the SE face
    m.box(
        xd + 0.08, xd + 0.2, 6.1, 6.5, az0, zq, DARK
    )  # black band across the whole face, above the doors
    zd0, zd1, hd = -9.0, 11.0, 5.6
    m.box(xd + 0.08, xd + 0.14, 0, hd + 0.1, zd0 - 0.1, zd1 + 0.1, DGREY)  # door frame
    for z0_, z1_ in ((zd0, (zd0 + zd1) / 2 - 0.05), ((zd0 + zd1) / 2 + 0.05, zd1)):
        m.box(xd + 0.14, xd + 0.3, 0, hd, z0_, z1_, RWHITE)  # two sectional leaves
        for k in range(8):
            m.window(
                (1, 0, 0),
                (xd + 0.3, 2.0, z0_ + 0.6 + k * (z1_ - z0_ - 1.2) / 7.0 - 0.37),
                (0, 0, 1),
                0.75,
                0.35,
            )  # row of small windows
    m.box(
        ax1 - 3.0, ax1 + 0.2, 0, H + 0.2, zq, az1 + 0.15, CREAM
    )  # block pier at the east corner, a little taller than the cladding
    m.window(
        (1, 0, 0), (ax1 + 0.2, 0.0, 20.05), (0, 0, 1), 0.9, 2.1
    )  # its personnel door
    # NE face: grey-teal swoosh over a thin red-orange line, straight along the wall, curving up beside the pier; the "18" at the north corner
    zs = az1 + 0.05
    path = [
        (-21.0, 0.0),
        (17.0, 0.0),
        (20.0, 0.4),
        (22.0, 1.2),
        (23.3, 2.2),
        (24.0, 3.2),
    ]  # (x, rise)
    for y0, y1, sw in ((4.4, 5.0, STEEL), (3.7, 3.9, RED)):
        for (xa, ra), (xb, rb) in zip(path, path[1:]):
            m.poly(
                [
                    (xa, y0 + ra, zs),
                    (xb, y0 + rb, zs),
                    (xb, y1 + rb, zs),
                    (xa, y1 + ra, zs),
                ],
                sw,
                ((xa + xb) / 2, y0, az1 - 5.0),
            )
    number_disc(m, ax0 + 2.6, 7.6, az1, (0, 1), 0.95, "18")
    # ---- B: middle block --------------------------------------------------------------------
    bx0, bx1, bz0, bz1 = -12.0, 40.0, -49.0, -17.0
    m.box(bx0, bx1, 0, 4.6, bz0, bz1, TEAL, top=False)
    m.box(bx0, bx1, 4.6, 9.6, bz0, bz1, CREAM, top=True)
    cols = [CREAM, MAUVE, TAN, GREY]
    stripes(m, bz0, bz1 - 6.0, 4.6, 9.6, bx1, 1, cols, axis="z")
    stripes(m, bz0, bz1, 4.6, 9.6, bx0, -1, cols, axis="z")
    m.box(bx0 - 0.1, bx1 + 0.1, 9.6, 9.9, bz0 - 0.1, bz1 + 0.1, DGREY)
    roof_deck(m, bx0 + 0.2, bx1 - 0.2, bz0 + 0.2, bz1 - 0.2, 9.9, METAL)
    rows_x(
        m, 1, bx1, bz0 + 1.0, bz1 - 8.0, 1.6, 7, 1.6, 0.9
    )  # small windows along the teal base
    rows_x(m, -1, bx0, bz0 + 3.0, bz1 - 3.0, 1.6, 7, 1.6, 0.9)
    m.box(
        bx1, bx1 + 0.12, 4.0, 4.2, bz0, bz1 - 6.0, DGREY
    )  # eave line between base and stripes
    m.box(
        bx1 - 12.0, bx1 + 0.1, 0, 8.4, bz1 - 6.0, bz1 + 0.12, CREAM
    )  # cream block pier at the NE end, x 28..40; stands 12 cm proud of B's airside face (it z-fought: teal / tan vs cream)
    m.window(
        (1, 0, 0), (bx1 + 0.1, 0.0, bz1 - 4.5), (0, 0, 1), 0.9, 2.1
    )  # its personnel door
    m.box(
        bx1 + 0.1, bx1 + 0.16, 3.5, 4.8, bz1 - 3.5, bz1 - 1.3, BLUE
    )  # small blue sign
    roof_vents(m, [(0, -40), (15, -30), (28, -44)], 9.9)
    # ---- C: landside club block -------------------------------------------------------------
    n_c = len(m.pos)
    cx0, cx1, cz0, cz1 = -20.0, 44.0, -62.0, -49.0
    wing1 = 28.0  # long wing x -20..28 (two storeys, 6.8 m); club room x 28..40 (8.0 m); ground-floor block to x 44 under the deck
    m.box(cx0, wing1, 0, 6.8, cz0, cz1, RWHITE, top=False)
    m.box(cx0 - 0.1, wing1, 6.8, 7.6, cz0 - 0.1, cz1, BEIGE)  # tan corrugated fascia
    m.box(wing1, 40.0, 0, 8.0, cz0, cz1, RWHITE, top=False)
    m.box(
        wing1 - 0.1, 43.0, 8.0, 8.9, cz0 - 1.5, cz1 + 0.1, BEIGE
    )  # roof overhang over the deck, beige fascia
    # landside (SW, -Z) wall: pilasters with dark window slots (two storeys), entrance with canopy
    m.keepout(
        13.0, 17.4, 4.6, 6.3, cz0 - 0.5, cz0 + 0.1
    )  # EDMONTON FLYING CLUB board over the entrance
    m.keepout(
        cx0 + 3.0, cx0 + 5.0, 5.2, 7.2, cz0 - 0.5, cz0 + 0.1
    )  # "18" roundel at the NW end of the landside wall
    m.keepout(
        -9.9, -7.5, 0.0, 3.0, cz0 - 0.5, cz0 + 0.1
    )  # CAFETERIA door and its red sign
    m.keepout(10.2, 20.2, 0.0, 3.0, cz0 - 0.5, cz0 + 0.1)  # mural panels and entrance
    m.keepout(28.0, 30.2, 2.2, 5.0, cz0 - 0.5, cz0 + 0.1)  # yellow shuttered panel
    for k in range(13):
        xk = -17.0 + k * 3.7
        if 8.0 < xk < 20.0 or xk > 25.0:
            continue
        m.window((0, 0, -1), (xk, 0.9, cz0), (1, 0, 0), 1.1, 5.4)
    m.box(13.0, 17.4, 0, 2.3, cz0 - 0.05, cz0, DGREY)  # entrance doors
    m.box(12.4, 18.0, 2.5, 2.75, cz0 - 1.6, cz0, WHITE)  # canopy
    m.box(18.2, 20.2, 0, 3.0, cz0 - 0.08, cz0, BLUE)  # mural panels beside the door
    m.box(10.2, 12.2, 0, 3.0, cz0 - 0.08, cz0, PANEL)
    rect_sign(
        m, 15.2, 4.6, cz0 - 0.1, (0, -1), 4.4, 1.7, "efc", 0.5, 1.0
    )  # EDMONTON FLYING CLUB board over the entrance
    m.box(
        -9.6, -7.8, 0, 2.2, cz0 - 0.1, cz0, DGREY
    )  # CAFETERIA door, far end of the wall
    m.box(-9.9, -7.5, 2.4, 3.0, cz0 - 0.1, cz0, RED)
    number_disc(
        m, cx0 + 4.0, 6.2, cz0, (0, -1), 0.95, "18"
    )  # landside roundel high at the NW end of the office wing (Street View 5, 52 Airport Rd)
    number_disc(
        m, cx0, 6.2, (cz0 + cz1) / 2, (-1, 0), 0.95, "18"
    )  # and on the wing's north (NW end) wall
    m.box(28.0, 30.2, 2.2, 5.0, cz0 - 0.1, cz0, YELLOW)
    # club room (x 28..40): glazed upper floor on the SE face and the SW face
    rows_x(
        m, 1, 40.0, cz0 + 1.0, cz1 - 1.0, 4.2, 6, 1.7, 2.4
    )  # top at 6.6 m: clear of the fascia lettering at 7.0..7.7
    rows_z(m, -1, cz0, wing1 + 3.0, 39.0, 4.2, 3, 2.6, 2.4)
    m.box(
        40.0, 44.0, 0, 3.4, cz0, cz1, RWHITE
    )  # lower ground-floor block under the deck
    rows_x(m, 1, 44.0, cz0 + 1.5, cz1 - 1.5, 1.2, 3, 2.2, 1.4)
    # viewing deck: slab, white railing, over the lower block, facing the tower
    m.box(40.0, 44.0, 3.4, 3.8, cz0, cz1, GREY)
    for z in [cz0 + 0.2 + 0.8 * k for k in range(int((cz1 - cz0) / 0.8))]:
        m.box(43.8, 43.9, 3.8, 4.8, z, z + 0.06, CREAM)
    m.box(43.75, 43.95, 4.75, 4.85, cz0, cz1, CREAM)
    for zc, z_in in (
        (cz0, cz0),
        (cz1 - 0.06, cz1 - 0.06),
    ):  # the two short ends: same balusters and top rail
        for x in [40.2 + 0.8 * k for k in range(5)]:
            m.box(x, x + 0.06, 3.8, 4.8, zc, zc + 0.06, CREAM)
        m.box(40.0, 44.0, 4.75, 4.85, zc - 0.07, zc + 0.13, CREAM)
    m.box(40.0, 40.12, 7.0, 7.7, cz0, cz1, DGREY)  # fascia the lettering sits on
    rect_sign(
        m, 40.14, 7.35, -55.5, (1, 0), 12.0, 0.7, "efc", 0.0, 0.5
    )  # EDMONTON FLYING CLUB on the club-room fascia, facing the tower
    roof_vents(m, [(-5, -55), (10, -55)], 7.6)
    # user, 2026-10-21: the club block lies 18 m further toward the tower (SE) than first traced (x -2..62)
    m.pos[n_c:] = [(x + 18.0, y, z) for x, y, z in m.pos[n_c:]]
    # shift the origin to the middle of the whole footprint (x -26..44, z -62..22)
    m.pos = [(x - 18.0, y, z + 20.0) for x, y, z in m.pos]
    # airside / landside fence between the club and the tower (2014 aerial, measured in this final frame; the club balcony photo 11094403683
    # shows it beyond the parked trainers, with cars and the Aerocentre behind it): along the landside edge of the club yard from the club
    # room's SE end wall, then NE up to the tower annex's SW wall (the annex's west block, v 21.3 at u 76.3-82, from the tower model's
    # ground outline).  The fuel truck stood in the gate in 2014.  The annex itself closes the line to its SE corner (u 95.3, v 17); from
    # there a second run crosses to the Aerocentre's NW wall (model u 127.5), with a vehicle gate across the landside access road
    # (u 98-105 on the 2014 aerial).  User, 2026-11-02: the fence runs on to the Aerocentre and only breaks at the tower.
    chainlink_fence(
        m,
        [(44.0, -39.5), (76.4, -39.5), (76.4, 21.3)],
        gap=(76.4, -17.0, 3.0),
        h=2.4,
        closed=False,
    )
    chainlink_fence(
        m, [(95.3, 17.0), (127.5, 17.0)], gap=(101.5, 17.0, 3.5), h=2.4, closed=False
    )
    # user, 2026-11-03: the Aerocentre and the Shell hangar close the line from there; the fence carries on across the gap between the Shell
    # hangar's SE wall (u 200.9) and Hangar 15's NW gable (u 226.2), airside of the car columns (v up to 10), clear of Hangar 15's NW annex
    # (v 9.2) and its wing's NW end (v 14.9); a vehicle gate in the middle.  No photo shows this run; the line is chosen, not traced.
    chainlink_fence(
        m, [(200.9, 12.5), (226.2, 12.5)], gap=(213.5, 12.5, 3.0), h=2.4, closed=False
    )
    m.mirror_x()
    return m


# Hangar 38 / 39 (west side, doors face SE) ------------------------------------------------------
def hangar38():
    """Building 38: mustard-yellow ribbed hangar (heading 138, doors face SE) with a low-pitch gable roof (ridge front to back), two big door
    panels with cream edge lines, tall narrow windows at the SW (viewer-left) end, a canopy under the "38" roundel near the gable peak.
    OSM 230718902: 68.8 x 64.0 m (fits the 2017 aerial).  Heights re-measured 2026-11-03 (user: use the measurements): the SW long wall is
    8.5 m to the eave in Street View h38-extra-21 (64 m wall seen square-on), and 9-9.5 m at the front corner with an 11 m peak in Flickr
    13207457714 (personnel doors for scale); was 12.5 / 15.7 m.  Pre-mirror +X = bearing 228 (SW).
    """
    m = fmesh()
    W, D, wh, rise = 68.8, 64.0, 9.0, 2.2
    x0, x1, z0, z1 = -W / 2, W / 2, -D / 2, D / 2
    m.box(x0, x1, 0, wh, z0, z1, MUSTARD, top=False)
    m.gable(x0, x1, wh, rise, z0, z1, along_z=True, sw_roof=RSTEEL, sw_wall=MUSTARD)
    for x in (x0 - 0.12, x1):
        m.box(x, x + 0.12, wh - 0.4, wh + 0.05, z0, z1, DGREY)
    # door panels with cream edge trim (top at 0.85 of the corner wall height in 13207457714)
    dh = 7.6
    for a, b in ((-26.0, -4.0), (-2.0, 20.0)):
        m.box(a, b, 0, dh, z1, z1 + 0.12, MUSTARD)
        m.box(a, b, dh - 0.1, dh + 0.1, z1 + 0.1, z1 + 0.2, CREAM)
        m.box(a, a + 0.18, 0, dh, z1 + 0.1, z1 + 0.2, CREAM)
        m.box(b - 0.18, b, 0, dh, z1 + 0.1, z1 + 0.2, CREAM)
    # viewer-left (+x, SW) end: tall narrow windows, personnel doors
    for xw in (30.5, 32.8):
        m.window((0, 0, 1), (xw, 1.0, z1), (1, 0, 0), 1.1, 5.2)
    m.box(26.0, 27.6, 0, 2.2, z1, z1 + 0.1, DGREY)
    m.box(29.0, 30.0, 0, 2.2, z1, z1 + 0.1, DGREY)
    number_disc(
        m, 6.5, 9.4, z1 + 0.12, (0, 1), 1.2, "38"
    )  # roundel just under the gable peak (13207457714, the 2014 panorama)
    m.box(5.3, 7.7, 7.85, 8.0, z1, z1 + 1.0, DGREY)  # small canopy under it
    # SW long wall on 121 St: a run of tall narrow windows, 0.6 m off the ground and 5 m tall (h38-extra-21: ~25 windows)
    rows_x(m, 1, x1, z0 + 6.0, z1 - 6.0, 0.7, 22, 0.9, 5.0)
    rows_x(
        m, -1, x0, z0 + 4.0, z1 - 16.0, 1.2, 13, 0.9, 4.2
    )  # NE wall (not photographed close; kept from the old model)
    # back (NW) wall: a row of short windows, a white roller door and a personnel door (h38-23 / 24)
    rows_z(m, -1, z0, x0 + 6.0, x1 - 14.0, 3.6, 10, 1.0, 1.8)
    m.box(x0 + 12.0, x0 + 15.5, 0, 4.0, z0 - 0.12, z0, RWHITE)
    m.box(x0 + 18.0, x0 + 19.0, 0, 2.2, z0 - 0.1, z0, DGREY)
    # roundels at the west corner on both faces, high under the eave (h38-22..25, h38-extra-21; user 2026-10-21: landside roundel on the back wall)
    number_disc(m, x1 - 3.0, 7.3, z0, (0, -1), 1.2, "38")
    number_disc(m, x1, 7.3, z0 + 3.0, (1, 0), 1.2, "38")
    roof_vents(m, [(0, -14), (0, 0), (0, 14)], wh + rise)
    m.mirror_x()
    return m


def _bar_xy(m, xa, ya, xb, yb, z0, z1, hw, sw):
    """A steel bar from (xa, ya) to (xb, yb) in the x-y plane, z0..z1 deep, hw half-width: four side faces and both ends."""
    L = math.hypot(xb - xa, yb - ya)
    nx, ny = -(yb - ya) / L * hw, (xb - xa) / L * hw
    c = ((xa + xb) / 2, (ya + yb) / 2, (z0 + z1) / 2)
    q = [(xa + nx, ya + ny), (xb + nx, yb + ny), (xb - nx, yb - ny), (xa - nx, ya - ny)]
    m.poly([(x, y, z1) for x, y in q], sw, c)
    m.poly([(x, y, z0) for x, y in q[::-1]], sw, c)
    for i in range(4):
        (ax, ay), (bx, by) = q[i], q[(i + 1) % 4]
        m.poly([(ax, ay, z0), (bx, by, z0), (bx, by, z1), (ax, ay, z1)], sw, c)


def spar_letters(m, cx, cy, zf, width, depth=0.12, sw=PANEL):
    """The SPAR letters and the swoosh of the Spar Aerospace logo (docs/cyxd/hangar39-photos/spar-logo-reference.svg, its two white paths;
    user, 2026-11-03: add the swoosh) as solid cut-outs standing on a wall or screen at z = zf facing +Z, the whole logo centred at
    (cx, cy) and `width` metres wide.  User, 2026-11-03: the sign was individual letters on the mesh between the halls, not a board.  Read left to right from the front: pre-mirror
    +X is the viewer's left, so x runs from cx + width / 2 down to cx - width / 2."""
    from pathlib import Path
    import re

    from make_signs import _svg_subpaths
    import shapely
    from shapely.geometry import Polygon

    svg = (
        Path(__file__).resolve().parents[2]
        / "docs/cyxd/hangar39-photos/spar-logo-reference.svg"
    ).read_text(encoding="utf-8")
    paths = re.findall(r'<path[^>]* d="([^"]+)"', svg)
    geom = None
    for d in paths[1:3]:  # [0] is the navy square, [1] the letters, [2] the swoosh
        part = None
        for sub in _svg_subpaths(d):
            p = Polygon(sub).buffer(0)
            part = (
                p if part is None else part.symmetric_difference(p)
            )  # even-odd: the P and R counters are holes
        geom = part if geom is None else geom.union(part)  # the swoosh crosses the A
    x0, y0, x1, y1 = geom.bounds
    s = width / (x1 - x0)
    X = lambda u: cx - (u - (x0 + x1) / 2) * s
    Y = lambda v: cy - (v - (y0 + y1) / 2) * s
    za, zb = zf, zf + depth
    for tri in shapely.constrained_delaunay_triangles(geom).geoms:
        pts = list(tri.exterior.coords)[:3]
        m.poly([(X(u), Y(v), zb) for u, v in pts], sw, (cx, cy, za - 1.0))  # face
        m.poly(
            [(X(u), Y(v), za) for u, v in pts], sw, (cx, cy, zb + 1.0)
        )  # back, seen through the mesh
    polys = geom.geoms if hasattr(geom, "geoms") else [geom]
    for poly in polys:
        for ring in [poly.exterior] + list(poly.interiors):
            c = list(ring.coords)
            for (ua, va), (ub, vb) in zip(c[:-1], c[1:]):
                # side wall: outward = away from the letter's body; use a point just inside the polygon next to this edge as the centre
                mx, my = (ua + ub) / 2, (va + vb) / 2
                L = math.hypot(ub - ua, vb - va) or 1.0
                nx, ny = -(vb - va) / L, (ub - ua) / L
                e = 0.05
                if not poly.contains(shapely.Point(mx + nx * e, my + ny * e)):
                    nx, ny = -nx, -ny
                ctr = (X(mx + nx * 0.3), Y(my + ny * 0.3), (za + zb) / 2)
                m.poly(
                    [
                        (X(ua), Y(va), za),
                        (X(ub), Y(vb), za),
                        (X(ub), Y(vb), zb),
                        (X(ua), Y(va), zb),
                    ],
                    sw,
                    ctr,
                )


def hangar39():
    """Hangar 39, the old PWA hangar (PWA's Hercules base), later Northwest Industries / SPAR (Hercules maintenance until 2009); OSM way
    230718901.  Reworked 2026-11-03 from the 2017-05 Wayback aerial (zoom 19, measured in this frame) and Woodhead's 2014 photos:
    two tall pale-blue gabled halls, SW 44.6 m and NE 40.0 m wide, 80.2 m deep, an 11.6 m gap between them filled by a lower block whose
    face stands 3.2 m behind the door wall (steel truss frame with a mesh sign screen across the gap at the front), a two-storey wing
    12.4 m deep across the whole back, two low sheds at the front corners and a small vestibule behind the wing.  The OSM outline is 9 m
    too wide on the SW (the paved strip); the centre moved 4.5 m NE and 3.3 m SE.
    Heights (user, 2026-11-03: use the measurements): hall walls 15.0 m, ridge 17.4 m (back photo 13207143695 with door scale and
    perspective: eave 15.4, ridge 17.1; gap photo 13207255803: eave 15.5; the downtown photo 15256173388 against the tower: rise ~3 m);
    doors 12.9 m; middle block 8.8 m; back wing 8.4 m.  SPAR in large white letters with the logo's swoosh on the mesh screen (user), traced from the 1996-99 Spar Aerospace logo SVG.
    Pre-mirror +X = bearing 228 (SW)."""
    m = fmesh()
    wh, rise = 15.0, 2.4
    zb, zf, zw = -33.9, 46.3, -46.3  # hall back, door wall, back of the wing
    halls = ((3.5, 48.1), (-48.1, -8.1))  # SW, NE
    gx0, gx1 = -8.1, 3.5  # the gap
    for hx0, hx1 in halls:
        m.box(hx0, hx1, 0, wh, zb, zf, PBLUE, top=False)
        m.gable(hx0, hx1, wh, rise, zb, zf, along_z=True, sw_roof=GRAVEL, sw_wall=PBLUE)
        m.box(
            hx0 - 0.1, hx1 + 0.1, wh - 0.35, wh + 0.05, zf, zf + 0.15, RWHITE
        )  # white fascia line at the eaves of the door face
    # the light re-roofed patch on the NE hall's SW slope, front 20 m (2017 aerial)
    yr = lambda x: wh + rise * (1 - abs(x + 28.1) / 20.0) + 0.04
    m.poly(
        [
            (-8.1, yr(-8.1), 26.2),
            (-28.1, yr(-28.1), 26.2),
            (-28.1, yr(-28.1), zf),
            (-8.1, yr(-8.1), zf),
        ],
        LROOF,
        (-18.0, 0.0, 36.0),
    )
    # door walls.  SW hall: 11 m solid wall at the SW end, doors, 1.3 m pier at the gap.  NE hall: pier, doors, 5.6 m corner wall with the
    # "39" roundel (13207248843, the 2014 panoramas).  Five leaves per hall, each with two louvre columns in two tiers (13207248843:
    # 3.2-5.0 and 7.7-9.5 m).
    DH = 12.9
    for (hx0, hx1), (d0, d1) in zip(halls, ((4.8, 37.1), (-42.5, -9.4))):
        xs = [d0 + (d1 - d0) * i / 5 for i in range(6)]
        m.box(d0, d1, 0, DH + 0.2, zf, zf + 0.05, DARK)
        leaves(m, zf, xs, 0, DH, RWHITE, post=DOORG)
        half = sorted(xs + [(a + b) / 2 for a, b in zip(xs[:-1], xs[1:])])
        louvres(m, zf, half, [(3.2, 5.0), (7.7, 9.5)], sw=TAN)
        m.box(d0, d1, DH, DH + 0.5, zf, zf + 0.5, DGREY)  # door head / track
        hc, hw2 = (hx0 + hx1) / 2, (hx1 - hx0) / 2
        m.box(
            hc - 0.34 * hw2,
            hc + 0.34 * hw2,
            DH + 0.5,
            wh + rise * 0.6,
            zf,
            zf + 0.06,
            RWHITE,
        )  # white panel on the gable face
        for px0, px1 in (
            (hx0, hx0 + 1.3),
            (hx1 - 1.3, hx1),
        ):  # piers at the hall corners carrying the door track
            m.box(px0, px1, 0, wh + 0.2, zf, zf + 0.6, PBLUE)
    # solid door-wall parts with the white middle band (blue base band below 4.4 m): SW hall's SW end, NE hall's NE corner
    for a, b in ((37.1, 46.8), (-46.8, -42.5)):
        m.box(a, b, 4.4, 11.3, zf + 0.6, zf + 0.66, RWHITE)
    number_disc(m, -45.3, 11.2, zf + 0.66, (0, 1), 1.3, "39")
    # middle block in the gap, face 3.2 m behind the door wall; a navy door, a white roller door with two windows, a blue and a grey door
    zm = zf - 3.2
    m.box(gx0, gx1, 0, 8.8, zb, zm, PBLUE)
    m.box(gx0, gx1, 8.8, 9.0, zb, zm + 0.1, RWHITE)
    roof_deck(m, gx0 + 0.05, gx1 - 0.05, zb + 0.2, zm - 0.2, 9.0, RSTEEL)
    m.box(-1.7, 1.5, 0, 3.4, zm, zm + 0.12, RWHITE)
    for x in (-0.9, 0.7):
        m.box(x - 0.35, x + 0.35, 2.1, 2.45, zm + 0.12, zm + 0.16, DARK)
    for xa, sw in ((1.73, NAVY), (-4.2, BLUE), (-7.5, DGREY)):
        m.box(xa, xa + 1.0, 0, 2.2, zm, zm + 0.1, sw)
    m.box(2.9, 3.1, 1.0, 9.6, zm, zm + 0.25, METAL)  # flue pipe up the face
    # steel truss frame across the gap at the door wall: two Warren trusses (chords 14.8 / 13.5 and 12.1 / 10.9 m) and the mesh screen
    zt0, zt1 = zf + 0.2, zf + 0.5
    for ya, yb in ((13.5, 14.8), (10.9, 12.1)):
        for y in (ya, yb):
            m.box(gx0, gx1, y - 0.12, y + 0.12, zt0, zt1, DGREY)
        n = 6
        for k in range(n):
            xa, xb = gx0 + (gx1 - gx0) * k / n, gx0 + (gx1 - gx0) * (k + 1) / n
            _bar_xy(
                m,
                xa,
                ya if k % 2 == 0 else yb,
                xb,
                yb if k % 2 == 0 else ya,
                zt0,
                zt1,
                0.07,
                DGREY,
            )
            m.box(xa - 0.06, xa + 0.06, ya, yb, zt0, zt1, DGREY)
    sx0, sx1, sy0, sy1 = -6.95, 2.35, 9.7, 15.8  # mesh screen frame (9.3 x 6.1 m)
    for a, b, c, d in (
        (sx0, sx1, sy0, sy0 + 0.1),
        (sx0, sx1, sy1 - 0.1, sy1),
        (sx0, sx0 + 0.1, sy0, sy1),
        (sx1 - 0.1, sx1, sy0, sy1),
    ):
        m.box(a, b, c, d, zt1, zt1 + 0.08, DARK)
    # SPAR on the screen (user, 2026-11-03: no PWA-era photo of the front exists; the sign was large individual letters on the mesh, no
    # board): the letters and swoosh of the 1996-99 Spar Aerospace logo, 9.2 m wide and 5.8 m tall (letters 8.4 x 2.7 m), centred on the
    # screen, facing the apron
    spar_letters(m, (sx0 + sx1) / 2, (sy0 + sy1) / 2, zt1 + 0.08, 9.2)
    # back wing, two storeys, flat roof with a white parapet line: one ribbon of small windows at the upper floor, doors and a roller door
    # below (13207143695); windows on its end walls (Street View 26)
    m.box(-48.1, 48.1, 0, 8.4, zw, zb, PBLUE)
    m.box(-48.2, 48.2, 8.4, 8.7, zw - 0.1, zb, RWHITE)
    roof_deck(m, -47.9, 47.9, zw + 0.2, zb - 0.05, 8.7, RSTEEL)
    rows_z(m, -1, zw, -46.0, 46.0, 5.2, 36, 1.3, 1.1)
    m.box(-16.0, -12.4, 0, 3.2, zw - 0.12, zw, RWHITE)
    for x in (-20.0, -9.0, 14.0, 30.0):
        m.box(x, x + 1.0, 0, 2.2, zw - 0.1, zw, BLUE)
    for sgn, xp in ((1, 48.1), (-1, -48.1)):
        rows_x(m, sgn, xp, zw + 1.5, zb - 1.5, 5.2, 4, 1.3, 1.1)
    m.box(
        3.5, 6.5, 0, 3.0, zw - 5.0, zw, PBLUE
    )  # small vestibule behind the wing (2017 aerial)
    number_disc(
        m, 45.6, 13.0, zb, (0, -1), 1.0, "39"
    )  # landside roundel high on the SW hall's back gable, by its SW corner (13207143695)
    # low sheds at the two front corners (2017 aerial; the SW one in panorama 11917029794)
    m.box(48.1, 57.5, 0, 4.5, zf - 3.6, zf, PBLUE)
    m.box(-55.5, -48.1, 0, 4.0, zf - 3.6, zf, PBLUE)
    # NE wall (seen from the runway, 14150136906): a personnel door and a canopied entrance near the back
    m.box(-48.2, -48.1, 0, 2.2, 0.0, 1.0, DGREY)
    m.box(-48.2, -48.1, 0, 3.0, -26.0, -22.0, RWHITE)
    m.box(-50.0, -48.1, 3.2, 3.4, -26.5, -21.5, DGREY)
    # roof units (2017 aerial): vents on the hall slopes, white plant boxes on the middle block and the wing
    slope = lambda hc, half: (lambda x, z: wh + rise * (1 - abs(x - hc) / half))
    roof_vents(
        m,
        [(24.3, z) for z in (-30.3, -16.9, -2.1, 8.1, 17.7, 27.3, 40.1)],
        slope(25.8, 22.3),
    )
    roof_vents(m, [(-27.5, z) for z in (-29.9, -11.5, 13.1, 34.7)], slope(-28.1, 20.0))
    for x, z in [(-1.5, z) for z in (-20.9, -14.7, -2.3, 19.7, 24.3)] + [
        (31.5, -41.3),
        (5.0, -41.3),
        (-32.5, -42.3),
        (-34.5, -40.3),
        (-44.5, -41.3),
    ]:
        y = 9.0 if z > zb else 8.7
        m.box(x - 1.0, x + 1.0, y, y + 1.4, z - 0.9, z + 0.9, WHITE)
    m.mirror_x()
    return m


# Old terminal (Building 21) and its parking garage -------------------------------------------
def hangar21():
    """Old terminal, "Hangar 21" (OSM way 230718907, later Amiskwaciy Academy), traced from the 2017 Wayback zoom-19 imagery
    (docs/cyxd/footprints/terminal21-2017-overlay.png).  Frame: +Z = bearing 51 (apron side, NE), +X = bearing 141 (SE) along the building.
    North wing (tall dark-brick block), a two-storey spine along the apron with a glazed ground floor and a canopy, the two-storey landside
    sections behind a long concrete awning with red masts, the taller SE block with the glazed viewing lounge wrapping its SE corner, and a
    covered walkway to the garage (MS-1270.213.1 / .3; the 2017 aerial)."""
    m = fmesh()
    m.night = 0.3
    # north wing x -86..-51.5, z -8..17
    m.box(-86.0, -51.5, 0, 9.5, -8.0, 17.0, BRICKD, top=False)
    m.box(-86.2, -51.3, 9.5, 10.0, -8.2, 17.2, DGREY)
    roof_deck(m, -85.9, -51.6, -7.9, 16.9, 10.0, RGREEN)
    rows_z(m, -1, -8.0, -84.0, -53.5, 2.4, 6, 2.2, 1.6)
    rows_z(m, -1, -8.0, -84.0, -53.5, 6.2, 6, 2.2, 1.6)
    rows_z(m, 1, 17.0, -84.0, -53.5, 2.4, 6, 2.2, 1.6)
    rows_z(m, 1, 17.0, -84.0, -53.5, 6.2, 6, 2.2, 1.6)
    rows_x(m, -1, -86.0, -6.0, 15.0, 4.0, 4, 2.2, 1.8)
    m.box(-78.0, -58.0, 0, 3.2, -8.6, -8.0, GLASS)  # entrance glazing
    # spine along the apron x -52..28, z -4..13, two storeys (the SE block carries on to x 75.5); glazed ground floor behind columns
    m.box(-52.0, 28.0, 0, 7.6, -4.0, 13.0, BRICKD, top=False)
    m.box(-52.2, 28.0, 7.6, 8.1, -4.2, 13.2, DGREY)
    roof_deck(m, -51.9, 27.7, -3.6, 12.9, 8.1, RGREEN)
    for x in range(-48, 61, 6):
        rows_z(m, 1, 13.0, x, x + 5.0, 1.0, 1, 4.0, 2.6)
        rows_z(m, 1, 13.0, x, x + 5.0, 4.6, 1, 4.0, 1.6)
    m.box(
        -48.0, 64.0, 3.9, 4.3, 13.0, 16.0, CREAM
    )  # apron-side canopy (stops short of the lounge)
    for x in range(-46, 70, 12):
        m.box(x, x + 0.5, 0, 3.9, 15.4, 15.9, CREAM)
    # Landside (2026-10-22, re-measured from the Wayback 2017-05-03 zoom-20 tiles with the image lean taken out, 0.22 m per metre of height
    # toward -z, and checked against MS-1270.213.1 / .3, 2013).  Two storeys of brick all along, in two planes that meet at a jog at x 28: the
    # NW section stands forward at z -16 (its SE-facing end is the lit sliver in .3), the SE block is set back at z -12.9.  There was no low
    # cream wing.  A flat concrete awning with a pale ribbed fascia (top 4.9 m) runs along both: 4.3 m deep on the NW section, 10 m deep on
    # brick piers on the SE block, where it ends flush with the SE end wall.  Tall red masts stand on its fascia and lean back a little: 3.6 m
    # apart along the NW section (the dots along its edge in the aerial) and on the last 25 m of the SE block (MS-1270.213.1 shows them rising
    # past the roof line); none on the stretch in between (.3).
    m.box(
        -51.5, -45.0, 0, 4.6, -19.0, -4.0, BRICKD, top=False
    )  # low link to the north wing
    m.box(-51.5, -44.8, 4.6, 5.0, -19.2, -4.0, DGREY)
    m.box(-45.0, 28.0, 0, 7.6, -16.0, -4.0, BRICKD, top=False)  # NW section
    m.box(-45.2, 28.2, 7.6, 8.15, -16.2, -3.8, DGREY)
    roof_deck(m, -44.9, 27.9, -12.3, -4.1, 8.15, RGREEN)

    def ext_x(pts, x0, x1, sw):  # (z, y) profile extruded along x
        cen = (
            (x0 + x1) / 2,
            sum(y for _, y in pts) / len(pts),
            sum(z for z, _ in pts) / len(pts),
        )
        for i in range(len(pts)):
            (za, ya), (zb, yb) = pts[i], pts[(i + 1) % len(pts)]
            m.poly([(x0, ya, za), (x1, ya, za), (x1, yb, zb), (x0, yb, zb)], sw, cen)
        for x in (x0, x1):
            m.poly([(x, y, z) for z, y in pts], sw, cen)

    ext_x(
        [(-16.15, 8.15), (-14.6, 9.4), (-12.4, 9.4), (-12.4, 8.15)], -26.9, 27.9, SLATE
    )  # sloped metal band along its top (.3)
    rows_z(m, -1, -16.0, -26.0, 27.0, 4.9, 10, 2.6, 1.9)
    m.box(
        -26.5, 27.5, 0.3, 3.2, -16.12, -16.0, GLASS
    )  # glazed ground floor under the awning
    m.box(28.0, 75.5, 0, 9.5, -12.9, 13.0, BRICKD, top=False)  # SE block
    m.box(27.8, 75.7, 9.5, 10.0, -13.1, 13.2, DGREY)
    roof_deck(m, 28.1, 75.4, -12.8, 12.9, 10.0, RGREEN)
    m.box(
        38.0, 54.0, 10.0, 12.8, 2.5, 12.0, BRICKD, top=False
    )  # rooftop penthouse on the apron side (.3; aerial)
    m.box(37.8, 54.2, 12.8, 13.1, 2.3, 12.2, DGREY)
    rows_x(m, 1, 54.0, 4.0, 11.5, 10.6, 4, 0.9, 1.8)
    rows_z(m, -1, -12.9, 30.0, 68.0, 6.0, 7, 2.2, 1.6)
    m.box(29.0, 67.0, 0.3, 3.2, -13.02, -12.9, GLASS)
    za, zo = -20.3, -22.9  # awning edge on the NW section / the SE block
    m.box(-27.2, 28.0, 4.0, 4.35, za + 0.1, -15.9, BEIGE)
    m.box(-27.2, 28.0, 3.8, 4.9, za, za + 0.3, CREAM)
    m.box(28.0, 75.3, 4.0, 4.35, zo + 0.1, -12.8, BEIGE)
    m.box(28.0, 75.5, 3.8, 4.9, zo, zo + 0.3, CREAM)
    m.box(28.0, 28.3, 3.8, 4.9, zo + 0.3, za + 0.3, CREAM)
    m.box(75.2, 75.5, 3.8, 4.9, zo + 0.3, -12.9, CREAM)

    def under(x0, x1, y, z0, z1, sw):  # Mesh.box has no bottom face
        m.poly(
            [(x0, y, z0), (x1, y, z0), (x1, y, z1), (x0, y, z1)],
            sw,
            ((x0 + x1) / 2, y + 1.0, (z0 + z1) / 2),
        )

    under(-27.2, 28.0, 4.0, za + 0.3, -15.9, BEIGE)
    under(28.0, 75.3, 4.0, zo + 0.3, -12.8, BEIGE)
    under(-27.2, 28.0, 3.8, za, za + 0.3, CREAM)
    under(28.0, 75.5, 3.8, zo, zo + 0.3, CREAM)
    under(28.0, 28.3, 3.8, zo + 0.3, za + 0.3, CREAM)
    for x in (31.0, 42.0, 53.0, 64.0):  # brick piers under the deep part
        m.box(x, x + 0.7, 0, 3.8, zo + 0.05, zo + 0.75, BRICK)
    for x in [-25.2 + 3.6 * i for i in range(10)] + [74.6 - 3.6 * i for i in range(7)]:
        ze = za if x < 28 else zo
        rod(
            m, x, 3.9, ze - 0.25, 11.4 if x > 28 else 9.4, ze + 0.6, 0.16, RED
        )  # mast on the fascia's face
        rod(m, x + 0.3, 4.2, ze - 0.25, 7.2, ze + 0.35, 0.1, RED)  # its brace
    # under the SE end of the awning a brick block with the school sign, and a white shed beside the corner (.1)
    m.box(68.5, 75.5, 0, 4.0, -21.6, -12.9, BRICKD)
    m.box(75.5, 75.6, 2.0, 3.3, -20.8, -16.8, TEAL)
    m.box(75.5, 80.0, 0, 3.0, -16.4, -13.6, RWHITE)
    m.box(75.4, 80.2, 3.0, 3.2, -16.5, -13.5, DGREY)
    # two "21" roundels (.1): on the landside face just short of the corner, above the awning, and on the SE end wall beside a teal banner
    number_disc(m, 72.6, 7.6, -12.9, (0, -1), 0.8, "21")
    number_disc(m, 75.5, 7.9, -9.9, (1, 0), 0.8, "21")
    m.box(75.5, 75.62, 4.0, 9.2, -11.9, -10.9, TEAL)
    # SE end wall (.1): a small ribbed canopy over the door near the landside corner, two upper windows, two ground-floor windows
    m.box(75.5, 76.7, 4.0, 4.9, -7.0, -2.3, CREAM)
    m.box(75.5, 75.6, 0, 2.4, -7.0, -5.9, DARK)
    for z in (-1.8, 2.1):
        m.window((1, 0, 0), (75.5, 5.6, z), (0, 0, 1), 1.9, 1.5)
    for z in (1.6, 11.0):
        m.window((1, 0, 0), (75.5, 1.0, z), (0, 0, 1), 1.5, 1.2)
    # glazed viewing lounge (the "reviewing window"): an L that wraps the SE corner (user, 2026-10-22), cantilevered 3 m off the SE end wall
    # and off the apron face, so it looks both down Airport Rd and along the apron.  .1 shows the end leg running past the corner (that is the
    # end of the apron leg); seven tall panes on the end leg over grey spandrels, a glass roof sloping up to the walls with a hip at the corner.
    # Gone by the 2017 imagery.  The apron leg's length (13 m) is a guess; no photo shows that face.
    wx, wz = 75.5, 13.0  # SE end wall, apron face
    ox, oz = wx + 3.0, wz + 3.0  # outer faces
    ez0, ax0 = 5.5, 65.5  # far ends of the end leg and of the apron leg
    for y0, y1, sw in ((4.0, 5.1, SLATE), (5.1, 8.5, GLASS)):
        m.box(wx, ox, y0, y1, ez0, wz, sw, top=False)
        m.box(ax0, ox, y0, y1, wz, oz, sw, top=False)
    under(wx, ox, 4.0, ez0, wz, SLATE)
    under(ax0, ox, 4.0, wz, oz, SLATE)
    lc = (wx, 6.0, wz)  # inside the corner
    m.poly([(ox, 8.5, ez0), (ox, 8.5, oz), (wx, 9.5, wz), (wx, 9.5, ez0)], GLASS, lc)
    m.poly([(ax0, 8.5, oz), (ox, 8.5, oz), (wx, 9.5, wz), (ax0, 9.5, wz)], GLASS, lc)
    m.poly(
        [(wx, 8.5, ez0), (ox, 8.5, ez0), (wx, 9.5, ez0)],
        GLASS,
        (wx + 1.0, 8.8, ez0 + 1.0),
    )
    m.poly(
        [(ax0, 8.5, wz), (ax0, 8.5, oz), (ax0, 9.5, wz)],
        GLASS,
        (ax0 + 1.0, 8.8, wz + 1.0),
    )
    for i in range(8):
        z = ez0 + i * (oz - ez0) / 7
        m.box(ox, ox + 0.12, 5.1, 8.5, z - 0.07, z + 0.07, DGREY)
    for i in range(8):
        x = ax0 + i * (ox - 1.5 - ax0) / 7
        m.box(x - 0.07, x + 0.07, 5.1, 8.5, oz, oz + 0.12, DGREY)
    roof_vents(m, [(-70, 4), (-65, 10)], 10.0)
    roof_vents(m, [(0, 5), (10, 8)], 8.1)
    roof_vents(m, [(60, 0), (66, 6)], 10.0)
    # covered walkway from the garage to the landside (aerial 2017: 7.5 m wide, x -39.2..-31.7; user, 2026-10-21: it must not hang).  It runs on
    # piers from the garage's NE face (z -46.8) at a floor height of 5.2 m, over the awning line, into a brick head-house at the foot of the NW
    # section (x -43.5..-27, out to z -21.6 in the aerial; the NW awning starts at its SE side).
    m.box(-43.5, -27.0, 0, 7.4, -21.6, -16.0, BRICKD, top=False)
    m.box(-43.7, -26.8, 7.4, 7.8, -21.8, -15.9, DGREY)
    m.box(-41.0, -38.0, 0.3, 3.2, -21.72, -21.6, GLASS)
    m.box(-39.2, -31.7, 5.2, 7.4, -46.8, -21.6, BRICKD)
    m.box(-39.4, -31.5, 7.4, 7.7, -47.0, -21.6, DGREY)
    under(-39.2, -31.7, 5.2, -46.8, -21.6, DGREY)
    for z in (-44.0, -36.0, -28.0):
        for x in (-38.8, -32.7):
            m.box(x, x + 0.6, 0, 5.2, z, z + 0.6, CREAM)
    for z in (-44.0, -38.0, -32.0, -26.0):  # window slots along both sides
        m.window((1, 0, 0), (-31.7, 5.8, z), (0, 0, 1), 3.5, 1.1)
        m.window((-1, 0, 0), (-39.2, 5.8, z), (0, 0, 1), 3.5, 1.1)

    # Boarding bays (2026-12-27): raised, floor at 4.1 m, where the moving jetways of gen_parking.py stand with their backs to the building:
    # GATES 2-4 on the NE face, 18 m to the left of each spot (xc = s - 86 + 18), over the canopy; GATE 1 a corridor along the north
    # wing's NW end wall, round its corner.  Authored x = footprint x - 5, z = footprint z - 17.5.
    def bay(x0, x1, z0, z1, posts):
        m.box(x0, x1, 3.8, 7.25, z0, z1, CREAM, top=False)
        m.box(x0 - 0.1, x1 + 0.1, 7.25, 7.5, z0, z1 + 0.1, DGREY)
        under(x0, x1, 3.8, z0, z1, DGREY)
        for x, z in posts:
            m.box(x - 0.25, x + 0.25, 0, 3.8, z - 0.25, z + 0.25, CREAM)

    for xc in (-23.0, 18.0, 59.0):
        bay(xc - 2.3, xc + 2.3, 12.8, 17.4, [(xc - 1.8, 16.9), (xc + 1.8, 16.9)])
        m.window((0, 0, 1), (xc - 1.0, 4.1, 17.4), (1, 0, 0), 2.0, 2.6)
    bay(
        -89.0,
        -85.8,
        9.5,
        24.7,
        [(-88.5, 10.2), (-88.5, 17.6), (-88.5, 24.2), (-86.5, 24.2)],
    )
    m.window((-1, 0, 0), (-89.0, 4.1, 21.4), (0, 0, 1), 2.0, 2.6)
    # centre the whole footprint (x -86..76, z -52..17) on the origin
    m.pos = [(x + 5.0, y, z + 17.5) for x, y, z in m.pos]
    m.mirror_x()
    return m


GARAGE_SHIFT = (
    7.2,
    1.75,
)  # measured footprint centre in the old placement's frame (x along bearing 148, z along bearing 58), see garage22()


def garage22():
    """Terminal parking garage ("22" roundel), "Mk 12": rebuilt 2026-10-22 from the Esri Wayback 2017-05-03 zoom-20 tiles (0.09 m/px), rotated into
    this frame and corrected for the image lean (0.22 m per metre of height toward -z, 0.19 toward -x; that correction turns the apparent 4.7 m tier
    step into 4.1 m, the user's estimate), and checked against MS-1270.213.3 with a fitted camera (docs/cyxd/compare/parkade-render-*.png).
    Frame (before the final mirror): +X = bearing 148 = the FRONT, toward Airport Rd, +Z = bearing 58 (NE, toward the terminal = "east").
    Coordinates below are in the frame of the old placement (53.570567, -113.524067); the mesh is re-centred by GARAGE_SHIFT at the end and the
    placement moved to match, so the footprint (and its exclusion) is centred.

    - Plan: SW face z -35.4, NE face z 38.9 (74.3 m).  Back x -49.8, except a notch at the NE back corner (x -44.8 for z > 12.5).
    - Ground parking and three decks (L1 4.0, L2 7.2, L3 10.4 m).  Each deck is a flat U (west arm, north arm, east arm) round a central bay
      (z -17.8..19.5, median z 1.6) that holds the sloped floor between that deck and the one below: from the deck at x 33.2 (the front of the bay)
      down to the deck below at x -11.1 (the back of the bay), where it runs on under the north arm.  The slopes are stacked 3.2 m apart; the
      lowest lands on the ground.  In front of x 33.2 the bay is flat deck again, out to the stepped front.
    - Stepped front: four segments across (west arm, west lane, east lane, east arm), each 5.65 m behind the one to its west; each deck 4.15 m
      behind the one below.  L3 fronts x 55.9 / 50.25 / 44.6 / 38.95.  Brown boards with a pale cap round every deck edge, including the returns.
    - Stair towers with mono-pitch roofs, high at the front, brown front face: three on the SW face (back corner, middle, front; the middle one
      is confirmed by the user and lines up with the crosswalk on Flying Club Rd), a narrow one at the notch (with the airside "22" roundel on its
      NW face), the lift housing on the north arm (roof falls to the east), and the angled tower with the front "22" roundel at the front of the
      east lane / east arm, standing on L2 and rising past L3 (roof falls to the west).
    - Deck heights are an estimate; the open ground storey only looks taller because it has no boards round it (user, 2026-10-22).
    """
    m = fmesh()
    CONC, BOARD, DECK = BEIGE, BRONZE, WALL
    Y = (0.0, 4.0, 7.2, 10.4)  # ground, L1, L2, L3
    SL = 0.45  # slab thickness
    ZW, ZE = -35.4, 38.9  # SW and NE faces
    XBK, XBK2, ZN = -49.8, -44.8, 12.5  # back face, back face in the notch (z > ZN)
    ZB0, ZM, ZB1 = -17.8, 1.6, 19.5  # bay walls and median
    XBB, XBF = (
        -11.1,
        33.2,
    )  # back of the bay (foot of each slope), front of the bay (top of each slope)
    TIER, SETB = 4.15, 5.65
    ZS = (ZW, ZB0, ZM, ZB1, ZE)  # front segments, west to east

    def fronts(k):
        return [55.9 - s * SETB + (3 - k) * TIER for s in range(4)]

    def ys(k, x):
        """Height of slope k (deck k at XBF down to deck k-1 at XBB) at x."""
        lo = Y[k - 1] + (0.05 if k == 1 else 0.0)
        return lo + (Y[k] - lo) * (x - XBB) / (XBF - XBB)

    def slab(xa, xb, za, zb, y):
        m.box(xa, xb, y - SL, y, za, zb, CONC, top=False)
        m.poly(
            [(xa, y, za), (xb, y, za), (xb, y, zb), (xa, y, zb)],
            DECK,
            (xa, y - 5.0, za),
        )
        m.poly(
            [(xa, y - SL, za), (xb, y - SL, za), (xb, y - SL, zb), (xa, y - SL, zb)],
            DGREY,
            (xa, y + 5.0, za),
        )

    def column(x, z, ya, yb, head=True):
        if yb - ya < 1.2:
            return
        m.box(x - 0.35, x + 0.35, ya, yb, z - 0.35, z + 0.35, CONC)
        if head and yb - ya > 2.0:  # corbelled head (Street View 15)
            m.box(x - 0.55, x + 0.55, yb - 0.45, yb, z - 0.55, z + 0.55, CONC)

    def spaced(a, b, step):
        n = max(1, round((b - a) / step))
        return [a + i * (b - a) / n for i in range(n + 1)]

    def outline(k):
        """Deck k's outer edge, counter-clockwise seen from above in (x, z) (x right, z up): SW side, stepped front, NE side, notched back."""
        F = fronts(k)
        p = [(XBK, ZW), (F[0], ZW)]
        for s in range(4):
            p += (
                [(F[s], ZS[s + 1])]
                if s == 3
                else [(F[s], ZS[s + 1]), (F[s + 1], ZS[s + 1])]
            )
        p += [(F[3], ZE), (XBK2, ZE), (XBK2, ZN), (XBK, ZN)]
        q = []  # drop repeated points
        for pt in p:
            if not q or (abs(pt[0] - q[-1][0]) > 1e-6 or abs(pt[1] - q[-1][1]) > 1e-6):
                q.append(pt)
        return q

    def boards(pts, y0, y1, cap):
        """Brown boards (t = 0.25 thick, outside the line) round a closed counter-clockwise rectilinear outline, with a pale cap.  Edges along z
        stop at the corners; edges along x reach over them (+t at a convex corner, -t at a reflex one) so no two faces are coplanar.
        """
        t = 0.25
        n = len(pts)
        for i in range(n):
            a, b = pts[i], pts[(i + 1) % n]
            d = (b[0] - a[0], b[1] - a[1])
            o = (d[1], -d[0])  # outward normal of a counter-clockwise polygon
            ol = math.hypot(*o)
            o = (o[0] / ol, o[1] / ol)
            if abs(d[1]) < 1e-6:  # along x
                prev, nxt = pts[i - 1], pts[(i + 2) % n]

                def conv(p0, p1, p2):
                    return (p1[0] - p0[0]) * (p2[1] - p1[1]) - (p1[1] - p0[1]) * (
                        p2[0] - p1[0]
                    ) > 0

                ea = t if conv(prev, a, b) else -t
                eb = t if conv(a, b, nxt) else -t
                sgn = 1 if d[0] > 0 else -1
                xa, xb = a[0] - sgn * ea, b[0] + sgn * eb
                za, zb = sorted((a[1], a[1] + o[1] * t))
                xa, xb = sorted((xa, xb))
            else:
                za, zb = sorted((a[1], b[1]))
                xa, xb = sorted((a[0], a[0] + o[0] * t))
            m.box(xa, xb, y0, y1, za, zb, BOARD, top=False)
            m.box(xa, xb, y1, y1 + cap, za, zb, CONC)
            m.box(xa, xb, y0 - 0.25, y0, za, zb, CONC, top=False)

    def prism_z(prof, za, zb, sw):
        """Convex (x, y) profile extruded between z = za and zb."""
        c = (
            sum(p[0] for p in prof) / len(prof),
            sum(p[1] for p in prof) / len(prof),
            (za + zb) / 2,
        )
        m.poly([(x, y, za) for x, y in prof], sw, c)
        m.poly([(x, y, zb) for x, y in prof], sw, c)
        for i in range(len(prof)):
            (xa, ya), (xb, yb) = prof[i], prof[(i + 1) % len(prof)]
            m.poly([(xa, ya, za), (xb, yb, za), (xb, yb, zb), (xa, ya, zb)], sw, c)

    def prism_x(prof, xa, xb, sw):
        """Convex (z, y) profile extruded between x = xa and xb."""
        c = (
            (xa + xb) / 2,
            sum(p[1] for p in prof) / len(prof),
            sum(p[0] for p in prof) / len(prof),
        )
        m.poly([(xa, y, z) for z, y in prof], sw, c)
        m.poly([(xb, y, z) for z, y in prof], sw, c)
        for i in range(len(prof)):
            (za, ya), (zb, yb) = prof[i], prof[(i + 1) % len(prof)]
            m.poly([(xa, ya, za), (xb, ya, za), (xb, yb, zb), (xa, yb, zb)], sw, c)

    # ground deck under the whole building and out to the lowest front
    F1 = fronts(1)
    m.poly(
        [(XBK, 0.03, ZW), (F1[0], 0.03, ZW), (F1[0], 0.03, ZE), (XBK, 0.03, ZE)],
        DGREY,
        (0.0, -5.0, 0.0),
    )
    # ground-level side boards (Street View 15): block plinth and a brown board, open above them up to the L1 board
    for zz, s in ((ZW, -1), (ZE, 1)):
        xb0 = XBK if s < 0 else XBK2
        xb1 = F1[0] - 6.0 if s < 0 else F1[3] - 6.0
        zi, zo = sorted((zz, zz + s * 0.3))
        m.box(xb0 + 1.0, xb1, 0, 0.9, zi, zo, TANBLK)
        m.box(xb0 + 1.0, xb1, 0.9, 2.4, zi, zo, BOARD)

    for k in (1, 2, 3):
        y = Y[k]
        F = fronts(k)
        # flat U and the flat front strips of the bay
        slab(XBK, F[0], ZW, ZB0, y)  # west arm
        slab(XBK, XBB, ZB0, ZN, y)  # north arm, west of the notch
        slab(XBK2, XBB, ZN, ZB1, y)  # north arm, in the notch
        slab(XBK2, F[3], ZB1, ZE, y)  # east arm
        slab(XBF, F[1], ZB0, ZM, y)  # bay front, west lane
        slab(XBF, F[2], ZM, ZB1, y)  # bay front, east lane
        # slope k: down toward the back, from this deck at XBF to the deck below at XBB (the lowest lands on the ground)
        yb, yf = ys(k, XBB), Y[k]
        m.poly(
            [(XBB, yb, ZB0), (XBF, yf, ZB0), (XBF, yf, ZB1), (XBB, yb, ZB1)],
            DECK,
            (XBB, yb - 5.0, ZM),
        )
        prism_z(
            [(XBB, yb), (XBF, yf), (XBF, yf + 0.15), (XBB, yb + 0.15)],
            ZM - 0.2,
            ZM + 0.2,
            CONC,
        )  # low median curb

        def under(d):
            """The slope's underside (or the soffit of its edge beams, d below it), cut off where it would go into the ground."""
            xu = (
                XBB
                if yb - d > 0.03
                else XBB + (d + 0.03 - yb) / (yf - yb) * (XBF - XBB)
            )
            return [(xu, yb - d + (yf - yb) * (xu - XBB) / (XBF - XBB)), (XBF, yf - d)]

        (xu, yu), _ = under(SL)
        m.poly(
            [(xu, yu, ZB0), (XBF, yf - SL, ZB0), (XBF, yf - SL, ZB1), (xu, yu, ZB1)],
            DGREY,
            (xu, yu + 5.0, ZM),
        )
        (xu, yu), _ = under(SL + 0.4)
        for za, zb in (
            (ZB0, ZB0 + 0.4),
            (ZB1 - 0.4, ZB1),
        ):  # edge beams down both sides
            prism_z(
                [(xu, yu), (XBF, yf - SL - 0.4), (XBF, yf), (XBB, yb)]
                + ([(XBB, yu)] if xu > XBB else []),
                za,
                zb,
                CONC,
            )
        # parapets where the arms look down on the slope: both bay walls and the north arm's edge (the photo shows a pale wall with the dark gap
        # under it where the slope runs on beneath the north arm)
        m.box(XBB, XBF, y, y + 1.05, ZB0 - 0.25, ZB0, CONC)
        m.box(XBB, XBF, y, y + 1.05, ZB1, ZB1 + 0.25, CONC)
        m.box(XBB - 0.25, XBB, y - SL - 0.3, y + 1.05, ZB0 - 0.25, ZB1 + 0.25, CONC)
        # brown boards round the whole deck: deep spandrels (about 1.9 m of the 3.2 m storey; MS-1270.213.3 and Street View 15 show only narrow slots)
        boards(outline(k), y - 0.95, y + 0.95, 0.15)
        # posts for this storey (floor below at Y[k-1] or the slope below, up to this deck's underside)
        top = y - SL
        bot = Y[k - 1]
        for xx in spaced(XBK + 0.8, F[0] - 1.6, 8.5):  # SW side
            column(xx, ZW + 0.8, bot, top)
        for xx in spaced(XBK2 + 0.8, F[3] - 1.6, 8.5):  # NE side
            column(xx, ZE - 0.8, bot, top)
        for zz in spaced(ZW + 0.8, ZN - 0.8, 8.5)[1:-1]:  # back
            column(XBK + 0.8, zz, bot, top, False)
        for zz in spaced(ZN + 0.8, ZE - 0.8, 8.5)[1:-1]:
            column(XBK2 + 0.8, zz, bot, top, False)
        for s in range(4):  # a post near every corner of the stepped front
            for zz in (ZS[s] + 0.8, ZS[s + 1] - 0.8):
                column(F[s] - 1.6, zz, bot, top)
        for zz in (ZB0 - 0.6, ZB1 + 0.6):  # along the bay walls, on the arm side
            for xx in spaced(XBK + 8.5, F[0 if zz < 0 else 3] - 9.0, 8.5):
                column(xx, zz, bot, top)
        for zz in (
            ZB0 + 0.6,
            ZM,
            ZB1 - 0.6,
        ):  # under the bay: from the slope (or ground) below to the slope above
            for xx in spaced(XBB + 6.0, XBF - 2.0, 9.0):
                column(xx, zz, ys(k - 1, xx) if k > 1 else 0.0, ys(k, xx) - SL, False)
            for xx in spaced(XBK + 8.5, XBB - 2.0, 8.5):  # under the north arm
                column(xx, zz, bot, top, False)
        for zz in (ZB0 + 0.6, ZM, ZB1 - 0.6):  # under the flat front of the bay
            for xx in spaced(XBF + 4.0, F[1 if zz < ZM else 2] - 1.6, 8.0):
                column(xx, zz, bot if k == 1 else Y[k - 1], top)
    # top deck: stall lines, lamp standards (dark poles with a T head, Street View and MS-1270.213.3), bollards on the median of the top slope
    y3 = Y[3]
    F3 = fronts(3)
    for za, zb, xa, xb, side in (
        (ZW, ZB0, XBK + 2.0, F3[0] - 2.0, (ZW + 0.3, ZW + 5.5, ZB0 - 5.5, ZB0 - 0.3)),
        (ZB1, ZE, XBK2 + 2.0, F3[3] - 2.0, (ZB1 + 0.3, ZB1 + 5.5, ZE - 5.5, ZE - 0.3)),
    ):
        for xs_ in [xa + 2.7 * i for i in range(int((xb - xa) / 2.7) + 1)]:
            for z0_, z1_ in ((side[0], side[1]), (side[2], side[3])):
                m.poly(
                    [
                        (xs_ - 0.06, y3 + 0.02, z0_),
                        (xs_ + 0.06, y3 + 0.02, z0_),
                        (xs_ + 0.06, y3 + 0.02, z1_),
                        (xs_ - 0.06, y3 + 0.02, z1_),
                    ],
                    YELLOW,
                    (xs_, y3 - 5.0, z0_),
                )
    for zs_ in [
        ZB0 + 1.5 + 2.7 * i for i in range(int((ZB1 - ZB0 - 3.0) / 2.7) + 1)
    ]:  # north arm: nose-in rows facing the back
        for x0_, x1_ in ((XBK + 0.3, XBK + 5.5), (XBB - 5.5, XBB - 0.3)):
            if zs_ > ZN and x0_ < XBK2:
                continue
            m.poly(
                [
                    (x0_, y3 + 0.02, zs_ - 0.06),
                    (x1_, y3 + 0.02, zs_ - 0.06),
                    (x1_, y3 + 0.02, zs_ + 0.06),
                    (x0_, y3 + 0.02, zs_ + 0.06),
                ],
                YELLOW,
                (x0_, y3 - 5.0, zs_),
            )

    def lamp(x, z, y0, h=7.0, d=(0, 1)):
        m.box(x - 0.1, x + 0.1, y0, y0 + h, z - 0.1, z + 0.1, DARK)
        m.box(
            x - 0.6 * abs(d[0]) - 0.12,
            x + 0.6 * abs(d[0]) + 0.12,
            y0 + h,
            y0 + h + 0.2,
            z - 0.6 * abs(d[1]) - 0.12,
            z + 0.6 * abs(d[1]) + 0.12,
            DGREY,
        )

    for xx in spaced(XBK + 4.0, F3[0] - 4.0, 13.0):
        lamp(xx, ZB0 - 0.6, y3)
    for xx in spaced(XBK2 + 4.0, F3[3] - 4.0, 13.0):
        lamp(xx, ZB1 + 0.6, y3)
    for zz in spaced(ZB0 + 4.0, ZB1 - 4.0, 13.0):
        lamp(XBB - 0.6, zz, y3, d=(1, 0))
    for xx in spaced(XBB + 5.0, XBF - 3.0, 11.0):
        lamp(xx, ZM, ys(3, xx) + 0.15)
    for xx in spaced(XBB + 2.0, XBF - 1.0, 4.4):
        m.box(
            xx - 0.25,
            xx + 0.25,
            ys(3, xx) + 0.15,
            ys(3, xx) + 1.0,
            ZM - 0.25,
            ZM + 0.25,
            CONC,
        )
    # stair housings on the SW edge of the top deck (MS-1270.213.3: brown front face, pale sides, mono-pitch roof high at the front, nothing
    # showing on the SW face below the top deck; aerial: 3.8 m wide)
    for xa, xb in ((-47.7, -42.6), (-9.0, -3.0), (46.0, 52.6)):
        prism_z(
            [(xa, y3), (xb, y3), (xb, y3 + 4.6), (xa, y3 + 2.4)],
            ZW + 0.3,
            ZW + 4.1,
            CONC,
        )
        m.box(xb, xb + 0.12, y3, y3 + 4.6, ZW + 0.3, ZW + 4.1, BOARD)
        m.box(xa + 1.2, xa + 2.4, y3 + 0.4, y3 + 2.2, ZW + 4.1, ZW + 4.16, DARK)  # door
    # narrow stair at the notch, roof high at the back (photo: the pale sloped housing behind the north arm)
    prism_z(
        [(XBK, 0.0), (XBK + 5.6, 0.0), (XBK + 5.6, y3 + 1.4), (XBK, y3 + 3.4)],
        ZN - 3.3,
        ZN,
        CONC,
    )
    # a second "22" roundel on the airside, high on this stair's NW face toward the apron (user, 2026-10-22: there is one airside; no photo
    # shows it, so the spot is a guess)
    number_disc(m, XBK - 0.02, y3 + 2.0, ZN - 1.65, (-1, 0), 1.1, "22")
    # lift housing on the north arm: tall brown west face, roof falling to the east, a door on the front face
    prism_x(
        [(11.6, y3), (19.8, y3), (19.8, y3 + 2.8), (11.6, y3 + 5.4)], -28.0, -21.0, CONC
    )
    m.box(-28.0, -21.0, y3, y3 + 5.4, 11.48, 11.6, BOARD)
    m.box(-21.0, -20.92, y3, y3 + 2.2, 12.6, 13.6, DARK)
    # angled stair tower with the "22" roundel at the front of the east lane / east arm: stands on L2, rises past L3, roof falls to the west;
    # the roundel faces the front (it reads as an ellipse from MS-1270.213.3 and face-on from Airport Rd, Street View 14)
    tz0, tz1, tx0, tx1 = 19.95, 25.25, 39.5, 45.8
    prism_x(
        [(tz0, Y[2]), (tz1, Y[2]), (tz1, y3 + 3.8), (tz0, y3 + 1.2)], tx0, tx1, CONC
    )
    m.box(tx1, tx1 + 0.12, Y[2], y3 + 1.2, tz0, tz1, BOARD)
    number_disc(m, tx1 + 0.14, y3 + 1.9, (tz0 + tz1) / 2 + 0.8, (1, 0), 1.2, "22")
    # vehicle entrance at ground level in front of the west arm (MS-1270.213.3: yellow bollards and a pay booth): a gate island with two ticket
    # posts, a short barrier boom over each lane and yellow bollards.  Centred on the west arm's front segment (ZW..ZB0, the building's west
    # quarter; user 2026-11-07); at z -23 the east boom reached past the step onto the set-back west lane
    ze, xe = (ZW + ZB0) / 2, F1[0] + 1.0
    m.box(xe, xe + 5.5, 0, 0.2, ze - 0.9, ze + 0.9, CONC)
    for xp in (xe + 1.5, xe + 3.5):
        m.box(xp - 0.2, xp + 0.2, 0.2, 1.5, ze - 0.35, ze + 0.35, DGREY)
    for zb0, zb1 in (
        (0.9, 3.0),
        (3.0, 5.0),
        (5.0, 7.0),
        (-3.0, -0.9),
        (-5.0, -3.0),
        (-7.0, -5.0),
    ):
        stripe = RED if (int(abs(zb0)) // 2) % 2 == 0 else WHITE
        m.box(xe + 1.5, xe + 1.62, 1.1, 1.22, ze + zb0, ze + zb1, stripe)
    for xb_, zb_ in (
        (xe + 0.3, -0.7),
        (xe + 0.3, 0.7),
        (xe + 5.1, -0.7),
        (xe + 5.1, 0.7),
        (xe + 1.5, -7.4),
        (xe + 1.5, 7.4),
    ):
        m.box(xb_ - 0.2, xb_ + 0.2, 0, 1.0, ze + zb_ - 0.2, ze + zb_ + 0.2, YELLOW)
    m.pos = [(x - GARAGE_SHIFT[0], y, z - GARAGE_SHIFT[1]) for x, y, z in m.pos]
    m.mirror_x()
    return m


# Hangar 25 (the barrel vault by Kingsway, 1930s to c.2000; the Millard Health building stands there now) ---------------------------------
# Position: mean of the 1944, 1948 and two 1960 archive verticals, each fitted to the runway intersections and Hangar 14 (residuals 3-14 m;
# about +-20 m; docs/cyxd/hangar25-photos/SOURCES.md).  The vault runs parallel to its apron (bearing 57.78), which lies along the NW side and
# wraps round the SW end, where the doors are.  H25_AXIS turns that frame (a = metres NE along the vault, c = metres NW across it) into the
# airport frame; gen_aprons.py, gen_parking.py and the site exclusion below share it.  The 1938 hangar stands at a = 85 on the same line.
H25_X, H25_Y, H25_BRG = -410.0, -308.0, 57.78


def h25_axis(a, c):
    """Hangar 25 frame (a along the vault to the NE, c across it to the NW) -> airport frame (x east, y north)."""
    s, k = math.sin(math.radians(H25_BRG)), math.cos(math.radians(H25_BRG))
    return (H25_X + a * s - c * k, H25_Y + a * k + c * s)


def _h25_ll(a, c):
    x, y = h25_axis(a, c)
    return (53.57248965775836 + y / 111200.0, -113.52043460802926 + x / 66170.0)


def hangar25():
    """Hangar 25 from the c.1989 photos EA-819-79 (SW door end) and EA-819-81 (NE end), with the plan from the 1944 aerial (55 x 52 m).
    White clapboard barrel vault, crest about 16 m; tall flat-topped blocks at both ends of the door wall; eight door leaves (glazed below,
    bare panels above); two-storey flat-roofed wings down both sides; the NE end wall has a long row of windows; chimney and boiler house on
    the NW side.  Heights are scaled from the photos (about +-10 %); the lower NE wall and the wings' ground floors are partly guessed.
    Frame: +Z = door end (heading 237.78, SW), +X = NW (apron side), -X = SE (landside).
    """
    m = fmesh()
    m.frame = WHITE
    hw, zf, zb = 21.0, 28.0, -28.0
    xse, xnw = -26.0, 27.0  # outer walls of the wings
    arch = barrel(m, -hw, hw, zb, zf, 11.0, 5.0, WHITE, METAL, n=20)
    for z, sgn in ((zf, 1), (zb, -1)):  # dark roof edge on the end walls
        for i in range(20):
            xa, xb = -hw + 2 * hw * i / 20, -hw + 2 * hw * (i + 1) / 20
            ya, yb = arch(xa), arch(xb)
            zo = z + sgn * 0.12
            m.poly(
                [(xa, ya - 0.3, zo), (xb, yb - 0.3, zo), (xb, yb, zo), (xa, ya, zo)],
                DGREY,
                ((xa + xb) / 2, ya, z - sgn),
            )
            m.poly(
                [(xa, ya, z), (xb, yb, z), (xb, yb, zo), (xa, ya, zo)],
                DGREY,
                ((xa + xb) / 2, ya - 5, z),
            )
    # door end: tall blocks, header and eight leaves
    bz = zf - 7.0
    for xa, xb in ((xse - 0.6, -19.8), (19.8, xnw + 0.6)):
        m.box(xa, xb, 0, 13.4, bz, zf + 0.35, WHITE, top=False)
        m.box(xa - 0.15, xb + 0.15, 13.4, 13.7, bz - 0.15, zf + 0.5, DGREY)
    m.box(-19.8, 19.8, 0, 10.0, zf, zf + 0.05, DARK, top=False)
    xs = [-19.8 + 4.95 * i for i in range(9)]
    leaves(m, zf + 0.05, xs, 0, 6.6, PANEL)
    leaves(m, zf + 0.05, xs, 6.6, 9.9, TANBLK)
    for x in xs[1:-1]:
        m.box(x - 0.09, x + 0.09, 0, 10.0, zf, zf + 0.37, DGREY)
    for x in xs[:-1]:
        pane_z(m, 1, zf + 0.3, x + 2.475, 2.6, 4.0, 3.7, cols=4, rows=3, sw=PANEL)
    door_z(m, 1, zf + 0.3, xs[0] + 1.6, 0.9, 2.1, leaf=PANEL)
    m.box(-19.8, 19.8, 10.0, 11.2, zf, zf + 0.6, WHITE)
    m.box(-19.8, 19.8, 11.2, 11.45, zf, zf + 0.8, TAUPE)
    # two-storey side wings, from the NE end wall to the blocks
    for xo, xi, sgn in ((xse, -hw, -1), (xnw, hw, 1)):
        xa, xb = min(xo, xi), max(xo, xi)
        m.box(xa, xb, 0, 7.4, zb, bz, WHITE, top=False)
        ra, rb = (xa - 0.15, xb) if sgn < 0 else (xa, xb + 0.15)
        m.box(ra, rb, 7.4, 7.65, zb - 0.15, bz, DGREY)
        rows_x(m, sgn, xo, zb + 1.0, bz - 1.0, 4.7, 14, 0.9, 1.8)
        rows_z(m, -1, zb, xa + 0.4, xb - 0.4, 4.8, 2, 1.0, 1.6)
    rows_x(m, -1, -hw, zb + 1.5, bz - 1.0, 8.6, 14, 2.5, 1.2)  # SE clerestory
    rows_x(m, -1, xse, zb + 5.0, bz - 4.0, 1.4, 9, 1.2, 1.4)
    door_x(m, -1, xse, zb + 3.0, 1.0, 2.1)
    door_x(m, -1, xse, bz - 2.0, 1.0, 2.1)
    rows_x(m, 1, xnw, zb + 5.0, 2.0, 1.4, 6, 1.2, 1.4)
    door_x(m, 1, xnw, zb + 3.0, 1.0, 2.1)
    for z in (-10.27, -9.73):  # ladder up the NW wall above the wing roof
        m.box(hw, hw + 0.15, 7.65, 12.0, z - 0.03, z + 0.03, DGREY)
    for k in range(14):
        m.box(hw + 0.08, hw + 0.12, 7.9 + 0.3 * k, 7.94 + 0.3 * k, -10.27, -9.73, DGREY)
    # boiler house and chimney on the NW side near the door end
    m.box(xnw, xnw + 3.0, 0, 6.4, 6.0, 14.0, WHITE, top=False)
    m.box(xnw, xnw + 3.15, 6.4, 6.6, 5.85, 14.15, DGREY)
    prism(m, _circ(xnw + 1.5, 9.0, 0.45, n=12), 6.6, 15.0, TANBLK)
    # NE end wall: the row of windows, a vehicle door and lower windows
    rows_z(m, -1, zb, -17.6, 17.8, 8.1, 14, 2.1, 2.7)
    m.box(-13.4, -6.4, 0, 4.9, zb - 0.12, zb, WHITE)
    m.box(-13.0, -6.8, 0, 4.6, zb - 0.2, zb - 0.12, DGREY)
    rows_z(m, -1, zb, -3.0, 18.0, 3.8, 9, 1.8, 1.7)
    door_z(m, -1, zb, -4.8, 1.0, 2.1)
    m.box(-0.05, 0.05, 15.9, 17.0, zb + 0.5, zb + 0.6, DGREY)  # crest mast

    # the square logo board of both photos (unread: white, a blue and red emblem, a blue band along the foot)
    def board(put):
        put(-1.25, 1.25, -1.4, 1.4, 0.0, 0.15, WHITE)
        put(-1.1, 1.1, -1.25, -0.65, 0.15, 0.2, BLUE)
        put(-0.5, 0.8, 0.55, 1.1, 0.15, 0.2, BLUE)
        put(0.25, 0.8, -0.4, 0.55, 0.15, 0.2, BLUE)
        put(-0.5, 0.1, -0.4, 0.35, 0.15, 0.2, RED)

    xb = xse - 0.6
    board(
        lambda u0, u1, v0, v1, o0, o1, sw: m.box(
            xb - o1, xb - o0, 6.6 + v0, 6.6 + v1, zf - 3.3 + u0, zf - 3.3 + u1, sw
        )
    )
    board(
        lambda u0, u1, v0, v1, o0, o1, sw: m.box(
            19.4 + u0, 19.4 + u1, 9.4 + v0, 9.4 + v1, zb - o1, zb - o0, sw
        )
    )
    # "25" roundels: the round sign of EA-819-79 on the SE block, and (user, 2026-12-21) on the apron side and the NE end
    number_disc(m, xse - 0.6, 10.9, zf - 3.3, (-1, 0), 1.1, "25")
    number_disc(m, xnw + 0.6, 10.9, zf - 3.3, (1, 0), 1.1, "25")
    number_disc(m, -19.4, 9.4, zb, (0, -1), 0.95, "25")
    m.mirror_x()
    return m


# North hangar complex (1944 repair depot; old Aircraft Repair Ltd / Northwest Industries) -------------------------------------
# Replaces the six generic "North ..." boxes of docs/cyxd/historic-buildings-genericbuilding.xml (SKIP in gen_buildings.py).  Those sat about
# 140 m too far south-east (the 1944 photo's georeference was off at that distance); the whole set was moved by (-68 m E, +122 m N) and the
# main block, shop and annex snapped to the 2016 OSM outlines (main 325242997, shop 325241183, annex 325243177).  Bay 3 and the narrow
# outbuilding take the common offset only (both gone by 2016) and were nudged a few metres clear of the north apron (see STATUS.md).
def north_main():
    """Main repair hangar, outer extent OSM way 325242997 (2016): 171 x 94 m, long front facing south (heading 180.19).  Two separate bays as in
    the 1944 photo (the 2014 blue-grey centre strip is dropped): bay 1 (west) 85 m, a 6 m open gap (GUESS: it looks 5-10 m in the 1944 crop),
    bay 2 (east) 80 m.  Each bay has five red saw-tooth bays (ridges run E-W, glazed risers face north), 41 m wide in the middle of each bay: 18.3 m pitch, each a 14 m
    aged-red slope and a 4 m flat strip (2017 aerial, 2026-12; rise 3 m GUESSED), flat grey margins, its own end walls on the gap, a dark north band (north-west-complex.jpg, ~4.2 px/m).
    Walls cream corrugated, eaves 9.5 m.  Three sliding doors per bay on the south face (GUESS), windows elsewhere.
    Built in image coordinates (E from the west end, S from the south front) and converted to the model frame (+X = west, +Z = south).
    """
    m = fmesh()
    L, D = 171.0, 94.0
    hx, hz = L / 2, D / 2
    EV, RISE = 9.5, 3.0
    BAYS = (
        (0.0, 85.0, 17.0, 58.0),
        (91.0, 171.0, 112.0, 153.0),
    )  # E range of the bay, E range of its saw-teeth

    def X(e):
        return hx - e

    def Z(s):
        return hz - s

    def flat(e0, e1, s0, s1, y, sw):
        m.poly(
            [
                (X(e0), y, Z(s0)),
                (X(e1), y, Z(s0)),
                (X(e1), y, Z(s1)),
                (X(e0), y, Z(s1)),
            ],
            sw,
            (X((e0 + e1) / 2), y - 5, Z((s0 + s1) / 2)),
        )

    S0, P, NB = 0.8, 18.3, 5
    PT = 14.0  # the tooth itself; the rest of the pitch is flat grey roof (2017 aerial)
    S1 = S0 + P * NB - 1.0  # 91.3, short of the dark north band
    zf = hz
    for b0, b1, e0, e1 in BAYS:
        m.box(X(b1), X(b0), 0, EV, -hz, hz, CREAM, top=False)
        flat(b0, e0, S0, S1, EV, GREY)
        flat(e1, b1, S0, S1, EV, GREY)
        flat(b0, b1, 0, S0, EV, GREY)
        flat(b0, b1, S1, D, EV, GREY)
        em = (e0 + e1) / 2
        for k in range(NB):
            s0 = S0 + k * P
            s1 = s0 + PT
            flat(e0, e1, s1, min(s0 + P, S1), EV, GREY)
            sm = (s0 + s1) / 2
            m.poly(
                [
                    (X(e0), EV, Z(s0)),
                    (X(e1), EV, Z(s0)),
                    (X(e1), EV + RISE, Z(s1)),
                    (X(e0), EV + RISE, Z(s1)),
                ],
                DRED,
                (X(em), EV - 5, Z(sm)),
            )
            zr = Z(s1)  # glazed riser facing north (-Z)
            m.poly(
                [
                    (X(e0), EV, zr),
                    (X(e1), EV, zr),
                    (X(e1), EV + RISE, zr),
                    (X(e0), EV + RISE, zr),
                ],
                GLASS,
                (X(em), EV + 1, zr + 5),
            )
            n = int((e1 - e0) / 3.4)
            for i in range(n + 1):
                xm = X(e0 + (e1 - e0) * i / n)
                m.box(xm - 0.07, xm + 0.07, EV, EV + RISE, zr - 0.12, zr, DGREY)
            m.box(
                X(e1), X(e0), EV + RISE - 0.2, EV + RISE, zr - 0.18, zr + 0.1, DGREY
            )  # head flashing
            for e in (e0, e1):  # end wedges above the flat margins
                m.poly(
                    [(X(e), EV, Z(s0)), (X(e), EV, Z(s1)), (X(e), EV + RISE, Z(s1))],
                    CREAM,
                    (X(em), EV + 1, Z(sm)),
                )
        parapet(m, X(b1), X(b0), -hz, hz, EV, EV + 0.7, 0.3, TRIM)
        # darker north band (the plan crop shows a dark strip along the north edge); 6 cm proud of the parapet's north and end faces, which it
        # used to share (z-fighting along the back, user 2026-11-07)
        m.box(X(b1) - 0.06, X(b0) + 0.06, EV, EV + 1.8, -hz - 0.06, -hz + 2.5, DGREY)
        # south (apron) face: three sliding doors 22 x 7.5 m, personnel doors between them, clerestory windows above
        w = b1 - b0
        dcs = [b0 + 16.0, b0 + w / 2, b1 - 16.0]
        for ec in dcs:
            xc = X(ec)
            xs = [xc - 11 + 5.5 * i for i in range(5)]
            m.box(xc - 11, xc + 11, 0, 7.5, zf, zf + 0.1, DARK)
            leaves(m, zf + 0.1, xs, 0, 7.3, DOORG, front=1, post=DGREY)
            m.box(xc - 11.3, xc + 11.3, 7.5, 7.8, zf, zf + 0.25, TRIM)  # header
            rows_z(m, 1, zf, xc - 11, xc + 11, 8.1, 6, 2.2, 1.0)
        for ea, eb in zip(dcs[:-1], dcs[1:]):
            door_z(m, 1, zf, X((ea + eb) / 2), 1.1, 2.3)
        # north face: window band and doors (GUESSED)
        rows_z(m, -1, -hz, X(b1) + 4.0, X(b0) - 4.0, 5.2, int(w / 5.3), 1.6, 1.4)
        for ec in (b0 + 0.25 * w, b0 + 0.75 * w):
            door_z(m, -1, -hz, X(ec), 1.2, 2.4)
    # end walls: outer ends and the gap faces
    for sgn, e in ((1, 0.0), (-1, 85.0), (1, 91.0), (-1, 171.0)):
        rows_x(m, sgn, X(e), -40.0, 40.0, 4.5, 8, 2.0, 1.4)
    door_x(m, 1, X(0.0), -40.0, 1.2, 2.4)
    door_x(m, -1, X(171.0), -40.0, 1.2, 2.4)
    roof_vents(
        m,
        [
            (X(e), Z(s))
            for e, s in (
                (5, 20),
                (5, 45),
                (5, 70),
                (80, 25),
                (80, 60),
                (92.5, 25),
                (92.5, 60),
                (166, 20),
                (166, 45),
                (166, 70),
                (70, 88),
                (103, 88),
            )
        ],
        EV,
    )
    m.mirror_x()
    return m


def north_shop():
    """Shop / office west of the main block (OSM 325241183 centre and axis; 48 x 29 m from the 1944 photo, 7 m, flat roof), front south.
    Everything but size and height is a guess."""
    m = fmesh()
    W, D, H = 48.25, 29.0, 7.0
    x0, x1, z0, z1 = -W / 2, W / 2, -D / 2, D / 2
    m.box(x0, x1, 0, H, z0, z1, WALL, top=False)
    m.box(x0 - 0.2, x1 + 0.2, H, H + 0.3, z0 - 0.2, z1 + 0.2, DGREY)
    parapet(m, x0 - 0.2, x1 + 0.2, z0 - 0.2, z1 + 0.2, H + 0.3, H + 0.8, 0.25, TRIM)
    for z, sgn in ((z1, 1), (z0, -1)):
        rows_z(m, sgn, z, x0 + 2, x1 - 2, 1.7, 11, 1.6, 1.6)
        rows_z(m, sgn, z, x0 + 2, x1 - 2, 4.4, 11, 1.6, 1.6)
    door_z(m, 1, z1, 0.0, 1.8, 2.4)
    m.box(-2.4, 2.4, 2.9, 3.1, z1, z1 + 1.6, DGREY)  # entrance canopy
    for sgn, xp in ((1, x1), (-1, x0)):
        rows_x(m, sgn, xp, -11.0, 11.0, 1.7, 4, 1.6, 1.6)
        rows_x(m, sgn, xp, -11.0, 11.0, 4.4, 4, 1.6, 1.6)
    m.mirror_x()
    return m


def north_annex():
    """Annex north of the main block (OSM 325243177 centre and axis; 44 x 44 m, 8 m eaves, 3 m ridge along the front-back axis from the 1944
    photo).  Cladding, doors and windows guessed."""
    m = fmesh()
    W, D, H = 44.0, 44.0, 8.0
    x0, x1, z0, z1 = -W / 2, W / 2, -D / 2, D / 2
    m.box(x0, x1, 0, H, z0, z1, CREAM, top=False)
    m.gable(
        x0 - 0.3,
        x1 + 0.3,
        H,
        3.0,
        z0 - 0.3,
        z1 + 0.3,
        along_z=True,
        sw_roof=ROOF,
        sw_wall=CREAM,
    )
    m.box(-5.0, 5.0, 0, 5.5, z1, z1 + 0.1, DARK)  # roller door (south face)
    leaves(m, z1 + 0.1, [-5.0, 0.0, 5.0], 0, 5.3, DOORG, front=1, post=DGREY)
    door_z(m, 1, z1, -12.0, 1.1, 2.3)
    rows_z(m, 1, z1, x0 + 3, x1 - 3, 6.0, 6, 1.6, 1.0)
    rows_z(m, -1, z0, x0 + 3, x1 - 3, 4.0, 8, 1.8, 1.4)
    for sgn, xp in ((1, x1), (-1, x0)):
        rows_x(m, sgn, xp, z0 + 3, z1 - 3, 4.0, 7, 1.8, 1.4)
    m.mirror_x()
    return m


def north_bay3():
    """East bay, separate (1944 photo; gone by 2016): 70 x 53 m, 12 m walls, 4 m gabled steel roof, gable end (doors) facing south."""
    m = fmesh()
    W, D, H = 70.0, 53.0, 12.0
    x0, x1, z0, z1 = -W / 2, W / 2, -D / 2, D / 2
    m.box(x0, x1, 0, H, z0, z1, CREAM, top=False)
    m.gable(
        x0 - 0.3,
        x1 + 0.3,
        H,
        4.0,
        z0 - 0.3,
        z1 + 0.3,
        along_z=True,
        sw_roof=METAL,
        sw_wall=CREAM,
    )
    m.box(
        -23.0, 23.0, 0, 9.5, z1, z1 + 0.1, DARK
    )  # one wide opening, four leaves (GUESS)
    leaves(
        m,
        z1 + 0.1,
        [-23.0 + 11.5 * i for i in range(5)],
        0,
        9.3,
        DOORG,
        front=1,
        post=DGREY,
    )
    m.box(-23.4, 23.4, 9.5, 9.8, z1, z1 + 0.25, TRIM)
    door_z(m, 1, z1, -28.0, 1.1, 2.3)
    for sgn, xp in ((1, x1), (-1, x0)):
        rows_x(m, sgn, xp, z0 + 4, z1 - 4, 6.5, 8, 2.2, 1.6)
    rows_z(m, -1, z0, x0 + 6, x1 - 6, 6.5, 10, 2.0, 1.6)
    m.mirror_x()
    return m


def north_outbuilding():
    """Narrow outbuilding at the north edge (1944 photo; 18 x 40 m, 6 m walls, 2 m gabled roof along its length), roller door at the south end."""
    m = fmesh()
    W, D, H = 18.0, 40.0, 6.0
    x0, x1, z0, z1 = -W / 2, W / 2, -D / 2, D / 2
    m.box(x0, x1, 0, H, z0, z1, CREAM, top=False)
    m.gable(
        x0 - 0.3,
        x1 + 0.3,
        H,
        2.0,
        z0 - 0.3,
        z1 + 0.3,
        along_z=True,
        sw_roof=METAL,
        sw_wall=CREAM,
    )
    m.box(-3.0, 3.0, 0, 4.4, z1, z1 + 0.1, DARK)
    leaves(m, z1 + 0.1, [-3.0, 0.0, 3.0], 0, 4.2, DOORG, front=1, post=DGREY)
    for sgn, xp in ((1, x1), (-1, x0)):
        rows_x(m, sgn, xp, z0 + 4, z1 - 4, 2.6, 5, 1.4, 1.1)
    m.mirror_x()
    return m


# placement ----------------------------------------------------------------------------------
# name -> (title, builder, lat, lon, heading, footprint W (across front), D (depth), extra exclusion margin)
HANGARS = [
    (
        "cyxd_hangar4",
        "Hangar 4 (yellow, arched door, faces the runway, OSM 325273554)",
        hangar4,
        53.573457,
        -113.508430,
        270,
        71.1,
        33.5,
    ),
    (
        "cyxd_hangar5",
        "Hangar 5 (tan, bronze office, OSM 325270299)",
        hangar5,
        53.572793,
        -113.508364,
        270,
        53.1,
        43.3,
    ),
    (
        "cyxd_hangar6",
        "Hangar 6 (white and green, OSM 325267780)",
        hangar6,
        53.5721157,
        -113.5083680,
        270,
        44.3,
        41.7,
    ),
    (
        "cyxd_hangar7",
        "Hangar 7 (steel blue, OSM 325271251)",
        hangar7,
        53.571617,
        -113.508378,
        270,
        36.4,
        39.3,
    ),
    (
        "cyxd_hangar8",
        "Hangar 8 (pale blue-grey with end block, OSM 325268698)",
        hangar8,
        53.570358,
        -113.508293,
        270,
        66.3,
        52.9,
    ),
    (
        "cyxd_hangar11",
        "Hangar 11 (USAAF T3 barrel vault with annexes, OSM 325268748)",
        hangar11,
        53.569251,
        -113.508228,
        0,
        86.3,
        64.0,
    ),
    # 2026-11-03: centre of the hall + west wing from the 2017 / 2026 aerials (x 215.6, y -751.7 in the airport frame: 3.1 m W, 1.8 m N of the
    # OSM centroid); W 87.5 covers the 76.5 m hall + wing and the 5.5 m east lean-to with the symmetric exclusion
    (
        "cyxd_hangar14",
        "Hangar 14 (Alberta Aviation Museum, OSM 230718920)",
        hangar14,
        53.565730,
        -113.517176,
        180,
        87.5,
        100.0,
    ),
    (
        "cyxd_hangar18",
        "Hangar 18 (Edmonton Flying Club complex, traced from 2014 imagery)",
        hangar18,
        53.568498,
        -113.519742,
        48,
        88.0,
        84.0,
    ),
    (
        "cyxd_hangar38",
        "Hangar 38 (mustard yellow, OSM 230718902)",
        hangar38,
        53.573308,
        -113.529714,
        138,
        68.8,
        64.0,
    ),
    (
        "cyxd_hangar39",
        "Hangar 39 (pale-blue double hall, OSM 230718901, beside Hangar 38)",
        hangar39,
        53.574057,
        -113.5286471,
        138,
        96.2,
        92.6,
    ),
    # 2026-11-03: centre of the measured 72.8 x 51.4 m plan (2017 / 2014 aerials); within 1 m of the old placement, which was only 46 m deep
    (
        "cyxd_hangar40",
        "Hangar 40 (Canadian Helicopters: white block, brick office, blue-roofed hall; OSM 230718900)",
        hangar40,
        53.5749955,
        -113.5293974,
        228,
        72.8,
        51.4,
    ),
    # 2026-11-08: centre of the 47.4 x 33.2 m plan (hall + office strip) on the 2017 zoom-20 aerial, airport frame (-425.8, -125.7)
    (
        "cyxd_hangar30",
        "Hangar 30 (blue-grey steel hangar, 60 Flight Rd NW, KMC; OSM 325241205)",
        hangar30,
        53.5713590,
        -113.5268699,
        138.5,
        47.4,
        33.2,
    ),
    (
        "cyxd_hangar21",
        "Hangar 21 (old terminal, OSM 230718907; traced from the 2017 imagery)",
        hangar21,
        53.570940,
        -113.523178,
        51,
        162.0,
        70.0,
    ),
    # centre = the old placement (53.570567, -113.524067) moved by GARAGE_SHIFT (7.2 m toward bearing 148, 1.75 m toward 58); 114 m deep with the stepped front
    (
        "cyxd_garage22",
        "Terminal parking garage (22; measured from the 2017 imagery)",
        garage22,
        53.570520,
        -113.523987,
        58,
        116.0,
        76.0,
    ),
    (
        "cyxd_hangar25",
        "Hangar 25 (white barrel vault by Kingsway, on the Millard Health site)",
        hangar25,
        *_h25_ll(0.0, 0.0),
        H25_BRG + 180.0,
        54.0,
        56.0,
    ),
    (
        "cyxd_hangar3",
        "Hangar 3 (pale-blue flat-roofed hangar, traced from the 2017 imagery)",
        hangar3,
        53.5746740,
        -113.5085413,
        90,
        75.0,
        18.3,
    ),
    (
        "cyxd_hangar3_annex",
        "Hangar 3 tan block annex (south end)",
        hangar3_annex,
        53.5742475,
        -113.5085236,
        90,
        16.2,
        6.7,
    ),
    (
        "cyxd_bluehangar",
        "Dark-blue gabled hangar north of Hangar 3 (5 109 St NW, OSM 325272095)",
        bluehangar,
        53.5756456,
        -113.5083542,
        180,
        15.6,
        24.7,
    ),
    (
        "cyxd_tan_building",
        "Tan building west of the dark-blue hangar (Street View 2007 to 2014, 2017 aerial)",
        tanbuilding,
        53.5756344,
        -113.5091121,
        180,
        16.8,
        16.3,
    ),
    (
        "cyxd_deicer_tank",
        "Potassium acetate (runway de-icer) tank inside the 109 St fence north of Hangar 3 (Street View 2010)",
        deicer_tank,
        53.5751030,
        -113.5082372,
        0,
        1.7,
        3.0,
    ),
    (
        "cyxd_radio_masts",
        "Radio masts and shelter in the compound by the airside road (Street View 2007)",
        radio_masts,
        53.5776000,
        -113.5086881,
        0,
        14.0,
        38.0,
    ),
    # centre moved 6.5 m toward bearing 322 (2026-10-22): the 2014 plan runs from the SE wing's end to the apex of the round NW pavilion
    (
        "cyxd_hangar19",
        "Hangar 19 (General Aviation Centre, 77 Airport Rd: brick block, courtyard, stucco wings, round NW entrance; 2014 imagery)",
        hangar19,
        53.569204,
        -113.520643,
        232,
        84.0,
        32.0,
    ),
    (
        "cyxd_gs_hut",
        "ILS glideslope hut with checkerboard paint (infield, 16/34 runway side; west-lineup photo)",
        gs_hut,
        53.568983,
        -113.511000,
        0,
        8.0,
        14.0,
    ),
    (
        "cyxd_north_main",
        "North hangar complex: two sawtooth repair bays with a gap (1944 depot, extent of OSM 325242997)",
        north_main,
        53.578927,
        -113.522382,
        180.19,
        171.0,
        94.0,
    ),
    (
        "cyxd_north_shop",
        "North hangar complex: shop/office (OSM 325241183)",
        north_shop,
        53.579157,
        -113.524574,
        180.13,
        48.25,
        29.0,
    ),
    (
        "cyxd_north_annex",
        "North hangar complex: annex (OSM 325243177)",
        north_annex,
        53.579643,
        -113.523192,
        180.39,
        44.0,
        44.0,
    ),
    (
        "cyxd_north_bay3",
        "North hangar complex: east bay 3 (1944 photo, gone by 2016)",
        north_bay3,
        53.578727,
        -113.519032,
        180,
        70.0,
        53.0,
    ),
    (
        "cyxd_north_outbuilding",
        "North hangar complex: narrow outbuilding (1944 photo)",
        north_outbuilding,
        53.580156,
        -113.521028,
        180,
        18.0,
        40.0,
    ),
    (
        "cyxd_hangar20",
        "Hangar 20 (Esso building, 83 Airport Rd NW; traced from the 2014 imagery)",
        hangar20,
        53.569788,
        -113.521578,
        228,
        62.0,
        58.0,
    ),
]
MARGIN = 6.0


def place(out, excl, modellib, footprint):
    """Write the hangar models and append their placements / build exclusions to the generator's lists."""
    for name, title, fn, lat, lon, hdg, W, D in HANGARS:
        guid = fn().save(modellib / name, name)
        out.append((title, "%.8f" % lat, "%.8f" % lon, "%g" % hdg, guid))
        excl.append(
            (
                title,
                footprint(
                    "%.8f" % lat,
                    "%.8f" % lon,
                    "%g" % hdg,
                    -W / 2 - MARGIN,
                    W / 2 + MARGIN,
                    -D / 2 - MARGIN,
                    D / 2 + MARGIN,
                ),
            )
        )
        if name == "cyxd_hangar19":
            for k, (x, z, guid) in enumerate(H19_TREES):
                la, lo = footprint("%.8f" % lat, "%.8f" % lon, "%g" % hdg, x, x, z, z)[
                    0
                ]
                out.append(
                    (
                        "Tree by Hangar 19 (stock MSFS tree)",
                        "%.8f" % la,
                        "%.8f" % lo,
                        "%d" % (k * 137 % 360),
                        guid,
                    )
                )
    # Alberta Aviation Museum frontage (Bomarc, Norseman, memorial, Voodoo): origins are the OSM nodes, no exclusions needed
    import display_aircraft

    for name, title, fn, lat, lon in display_aircraft.DISPLAY:
        out.append(
            (title, "%.8f" % lat, "%.8f" % lon, "0", fn().save(modellib / name, name))
        )
    # Hangar 25's site: the Millard Health building (OSM 230718906) stands on the two hangars and the Chateau Nova hotel (OSM 230718905, 2005)
    # on Hangar 25's door apron.  Both are later than the hangars, so they go, with the car park's trees (user, 2026-12-21).
    site = [
        _h25_ll(a, c)
        for a, c in (
            (-66, 92),
            (-66, -50),
            (112, -50),
            (138, -24),
            (138, 66),
            (112, 92),
        )
    ]
    VEG_EXCL.append(("Hangar 25 and 1938 hangar site", site))
    # a generated building stood off the SE end of the old terminal (user, 2026-10-21, sim screenshot): clear the surroundings of the SE end and the
    # landside beside it (terminal frame, +Z = bearing 51, +X = bearing 141)
    excl.append(
        (
            "Old terminal: SE end and landside surroundings",
            footprint("53.57094000", "-113.52317800", "51", -20.0, 150.0, -95.0, -18.0),
        )
    )
    # the building between the garage and the terminal survived that (user, 2026-10-21): clear the whole block with polygons AND with an object
    # rectangle (a base-scenery object is not covered by the building polygons), terminal frame x -100..100, z -130..45 (garage and terminal plus walkway)
    block = footprint("53.57094000", "-113.52317800", "51", -100.0, 100.0, -130.0, 45.0)
    excl.append(("Old terminal and parking garage: whole block", block))
    # ExclusionRectangle is north-aligned: one rectangle round this rotated block (heading 51) was its whole lat/lon bounding box, ~50 % bigger,
    # and its NE corner removed the Esso frontage car park (2026-11-02).  Cover the block with 16 latitude bands instead, each only as wide as
    # the block is within the band (overshoot at most one band height, ~16 m, at the corners).
    for k, band in enumerate(_lat_bands(block, 16)):
        OBJECT_RECTS.append(
            (
                "old terminal and garage: remove sim-placed objects between them (band %d of 16)"
                % (k + 1),
                band,
            )
        )
    # trees pushing through Hangars 38 / 39 / 40 and between 38 and 39 (user, 2026-10-21): vegetation-free hull round all three plus a margin
    pts = []
    for name, title, fn, lat, lon, hdg, W, D in HANGARS:
        if name in ("cyxd_hangar38", "cyxd_hangar39", "cyxd_hangar40"):
            pts += footprint(
                "%.8f" % lat,
                "%.8f" % lon,
                "%g" % hdg,
                -W / 2 - 14.0,
                W / 2 + 14.0,
                -D / 2 - 14.0,
                D / 2 + 14.0,
            )
    VEG_EXCL.append(("Hangars 38, 39 and 40 and the ground between them", _hull(pts)))
    # trees in the strip between the garage and the terminal's landside (user, 2026-10-21; the conifer rows in the 2017 aerial), terminal frame
    VEG_EXCL.append(
        (
            "Between the parking garage and the old terminal",
            footprint("53.57094000", "-113.52317800", "51", -60.0, 100.0, -62.0, -22.0),
        )
    )


OBJECT_RECTS = (
    []
)  # (title, corners): ExclusionRectangle for base-scenery objects, written by gen_buildings.main()
VEG_EXCL = []  # (title, corners): polygons that also remove trees


def _lat_bands(corners, n):
    """Cover the convex polygon corners [(lat, lon)] with n axis-aligned rectangles (as corner lists), one per latitude band, each spanning
    the polygon's longitude extent within that band (polygon clipped to the band)."""
    from shapely.geometry import Polygon, box

    poly = Polygon([(lo, la) for la, lo in corners])
    lo0, la0, lo1, la1 = poly.bounds
    out = []
    for k in range(n):
        b0, b1 = la0 + (la1 - la0) * k / n, la0 + (la1 - la0) * (k + 1) / n
        x0, _, x1, _ = poly.intersection(box(lo0, b0, lo1, b1)).bounds
        out.append([(b0, x0), (b0, x1), (b1, x1), (b1, x0)])
    return out


def _hull(pts):
    """Convex hull of (lat, lon) points (monotone chain), counter-clockwise."""
    p = sorted(set(pts))

    def cross(o, a, b):
        return (a[0] - o[0]) * (b[1] - o[1]) - (a[1] - o[1]) * (b[0] - o[0])

    lo, up = [], []
    for q in p:
        while len(lo) >= 2 and cross(lo[-2], lo[-1], q) <= 0:
            lo.pop()
        lo.append(q)
    for q in reversed(p):
        while len(up) >= 2 and cross(up[-2], up[-1], q) <= 0:
            up.pop()
        up.append(q)
    return lo[:-1] + up[:-1]
