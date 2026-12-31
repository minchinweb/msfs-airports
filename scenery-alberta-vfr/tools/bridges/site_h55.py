"""H55 Henday / 17 Street: 17 Street over Henday Drive

Sourced (docs/edmonton-bridges/reference/H55-henday-17-street NOTES.md, HANDOFF-T2.md, geometry.json):
  * plan: OSM; deck levels, deck edges, openings (abutment stations) and skew: 2018 LiDAR (interchange.py);
  * Alberta Structure-Export.csv (85070-1): spans, girder type, published widths and skew;
  * 2019 aerial: checked against the deck outline, footways and lanes.
Assumed (flagged): girder count and depth, columns, 5.0 m clearance limit (none published), 4:1 slopes, lane lines at 3.6 m, lamps on the outer barriers (places read from the 2019 aerial, height not measured), the widened east side: its edge (from the OSM lines), its level (that of the old deck) and its columns.
"""

import sys

from bridgelib import *
import deck_marks
import interchange

CODE, TITLE = "H55", "Henday / 17 Street"
DATUM = 727.00
F = "H55-henday-17-street"
LAT0, LON0 = 53.4385, -113.369
SAMPLES = ROOT / "docs/edmonton-bridges/reference" / F / "elevation/h55-samples.json"
STEP = 6.0
LAST = None
MODEL = "br_h55_henday_17_street"
VIEWS = [("a", 205.0, 35.0), ("b", 120.0, 30.0), ("c", 20.0, 60.0)]
PREVIEW_SPAN = 420.0
MAXAPP = 300.0
RAMP_W = 8.6
RAIL_SW = RAILSTEEL  # galvanized
MAIN_W = 4.8
APPROACH_T = True  # the approaches meet the decks, off-centre on their OSM lines
KEEP_CLEAR = True  # no slope over the roads below
NEAR_FIT = 27.0  # no first returns (vehicles, gantries) in the approach levels

CHAINS = {
    "S": dict(
        ways=[1256481417, 467463645, 467463640, 467537699, 467537700],
        far=4.8,
        app=(90.0, 90.0),
    ),
    "N": dict(
        ways=[470560201, 470560197, 467538294, 472814762, 1256481418],
        far=4.8,
        app=(90.0, 90.0),
    ),
}
YH = {"under": [23426479, 467463642, 1286216833, 1289615968]}
RAIL = []
DECKS = [
    dict(name='S', ab='85070-1', chain='S', way=467537699, a0=9.6, skew=-0.547, spans=(52.81, 51.91), wd=13.51, t=(-8.5, 5.01), n=5, cols=[-6.0, -1.5, 3.0], cap_mid=True, r=0.5, gsw='RUST', dmax=1.8, clr=5.0, lamps=0.0, bare=(1,), lanes=1, carriage=3.6, t_c=0.0),
    dict(name='N', ab='85070-1', chain='N', way=472814762, twin='S', skew=-0.547, spans=(51.91, 52.81), wd=9.61, t=(-4.6, 5.01), n=3, cols=[-2.6, 1.8], cap_mid=True, r=0.5, gsw='RUST', dmax=1.8, clr=5.0, lamps=0.0, bare=(1,), level_of='S', lanes=1, carriage=3.6, t_c=0.0),
]  # fmt: skip
MARKS = {
    "S": dict(
        strips=[(-8.0, -5.0, 0.18), (2.6, 5.01, 0.16)], lamps=[(29.0, -1), (71.0, -1)]
    ),
    "N": dict(strips=[(2.6, 5.01, 0.16)], lamps=[(33.0, -1), (75.0, -1)]),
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
