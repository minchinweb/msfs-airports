"""H31 Henday / Terwillegar Drive: Terwillegar Drive over Henday Drive, one structure for both directions

Sourced (docs/edmonton-bridges/reference/H31-henday-terwillegar-drive NOTES.md, HANDOFF-T2.md, geometry.json):
  * plan: OSM; deck levels, deck edges, openings (abutment stations) and skew: 2018 LiDAR (interchange.py);
  * Alberta Structure-Export.csv (85015-1): spans, girder type, published widths and skew;
  * 2019 aerial: checked against the deck outline, footways and lanes.
Assumed (flagged): girder count and depth, columns, 5.0 m clearance limit (none published), 4:1 slopes, lane lines at 3.6 m, lamps on the outer barriers (places read from the 2019 aerial, height not measured).
"""

import sys

from bridgelib import *
import deck_marks
import interchange

CODE, TITLE = "H31", "Henday / Terwillegar Drive"
DATUM = 683.00
F = "H31-henday-terwillegar-drive"
LAT0, LON0 = 53.4442, -113.6002
SAMPLES = ROOT / "docs/edmonton-bridges/reference" / F / "elevation/h31-samples.json"
STEP = 6.0
LAST = None
MODEL = "br_h31_henday_terwillegar_drive"
VIEWS = [("a", 205.0, 35.0), ("b", 120.0, 30.0), ("c", 20.0, 60.0)]
PREVIEW_SPAN = 420.0
MAXAPP = 300.0
RAMP_W = 8.6
RAIL_SW = RAILSTEEL  # galvanized
MAIN_W = 12.0
APPROACH_T = True  # the approaches meet the decks, off-centre on their OSM lines
KEEP_CLEAR = True  # no slope over the roads below
NEAR_FIT = 27.0  # no first returns (vehicles, gantries) in the approach levels

CHAINS = {
    "E": dict(
        ways=[1276308476, 1276308475, 51717839, 22949369, 470595244, 470595243],
        far=12.0,
        app=(90.0, 90.0),
    ),
    "W": dict(
        ways=[470595250, 470595249, 44486885, 44486884, 1276067757, 1276067758],
        far=12.0,
        app=(90.0, 90.0),
    ),
}
YH = {"under": [22916031, 542170844]}
RAIL = []
DECKS = [
    dict(name='E', ab='85015-1', chain='E', way=22949369, a0=0.8, skew=0.07, spans=(46, 46), wd=10.79, t=(-5.16, 5.63), n=4, cols=[-3.4, 3.8], cap_mid=True, r=0.5, gsw='RUST', dmax=1.8, clr=5.0, lamps=0.0, bare=(1,), inner=0, lanes=3, carriage=10.8, t_c=0.0),
    dict(name='W', ab='85015-1', chain='W', way=44486885, twin='E', skew=0.07, spans=(46, 46), wd=11.04, t=(-5.41, 5.63), n=4, cols=[-3.6, 3.8], cap_mid=True, r=0.5, gsw='RUST', dmax=1.8, clr=5.0, lamps=0.0, bare=(1,), inner=0, lanes=3, carriage=10.8, t_c=0.0),
]  # fmt: skip
MARKS = {
    "E": dict(lamps=[(46.0, -1)]),
    "W": dict(lamps=[(46.0, -1)]),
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
