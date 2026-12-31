"""N260 Scona / Connors roadworks on the south bank: five short road decks (B126 and neighbours), each a girder slab on abutments.
Street frames: concrete parapet 0.9 to 1 m with a metal top rail, no sidewalk, curved single-arm lamps at the outside edge.
Widths and side shifts of the three northern decks are from the 2019 aerial (they were 8 to 10 m wide and the sim's own bridge showed on
both sides), and so are those of the two southern ones, Scona Road and Connors Road over the road between them.  Those two have no rows in
profiles.csv, which had put them at river level, underground (William, 2026-12-29): their ends and levels are from the 2018 LiDAR grid.  Each deck follows its OSM way and its measured raised run.
"""

import approach
from bridgelib import *

CODE, TITLE = "N260", "Scona / Connors road bridges"
RIVER = 613.66
F, SITE = "N260-scona-connors", "N260-scona-connors"
# (way, width, shift to the left of the way, (from, to chainage, level at each) where the profile has none)
DECKS = [
    (22959547, 8.8, -0.8, (0.0, 50.0, 632.35, 630.3)),
    (34388891, 16.4, -1.8, (0.0, 43.0, 631.8, 631.15)),
    (22916470, 20.5, -1.0),
    (106711204, 12.8, 0.0),
    (106711230, 8.3, -1.4),
]

# painted lines from the 2019 aerial: way -> offsets left of the deck's middle: yellow (left) edge, lane dashes, white (right) edge
LINES = {
    22959547: (3.6, (0.0,), -3.6),
    34388891: (7.3, (3.4, -0.8), -4.8),
    22916470: (4.8, (0.9, -3.5), -7.6),
    106711204: (2.4, (-1.5,), -5.2),
    106711230: (3.5, (0.2,), -3.5),
}
SIDES = {106711204: (1,), 106711230: (-1,)}  # one bridge: no wall between the two


def paint(m, ax, a, b, y, lines):
    for t, sw, dash in lines:
        n = int((b - a) / 9.0)
        for s0, s1 in (
            [(a + 1 + 9 * i, a + 4 + 9 * i) for i in range(n)] if dash else [(a, b)]
        ):
            ribbon(
                m,
                ax,
                s0,
                s1,
                t - 0.08,
                t + 0.08,
                y,
                lambda s: y(s) + 0.02,
                sw,
                step=15.0,
                caps=False,
            )


def build():
    fr0 = Frame(53.5348, -113.4838)
    ax0 = fr0.axis(find_way(F, 22916470))
    mid = ax0.at(ax0.L / 2)
    lat0, lon0 = fr0.ll(*mid[:2])
    fr = Frame(lat0, lon0)
    m = BMesh()
    ax = None
    for way, w, off, *fix in DECKS:
        a_ = fr.axis(find_way(F, way))
        if off:
            a_ = Axis([a_.en(s, off) for s in a_.cum])
        ax = ax or a_
        if fix:
            a, b, ya, yb = fix[0]
            yf = lambda s, a=a, b=b, ya=ya, yb=yb: (
                ya + (yb - ya) * (s - a) / (b - a) - RIVER
            )
        else:
            a, b, _ = run_info(SITE, way)
            yf = deck_fit(F, way, RIVER, a, b)
        slab_bridge(
            m,
            a_,
            a,
            b,
            w,
            yf,
            depth=1.7,
            parapet_h=0.95,
            rail_sw=RAILSTEEL,
            piers=[(a + b) / 2] if b - a > 60 else [],
            lamps=[(a + 8, 1), (b - 8, 1)],
            sides=SIDES.get(way, (-1, 1)),
        )
        left, mid, right = LINES[way]
        lines = [(left, YELLOWR, False), (right, WHITE, False)]
        lines += [(t, WHITE, True) for t in mid]
        paint(m, a_, a, b, yf, lines)
        for sign, s_edge in ((-1, a), (1, b)):  # carry each road on into the hill
            approach.approach(
                m,
                fr,
                F,
                way,
                a_,
                s_edge,
                sign,
                yf(s_edge),
                w,
                RIVER,
                maxlen=70.0,
                tuck=True,
                lines=lines,
            )
    return dict(
        code=CODE,
        title=TITLE,
        lat0=lat0,
        lon0=lon0,
        alt=RIVER,
        parts=[("br_n260_scona_connors", m)],
        frame=fr,
        axis=ax,
    )
