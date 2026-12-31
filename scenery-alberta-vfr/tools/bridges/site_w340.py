"""W340 Whitemud / Calgary Trail and Gateway Boulevard: Calgary Trail and Gateway Boulevard over Whitemud Drive

Sourced (docs/edmonton-bridges/reference/W340-whitemud-calgary-trail NOTES.md, HANDOFF-T2.md, geometry.json):
  * plan: OSM; deck levels, deck edges, openings (abutment stations) and skew: 2018 LiDAR (interchange.py);
  * Alberta Structure-Export.csv (82060-1, 82061-1): spans, girder type, published widths and skew;
  * 2019 aerial: checked against the deck outline, footways and lanes.
Assumed (flagged): girder count and depth, columns, 5.0 m clearance limit (none published), 4:1 slopes, lane lines at 3.6 m, no lamps.
"""

import sys

from bridgelib import *
import deck_marks
import interchange

CODE, TITLE = "W340", "Whitemud / Calgary Trail and Gateway Boulevard"
DATUM = 663.00
F = "W340-whitemud-calgary-trail"
LAT0, LON0 = 53.4805, -113.4943
SAMPLES = ROOT / "docs/edmonton-bridges/reference" / F / "elevation/w340-samples.json"
STEP = 6.0
LAST = None
MODEL = "br_w340_whitemud_calgary_trail"
VIEWS = [("a", 205.0, 35.0), ("b", 120.0, 30.0), ("c", 20.0, 60.0)]
PREVIEW_SPAN = 420.0
MAXAPP = 300.0
RAMP_W = 8.6
MAIN_W = 19.2
APPROACH_T = True  # the approaches meet the decks, off-centre on their OSM lines
KEEP_CLEAR = True  # no slope over the roads below
NEAR_FIT = 27.0  # no first returns (vehicles, gantries) in the approach levels

CHAINS = {
    "S": dict(
        ways=[
            1377675617,
            471464785,
            368774238,
            22916356,
            727163294,
            37691504,
            471464787,
            473795403,
        ],
        far=19.2,
        app=(90.0, 90.0),
    ),
    "N": dict(
        ways=[
            690960165,
            471464713,
            471464711,
            22916358,
            22940798,
            471464704,
            1275560996,
        ],
        far=19.2,
        app=(90.0, 90.0),
    ),
}
YH = {"under": [22916340, 62049776, 297282290]}
RAIL = []
DECKS = [
    dict(name='S', ab='82060-1', chain='S', way=22916356, ways=[22916356, 727163294], a0=0.5, skew=-0.09, spans=(30, 31.5), wd=25.13, t=(-16.03, 8.83), t1=(-15.85, 9.28), n=9, cols=[-14.4, -9.0, -3.6, 1.8, 7.2], cap_mid=True, r=0.5, gsw='CONCD', dmax=1.8, clr=5.0, lamps=0.0, level=(9.6, 8.95), lanes=5, carriage=18.0, t_c=-1.4),
    dict(name='N', ab='82061-1', chain='N', way=22916358, a0=6.8, skew=0.0, spans=(34.5, 38.6), wd=24.9, t=(-9.5, 15.4), n=9, cols=[-7.7, -2.4, 3.0, 8.3, 13.6], cap_mid=True, r=0.5, gsw='CONCD', dmax=1.8, clr=5.0, lamps=0.0, lanes=5, carriage=18.0, t_c=4.3),
]  # fmt: skip
MARKS = {
    "S": dict(strips=[(-15.44, -12.82, 0.18)]),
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
