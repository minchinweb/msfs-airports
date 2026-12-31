"""Y60 Highway 16 / Jennifer Heil Way: Jennifer Heil Way over Highway 16, one two-span structure for both directions

Sourced (docs/edmonton-bridges/reference/Y60-highway-16-jennifer-heil-way NOTES.md, HANDOFF-T2.md, geometry.json):
  * plan: OSM; deck levels, deck edges, openings (abutment stations) and skew: 2018 LiDAR (interchange.py);
  * Alberta Structure-Export.csv (82043-1): spans, girder type, published widths and skew;
Assumed (flagged): girder count and depth, columns, 5.0 m clearance limit (none published), 4:1 slopes, lane lines at 3.6 m, lamps at the piers (the street photos show them on the barriers, not their exact places).
"""

import sys

from bridgelib import *
import deck_marks
import interchange

CODE, TITLE = "Y60", "Highway 16 / Jennifer Heil Way"
DATUM = 674.00
F = "Y60-highway-16-jennifer-heil-way"
LAT0, LON0 = 53.5696, -113.9338
SAMPLES = ROOT / "docs/edmonton-bridges/reference" / F / "elevation/y60-samples.json"
STEP = 6.0
LAST = None
MODEL = "br_y60_highway_16_jennifer_heil_way"
VIEWS = [("a", 205.0, 35.0), ("b", 120.0, 30.0), ("c", 20.0, 60.0)]
PREVIEW_SPAN = 420.0
MAXAPP = 300.0
RAMP_W = 8.6
MAIN_W = 8.4
APPROACH_T = True  # the approaches meet the decks, off-centre on their OSM lines
KEEP_CLEAR = True  # no slope over the roads below
RAIL_SW = RAILSTEEL  # galvanized
NEAR_FIT = 27.0  # no first returns (vehicles, gantries) in the approach levels

CHAINS = {
    "N": dict(
        ways=[556408054, 1044398673, 23603736, 23603731, 313691990],
        far=8.4,
        app=(90.0, 90.0),
    ),
    "S": dict(
        ways=[748933437, 313691988, 45513344, 675748277, 1553098311],
        far=8.4,
        app=(90.0, 90.0),
    ),
}
YH = {"under": [313691995, 1289810051]}
RAIL = []
DECKS = [
    dict(name='N', ab='82043-1', chain='N', way=23603736, a0=7.0, skew=-0.22, spans=(40, 40), wd=9.98, t=(-5.34, 4.64), n=4, cols=[-3.5, 2.8], cap_mid=True, r=0.5, gsw='RUST', dmax=1.8, clr=5.0, lamps=0.0, bare=(1,), inner=0, level=(9.05, 8.75), lanes=2, carriage=7.2, t_c=0.0),
    dict(name='S', ab='82043-1', chain='S', way=45513344, twin='N', skew=-0.22, spans=(40, 40), wd=10.62, t=(-5.98, 4.64), n=4, cols=[-4.2, 2.8], cap_mid=True, r=0.5, gsw='RUST', dmax=1.8, clr=5.0, lamps=0.0, bare=(1,), inner=0, level=(8.75, 9.05), lanes=2, carriage=7.2, t_c=0.0),
]  # fmt: skip
MARKS = {
    "N": dict(strips=[(3.95, 4.64, 0.16)], lamps=[(47.0, -1)]),
    "S": dict(strips=[(3.95, 4.64, 0.16)], lamps=[(44.7, -1)]),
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
