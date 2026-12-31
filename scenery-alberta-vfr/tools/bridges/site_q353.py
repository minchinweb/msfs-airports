"""Q353 CN over Highway 37: the CN railway over Highway 37, a single track

Sourced (docs/edmonton-bridges/reference/Q353-highway-37-cn NOTES.md, HANDOFF-T2.md, geometry.json):
  * plan: OSM; deck levels, deck edges, openings (abutment stations) and skew: 2018 LiDAR (interchange.py);
  * Alberta Structure-Export.csv (76895-1): spans, girder type, published widths and skew;
Assumed (flagged): girder count and depth, columns, 5.0 m clearance limit (none published), 4:1 slopes, lane lines at 3.6 m, girder colour; steel under every span (the record has timber end spans).
"""

import sys

from bridgelib import *
import deck_marks
import interchange

CODE, TITLE = "Q353", "CN over Highway 37"
DATUM = 665.00
F = "Q353-highway-37-cn"
LAT0, LON0 = 53.7148, -113.5581
SAMPLES = ROOT / "docs/edmonton-bridges/reference" / F / "elevation/q353-samples.json"
STEP = 6.0
LAST = None
MODEL = "br_q353_highway_37_cn"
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
    "R": dict(
        ways=[27209502, 27145160, 27145159],
        far=7.4,
        rail=(0.0,),
        app=(90.0, 90.0),
        off=1.2,
    ),
}
YH = {"under": [185219297]}
RAIL = []
DECKS = [
    dict(name='R', ab='76895-1', chain='R', way=27145160, a0=5.9, skew=0.0, spans=(3.2, 4.3, 17.1, 7.1, 4.4), wd=6.5, t=(-3.6, 2.9), n=3, cols=[-1.8, 1.1], cap_mid=True, r=0.5, gsw='RUST', dmax=1.5, clr=5.0, lamps=0.0, rail=(0.0,), lanes=1),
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
