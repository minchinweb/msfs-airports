"""H44 Henday / 127 Street (2011): Alberta 85091-1, one structure for both carriageways and the east path over the Henday and two ramps.

Sourced (docs/edmonton-bridges/reference/H44-henday-127-street NOTES.md, HANDOFF-T2.md, geometry.json "alberta_structures"):
  * plan: OSM; heights and deck edges: 2018 LiDAR (interchange.py);
  * Alberta Structure-Export.csv: spans, girder type, clear roadway;
  * 2019 aerial: joints (abutment stations, skew), lane lines, medians, lamps.
Assumed (flagged): the structure drawn as three decks side by side, girder count and depth, columns, 5.4 m clearance (none published), 4:1 slopes.
"""

import sys

from bridgelib import *
import deck_marks
import interchange

CODE, TITLE = "H44", "Henday / 127 Street"
DATUM = 682.00
F = "H44-henday-127-street"
LAT0, LON0 = 53.6391, -113.5453
SAMPLES = ROOT / "docs/edmonton-bridges/reference" / F / "elevation/h44-samples.json"
STEP = 6.0
LAST = None
MODEL = "br_h44_henday_127_street"
VIEWS = [("a", 205.0, 35.0), ("b", 120.0, 30.0), ("c", 20.0, 60.0)]
PREVIEW_SPAN = 500.0
MAXAPP = 300.0
RAMP_W = 8.6
MAIN_W = 12.0
APPROACH_T = True  # the approaches meet the decks, off-centre on their OSM lines
KEEP_CLEAR = True  # no slope over the roads and tracks below

CHAINS = {
    "nb": dict(
        ways=[
            1595497367,
            1434321417,
            1595497368,
            57973797,
            57973809,
            458470096,
            458470092,
            1595497369,
        ],
        far=MAIN_W,
        inner=True,
    ),
    "sb": dict(
        ways=[
            112514882,
            1595497373,
            57974226,
            458470101,
            458470097,
            57973955,
            1434321414,
        ],
        far=MAIN_W,
        inner=True,
    ),
    "path": dict(ways=[846276132, 846276133, 846276135], far=3.0, app=(60.0, 60.0)),
}
YH = {"henday": [135663281, 1281085897], "ramps": [57974635, 846276134]}
RAIL = []
BASE = dict(
    ab="85091-1",
    gsw="CONCD",
    spans=(52.87, 52.87),
    dmax=2.4,
    clr=5.4,
    r=0.6,
    cap_mid=True,
    lanes=1,
    lamps=0.0,
)
DECKS = [
    dict(BASE, name="N", chain="nb", way=57973797, skew=0.0, a0=1.1, wd=18.4, t=(-7.21, 6.6), t1=(-13.29, 5.1), carriage=13.2, n=7, cols=[-5.2, -1.9, 1.3, 4.6], bare=(-1, 1)),
    dict(BASE, name="S", chain="sb", way=57974226, twin="N", wd=19.4, t=(-7.85, 6.08), t1=(-14.18, 5.26), carriage=13.3, n=7, cols=[-5.8, -2.5, 0.8, 4.1], bare=(1,)),
    dict(BASE, name="PATH", chain="path", way=846276133, twin="N", wd=4.9, t=(-1.54, 1.69), t1=(-1.71, 3.16), wap=3.0, carriage=2.6, n=2, cols=[0.1], inner=0, bare=(1,)),
]  # fmt: skip
MARKS = {
    "S": dict(
        dash=[1.61, -2.06],
        solid=[-7.32],
        strips=[(5.29, 6.08, 0.18)],
        lamps=[(98.4, -1), (19.9, -1)],
    ),
    "N": dict(
        dash=[2.36, -1.16],
        solid=[-5.45],
        strips=[(5.87, 6.6, 0.18), (-7.21, -6.82, 0.85)],
    ),
    "PATH": dict(strips=[(-0.98, 1.65, 0.05)], lamps=[(14.8, -1), (93.6, -1)]),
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
