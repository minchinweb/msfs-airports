"""Z421 CN yard over 97 Street: both mouths of the 97 Street underpass (Alberta 74850-1, 1957, and 82076-1 and -2, 1981).

Sourced (docs/edmonton-bridges/reference/Z421-cn-97-street NOTES.md, geometry.json):
  * Alberta Structure-Export.csv: four concrete spans of 8.8 + 11.9 + 11.9 + 8.8 m, concrete columns and caps;
  * 2018 LiDAR: road and yard levels, both edges of the yard (52 m south and 38 m north of the origin), the retaining walls beside the road;
  * Google Street View, viewed 2026-12-27: rows of square columns with a cap, concrete edge beam with a low parapet, tan block retaining walls.
Assumed (flagged): member sizes, wall lengths.  There is no deck of ours: the sim's own yard, with its tracks, is the deck (William, 2026-12-29).
The sim's ground ran down from the yard to the road over the last 20 m, so it is levelled at yard height up to LIP metres inside each face, and
97 Street's trench is held at road level outside.  A strip of ballast LIP deep covers the slope that is left between the two.
"""

from bridgelib import *

CODE, TITLE = "Z421", "CN yard over 97 Street"
LAT0, LON0 = 53.5836, -113.4920
DATUM = 664.0
C = 1.0  # middle of the four spans, metres east of the origin
ROWS = (-11.9, 0.0, 11.9)  # column rows from there
HALF = 20.7
LIP = 7.0  # m, depth of the opening behind each face; a dark wall closes it
YARD = 5.6


def build():
    fr = Frame(LAT0, LON0)
    m = BMesh()
    ax = Axis([(C, -100.0), (C, 100.0)])  # s = north + 100, t positive to the west
    at = lambda n: n + 100.0
    level = [
        (
            "flatten",
            "Z421 CN yard",
            DATUM + YARD,
            [
                fr.ll(x, y)
                for x, y in (
                    (C - HALF, -52.0 + LIP),
                    (C + HALF, -52.0 + LIP),
                    (C + HALF, 38.0 - LIP),
                    (C - HALF, 38.0 - LIP),
                )
            ],
        )
    ]
    for face, back, road, wall in (
        (-52.0, -24.0, 0.3, profile([(-100, 3.4), (-52, 5.4)])),
        (38.0, 12.0, 0.2, profile([(38, 5.4), (90, 4.8)])),
    ):
        sg = 1 if back > face else -1
        back = face + sg * LIP
        a, b = sorted((at(face), at(back)))
        ribbon(m, ax, a, b, -HALF, HALF, 4.75, 5.62, CONC, sw_top=BALLAST, sw_bot=CONCD)
        f0, f1 = sorted((at(face) - sg * 0.02, at(face) + sg * 0.4))
        ribbon(m, ax, f0, f1, -HALF - 0.8, HALF + 0.8, 4.5, 6.35, CONC)
        for t in ROWS:
            ribbon(
                m,
                ax,
                *sorted((at(face) + sg * 0.6, at(back))),
                t - 0.45,
                t + 0.45,
                4.05,
                4.74,
                CONC
            )
            for i in range(2):
                s = at(face) + sg * (1.2 + 4.0 * i)
                prism(
                    m,
                    nose_plan(ax, s, t, 0.45, 0.4, 0.0, (False, False)),
                    road - 1.5,
                    4.04,
                    CONC,
                )
            ribbon(
                m,
                ax,
                *sorted((at(face) - sg * 0.6, at(face) + sg * (LIP - 0.5))),
                t - 0.55,
                t + 0.55,
                road - 1.0,
                road + 0.75,
                CONCD
            )
        w0, w1 = sorted((at(back) - sg * 0.4, at(back)))
        ribbon(m, ax, w0, w1, -HALF, HALF, road - 1.5, 4.74, DGREY)
        rect = lambda x0, x1, p, q: [
            fr.ll(x, y) for x, y in ((x0, p), (x1, p), (x1, q), (x0, q))
        ]
        p, q = sorted((face - sg * 2.0, face - sg * 14.0))
        level.append(
            (
                "flatten",
                "Z421 97 Street trench",
                DATUM + road,
                rect(C - 16.0, C + 16.0, p, q),
            )
        )
        out = -90.0 if sg > 0 else 88.0
        for t in (-HALF - 0.4, HALF + 0.4):
            ribbon(m, ax, a, b, t - 0.38, t + 0.38, road - 1.5, 4.74, CONCD)
            ribbon(
                m,
                ax,
                *sorted((at(out), at(face) - sg * 0.05)),
                t - 0.3,
                t + 0.3,
                road - 1.5,
                lambda s: wall(s - 100.0),
                PIERBEIGE,
                step=12.0
            )
    return dict(
        code=CODE,
        title=TITLE,
        lat0=LAT0,
        lon0=LON0,
        alt=DATUM,
        parts=[("br_z421_cn_97_street", m)],
        frame=fr,
        axis=ax,
        terrain_extra=level,
        views=[("a", 185.0, 15.0), ("b", 20.0, 20.0)],
        preview=dict(span=220.0, water=False),
    )
