"""H348 Henday / 170 Street (2011): Alberta 85087-1, one steel structure for 170 Street and the east path over the Henday.

Sourced (docs/edmonton-bridges/reference/H348-henday-170-street NOTES.md, HANDOFF-T2.md, geometry.json "alberta_structures"):
  * plan: OSM; heights and deck edges: 2018 LiDAR (interchange.py);
  * Alberta Structure-Export.csv: spans, girder type, clear roadway;
  * 2019 aerial: joints (abutment stations, skew), lane lines, medians, lamps.
Assumed (flagged): the structure drawn as two decks side by side, weathering steel, the span order, girder count and depth, columns, 5.4 m clearance (none published), 4:1 slopes.
"""

import sys

from bridgelib import *
import deck_marks
import interchange

CODE, TITLE = "H348", "Henday / 170 Street"
DATUM = 684.00
F = "H348-henday-170-street"
LAT0, LON0 = 53.6089, -113.615
SAMPLES = ROOT / "docs/edmonton-bridges/reference" / F / "elevation/h348-samples.json"
STEP = 6.0
LAST = None
MODEL = "br_h348_henday_170_street"
VIEWS = [("a", 205.0, 35.0), ("b", 120.0, 30.0), ("c", 20.0, 60.0)]
PREVIEW_SPAN = 500.0
MAXAPP = 300.0
RAMP_W = 8.6
MAIN_W = 17.0
APPROACH_T = True  # the approaches meet the decks, off-centre on their OSM lines
KEEP_CLEAR = True  # no slope over the roads and tracks below

CHAINS = {
    "av": dict(ways=[-382743522, 301873124, 301873126], far=MAIN_W),
    "path": dict(ways=[595250851, 595250850, 595250853], far=3.0, app=(60.0, 60.0)),
}
YH = {"henday": [1264021467, 1275485462]}
RAIL = []
BASE = dict(
    ab="85087-1",
    gsw="RUST",
    spans=(62.0, 63.0),
    dmax=2.9,
    clr=5.4,
    r=0.6,
    cap_mid=True,
    lanes=1,
    lamps=0.0,
)
DECKS = [
    dict(BASE, name="N", chain="av", way=301873124, skew=-0.9, a0=-0.4, wd=19.5, t=(-10.23, 9.15), t1=(-12.16, 7.31), carriage=18.8, n=7, cols=[-8.2, -3.1, 2.0, 7.2], bare=(-1,)),
    dict(BASE, name="PATH", chain="path", way=595250850, twin="N", wd=2.5, t=(-2.01, 0.48), t1=(-1.5, 0.59), wap=3.0, carriage=1.9, n=2, cols=[-0.8], inner=0, bare=(1,)),
]  # fmt: skip
MARKS = {
    "N": dict(
        yellow=[-1.04],
        dash=[2.4, -4.98],
        strips=[(-10.23, -9.67, 0.85)],
        lamps=[(55.0, 1)],
    ),
    "PATH": dict(strips=[(-2.01, 0.44, 0.05)], lamps=[(74.7, -1)]),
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
