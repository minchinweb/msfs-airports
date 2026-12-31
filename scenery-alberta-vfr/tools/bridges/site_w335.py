"""W335 Whitemud / 159 Street: 159 Street over Whitemud Drive

Sourced (docs/edmonton-bridges/reference/W335-whitemud-159-street NOTES.md, HANDOFF-T2.md, geometry.json):
  * plan: OSM; deck levels, deck edges, openings (abutment stations) and skew: 2018 LiDAR (interchange.py);
  * Alberta Structure-Export.csv (78071-1): spans, girder type, published widths and skew;
  * 2019 aerial: checked against the deck outline, footways and lanes.
Assumed (flagged): girder count and depth, columns, 5.0 m clearance limit (none published), 4:1 slopes, lane lines at 3.6 m, no lamps.
"""

import sys

from bridgelib import *
import deck_marks
import interchange

CODE, TITLE = "W335", "Whitemud / 159 Street"
DATUM = 663.00
F = "W335-whitemud-159-street"
LAT0, LON0 = 53.512, -113.5967
SAMPLES = ROOT / "docs/edmonton-bridges/reference" / F / "elevation/w335-samples.json"
STEP = 6.0
LAST = None
MODEL = "br_w335_whitemud_159_street"
VIEWS = [("a", 205.0, 35.0), ("b", 120.0, 30.0), ("c", 20.0, 60.0)]
PREVIEW_SPAN = 420.0
MAXAPP = 300.0
RAMP_W = 8.6
RAIL_SW = RAILSTEEL  # galvanized
MAIN_W = 8.4
APPROACH_T = True  # the approaches meet the decks, off-centre on their OSM lines
KEEP_CLEAR = True  # no slope over the roads below
NEAR_FIT = 27.0  # no first returns (vehicles, gantries) in the approach levels

CHAINS = {
    "S": dict(
        ways=[
            -113347900,
            114507881,
            471795531,
            297284111,
            931640572,
            114507880,
            471795539,
            262626051,
        ],
        far=8.4,
        app=(90.0, 90.0),
    ),
    "N": dict(
        ways=[
            1273637033,
            471795548,
            122292721,
            22916323,
            931640573,
            471795534,
            471795533,
            114507878,
            113347900,
        ],
        far=8.4,
        app=(90.0, 90.0),
    ),
}
YH = {"under": [37691756, 297284107]}
RAIL = []
DECKS = [
    dict(name='S', ab='78071-1', chain='S', way=297284111, ways=[297284111, 931640572], a0=-0.7, skew=0.0, spans=(24.5, 24.5), wd=14.22, t=(-7.8, 6.42), n=5, cols=[-6.0, -0.7, 4.6], cap_mid=True, r=0.5, gsw='CONCD', dmax=1.8, clr=5.0, lamps=0.0, bare=(1,), inner=0, lanes=2, carriage=7.2, t_c=0.0),
    dict(name='N', ab='78071-1', chain='N', way=22916323, ways=[22916323, 931640573], twin='S', skew=0.0, spans=(24.5, 24.5), wd=13.29, t=(-6.87, 6.42), n=5, cols=[-5.1, -0.2, 4.6], cap_mid=True, r=0.5, gsw='CONCD', dmax=1.8, clr=5.0, lamps=0.0, bare=(1,), inner=0, lanes=2, carriage=7.2, t_c=0.0),
]  # fmt: skip
MARKS = {
    "S": dict(strips=[(3.95, 6.42, 0.16), (-7.3, -3.9, 0.18)]),
    "N": dict(strips=[(3.95, 6.42, 0.16), (-6.37, -4.97, 0.18)]),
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
