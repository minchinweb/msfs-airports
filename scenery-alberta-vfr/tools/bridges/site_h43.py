"""H43 Henday / Campbell Road (2011): Alberta 85089-1 (both carriageways and the east path over the Henday), and 85090-1 and -2, the Henday over
142 Street and the CN Westlock Subdivision.

Sourced (docs/edmonton-bridges/reference/H43-henday-campbell-road NOTES.md, HANDOFF-T2.md, geometry.json "alberta_structures"):
  * plan: OSM; heights and deck edges: 2018 LiDAR (interchange.py);
  * Alberta Structure-Export.csv: spans, girder type, clear roadway;
  * 2019 aerial: joints (abutment stations, skew), lane lines, medians, lamps.
Assumed (flagged): the Campbell Road structure drawn as three decks side by side, girder count and depth, columns, 5.4 m clearance (none published), 4:1 slopes.
"""

import sys

from bridgelib import *
import deck_marks
import interchange

CODE, TITLE = "H43", "Henday / Campbell Road, 142 Street and CN"
DATUM = 682.00
F = "H43-henday-campbell-road"
LAT0, LON0 = 53.631, -113.571
SAMPLES = ROOT / "docs/edmonton-bridges/reference" / F / "elevation/h43-samples.json"
STEP = 6.0
LAST = None
MODEL = "br_h43_henday_campbell_road"
VIEWS = [("a", 205.0, 35.0), ("b", 120.0, 30.0), ("c", 20.0, 60.0)]
PREVIEW_SPAN = 500.0
MAXAPP = 300.0
RAMP_W = 8.6
MAIN_W = 13.0
APPROACH_T = True  # the approaches meet the decks, off-centre on their OSM lines
KEEP_CLEAR = True  # no slope over the roads and tracks below

CHAINS = {
    "nb": dict(
        ways=[
            1096432842,
            458459412,
            458459399,
            170266841,
            458459406,
            458459408,
            170266844,
            1260466350,
        ],
        far=MAIN_W,
        inner=True,
    ),
    "sb": dict(
        ways=[
            458459404,
            194639804,
            458459407,
            458459403,
            194639800,
            458459398,
            458459409,
            194639801,
        ],
        far=MAIN_W,
        inner=True,
    ),
    "path": dict(
        ways=[1419884633, 1419884632, 846415264, 1419884634, 1419884635],
        far=3.0,
        app=(60.0, 60.0),
    ),
    "eb": dict(
        ways=[198515214, 1280503162, 135663280, 1289647773], far=MAIN_W, inner=True
    ),
    "wb": dict(
        ways=[135718947, 135759695, 135719078, 1275485463], far=MAIN_W, inner=True
    ),
}
YH = {
    "henday": [198515214, 1275485463],
    "st142": [325331192, 1442704593],
    "walk142": [1105405175],
}
RAIL = [37806760]
BASE = dict(gsw="CONCD", dmax=2.4, clr=5.4, r=0.6, cap_mid=True, lanes=1, lamps=0.0)
DECKS = [
    dict(BASE, name="N", ab="85089-1", chain="nb", way=170266841, skew=-0.34, a0=5.9, spans=(54.0, 51.2), wd=17.4, t=(-6.2, 11.1), carriage=16.7, n=6, cols=[-4.2, 2.5, 9.1], bare=(-1, 1)),
    dict(BASE, name="S", ab="85089-1", chain="sb", way=194639800, twin="N", spans=(54.0, 51.2), wd=17.6, t=(-7.43, 10.16), t1=(-4.52, 13.11), carriage=17.0, n=7, cols=[-5.4, 1.4, 8.2], bare=(1,)),
    dict(BASE, name="PATH", ab="85089-1", chain="path", way=846415264, twin="N", spans=(54.0, 51.2), wd=2.8, t=(-1.85, 0.87), t1=(-2.48, 0.34), wap=3.0, carriage=2.1, n=2, cols=[-0.5], inner=0, bare=(1,)),
    dict(BASE, name="E", ab="85090-2 E", chain="eb", way=135663280, skew=0.55, a0=9.9, spans=(49.0, 49.0), wd=16.0, t=(-9.76, 6.2), t1=(-7.57, 6.47), carriage=15.4, n=6, cols=[-7.8, -1.8, 4.2], bare=()),
    dict(BASE, name="W", ab="85090-1 W", chain="wb", way=135759695, skew=0.53, a0=8.0, spans=(49.0, 49.0), wd=13.5, t=(-6.16, 7.3), carriage=12.9, n=5, cols=[-4.2, 0.6, 5.3], bare=()),
]  # fmt: skip
MARKS = {
    "S": dict(
        dash=[5.73, 2.23, -1.77],
        strips=[(9.33, 10.16, 0.18)],
        lamps=[(24.5, -1), (100.0, -1)],
    ),
    "N": dict(
        dash=[6.16, 2.38, -1.41], strips=[(10.05, 11.1, 0.18), (-6.2, -5.75, 0.85)]
    ),
    "PATH": dict(strips=[(-1.85, 0.82, 0.05)], lamps=[(22.3, -1), (97.8, -1)]),
    "E": dict(
        yellow=[2.98],
        dash=[-0.85, -4.78],
        solid=[-7.12],
        lamps=[(12.0, -1), (101.5, -1)],
    ),
    "W": dict(
        yellow=[4.41], dash=[0.82], solid=[-2.87], lamps=[(12.0, -1), (100.0, -1)]
    ),
}


THIS = sys.modules[__name__]


def sample():
    interchange.sample(THIS)


def build():
    out = interchange.build(THIS)
    deck_marks.add(THIS, out["parts"][0][1])
    return out


if __name__ == "__main__":
    if "--sample" in sys.argv:
        sample()
