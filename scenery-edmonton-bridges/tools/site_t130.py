"""T130 Capital Line and CN over 118 Avenue: the Capital Line LRT over 118 Avenue, a three-span concrete bridge

Sourced (docs/edmonton-bridges/reference/T130-118-avenue-lrt NOTES.md, HANDOFF-T2.md, geometry.json):
  * plan: OSM; deck levels, deck edges, openings (abutment stations) and skew: 2018 LiDAR (interchange.py);
  * Alberta Structure-Export.csv (77787-1): spans, girder type, published widths and skew;
  * 2019 aerial: checked against the deck outline, footways and lanes.
Assumed (flagged): girder count and depth, columns, 5.0 m clearance limit (none published), 4:1 slopes, lane lines at 3.6 m, no lamps, one deck for all the tracks.
"""

import sys

from bridgelib import *
import deck_marks
import interchange

CODE, TITLE = "T130", "Capital Line and CN over 118 Avenue"
DATUM = 652.00
F = "T130-118-avenue-lrt"
LAT0, LON0 = 53.5705, -113.4585
SAMPLES = ROOT / "docs/edmonton-bridges/reference" / F / "elevation/t130-samples.json"
STEP = 6.0
LAST = None
MODEL = "br_t130_118_avenue_lrt"
VIEWS = [("a", 205.0, 35.0), ("b", 120.0, 30.0), ("c", 20.0, 60.0)]
PREVIEW_SPAN = 420.0
MAXAPP = 300.0
RAMP_W = 8.6
MAIN_W = 15.4
APPROACH_T = True  # the approaches meet the decks, off-centre on their OSM lines
KEEP_CLEAR = True  # no slope over the roads below
RAIL_SW = RAILSTEEL  # galvanized
NEAR_FIT = 27.0  # no first returns (vehicles, gantries) in the approach levels

CHAINS = {
    "LRT": dict(
        ways=[1097639220, 22976100, 22976101],
        far=15.4,
        rail=(0.0, 10.2, 20.0),
        app=(18.0, 18.0),
    ),
}
YH = {"under": [623985774, 623985775]}
RAIL = []
DECKS = [
    dict(name='LRT', ab='77787-1', chain='LRT', way=22976100, a0=0.3, skew=-0.69, spans=(22.9, 22.9, 14.6), wd=39.2, t=(-16.7, 22.5), n=14, cols=[-14.9, -9.8, -4.7, 0.4, 5.4, 10.5, 15.6, 20.7], cap_mid=True, r=0.5, gsw='CONCD', dmax=1.4, clr=5.0, lamps=0.0, level=(9.1, 9.1), rail=(0.0, 10.2, 20.0), lanes=1),
]  # fmt: skip
MARKS = {
    "LRT": dict(strips=[(1.7, 8.5, 0.9)]),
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
