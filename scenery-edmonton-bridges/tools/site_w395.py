"""W395 CPKC over Whitemud Drive: the CPKC railway over Whitemud Drive

Sourced (docs/edmonton-bridges/reference/W395-whitemud-cpkc NOTES.md, HANDOFF-T2.md, geometry.json):
  * plan: OSM; deck levels, deck edges, openings (abutment stations) and skew: 2018 LiDAR (interchange.py);
  * Alberta Structure-Export.csv (81611-1): spans, girder type, published widths and skew;
  * 2019 aerial: checked against the deck outline, footways and lanes.
Assumed (flagged): girder count and depth, columns, 5.0 m clearance limit (none published), 4:1 slopes, lane lines at 3.6 m, no lamps.
"""

import sys

from bridgelib import *
import deck_marks
import interchange

CODE, TITLE = "W395", "CPKC over Whitemud Drive"
DATUM = 663.00
F = "W395-whitemud-cpkc"
LAT0, LON0 = 53.4804, -113.4907
SAMPLES = ROOT / "docs/edmonton-bridges/reference" / F / "elevation/w395-samples.json"
STEP = 6.0
LAST = None
MODEL = "br_w395_whitemud_cpkc"
VIEWS = [("a", 205.0, 35.0), ("b", 120.0, 30.0), ("c", 20.0, 60.0)]
PREVIEW_SPAN = 420.0
MAXAPP = 300.0
RAMP_W = 8.6
RAIL_SW = RAILSTEEL  # galvanized
MAIN_W = 11.4
APPROACH_T = True  # the approaches meet the decks, off-centre on their OSM lines
KEEP_CLEAR = True  # no slope over the roads below
NEAR_FIT = 27.0  # no first returns (vehicles, gantries) in the approach levels

CHAINS = {
    "R": dict(
        ways=[-382890246, 23245763, -1308985565],
        far=11.4,
        rail=(0.0, 4.65),
        app=(90.0, 90.0),
    ),
}
YH = {"under": [22892649, 26026195, 62049776, 297282290]}
RAIL = []
DECKS = [
    dict(name='R', ab='81611-1', chain='R', way=23245763, a0=-1.0, skew=0.0, spans=(31, 32), wd=11.22, t=(-3.38, 7.84), n=4, cols=[-1.6, 6.0], cap_mid=True, r=0.5, gsw='RUST', dmax=1.8, clr=5.0, lamps=0.0, rail=(0.0, 4.65), lanes=1),
]  # fmt: skip
MARKS = {}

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
