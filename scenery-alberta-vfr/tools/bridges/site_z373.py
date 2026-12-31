"""Z373 CN over 66 Street: the CN railway over 66 Street, two through plate girder bridges

Sourced (docs/edmonton-bridges/reference/Z373-66-street-cn NOTES.md, HANDOFF-T2.md, geometry.json):
  * plan: OSM; deck levels, deck edges, openings (abutment stations) and skew: 2018 LiDAR (interchange.py);
  * Alberta Structure-Export.csv (82249-1, 82249-2): spans, girder type, published widths and skew;
  * 2019 aerial: checked against the deck outline, footways and lanes.
Assumed (flagged): girder count and depth, columns, 5.0 m clearance limit (none published), 4:1 slopes, lane lines at 3.6 m, steel colour, girder depth below the track.
"""

import sys

from bridgelib import *
import deck_marks
import interchange

CODE, TITLE = "Z373", "CN over 66 Street"
DATUM = 653.00
F = "Z373-66-street-cn"
LAT0, LON0 = 53.5835, -113.4429
SAMPLES = ROOT / "docs/edmonton-bridges/reference" / F / "elevation/z373-samples.json"
STEP = 6.0
LAST = None
MODEL = "br_z373_66_street_cn"
VIEWS = [("a", 205.0, 35.0), ("b", 120.0, 30.0), ("c", 20.0, 60.0)]
PREVIEW_SPAN = 420.0
MAXAPP = 300.0
RAMP_W = 8.6
MAIN_W = 7.4
APPROACH_T = True  # the approaches meet the decks, off-centre on their OSM lines
KEEP_CLEAR = True  # no slope over the roads below
RAIL_SW = RAILSTEEL  # galvanized
NEAR_FIT = 27.0  # no first returns (vehicles, gantries) in the approach levels

CHAINS = {
    "N": dict(
        ways=[1308613065, 23426580, 23426579], far=7.4, rail=(0.45,), app=(90.0, 90.0)
    ),
    "S": dict(
        ways=[38454305, 38454282, 38454283, 1101741980],
        far=7.4,
        rail=(-0.3,),
        app=(90.0, 90.0),
    ),
}
YH = {"under": [698381830]}
RAIL = []
DECKS = [
    dict(name='N', ab='82249-1', chain='N', way=23426580, a0=1.0, skew=0.0, spans=(24.1,), wd=6.1, t=(-2.6, 3.5), n=3, cols=[-0.8, 1.7], cap_mid=True, r=0.5, gsw='RUST', dmax=0.5, clr=5.0, lamps=0.0, level=(6.330000000000041, 6.3799999999999955), through=1.1, rail=(0.45,), lanes=1),
    dict(name='S', ab='82249-2', chain='S', way=38454282, a0=1.3, skew=0.0, spans=(24.0,), wd=6.1, t=(-3.35, 2.75), n=3, cols=[-1.5, 0.9], cap_mid=True, r=0.5, gsw='RUST', dmax=0.5, clr=5.0, lamps=0.0, level=(6.3799999999999955, 6.3799999999999955), through=1.1, rail=(-0.3,), lanes=1),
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
