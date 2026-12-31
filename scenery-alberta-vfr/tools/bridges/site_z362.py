"""Z362 Boudreau Road / Sturgeon River: Boudreau Road over the Sturgeon River, twin three-span bridges

Sourced (docs/edmonton-bridges/reference/Z362-boudreau-road-sturgeon-river NOTES.md, HANDOFF-T2.md, geometry.json):
  * plan: OSM; deck levels, deck edges, openings (abutment stations) and skew: 2018 LiDAR (interchange.py);
  * Alberta Structure-Export.csv (79201-2, 79201-1): spans, girder type, published widths and skew;
Assumed (flagged): girder count and depth, columns, 5.0 m clearance limit (none published), 4:1 slopes, lane lines at 3.6 m, no lamps.
"""

import sys

from bridgelib import *
import deck_marks
import interchange

CODE, TITLE = "Z362", "Boudreau Road / Sturgeon River"
DATUM = 651.00
F = "Z362-boudreau-road-sturgeon-river"
LAT0, LON0 = 53.6475, -113.6138
SAMPLES = ROOT / "docs/edmonton-bridges/reference" / F / "elevation/z362-samples.json"
STEP = 6.0
LAST = None
MODEL = "br_z362_boudreau_road_sturgeon_river"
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
    "S": dict(ways=[31674083, 31677631, 31677016], far=8.4, app=(90.0, 90.0)),
    "N": dict(ways=[159258798, 31688773, 31678748], far=8.4, app=(90.0, 90.0)),
}
YH = {"under": [27145270]}
RAIL = []
DECKS = [
    dict(name='S', ab='79201-2', chain='S', way=31677631, a0=10.9, skew=0.0, spans=(14.7, 25, 14.7), wd=11.1, t=(-7.5, 3.6), n=4, cols=[-5.7, 1.8], cap_mid=True, r=0.5, gsw='CONCD', dmax=1.2, clr=5.0, lamps=0.0, lanes=2, carriage=7.2, t_c=-0.4),
    dict(name='N', ab='79201-1', chain='N', way=31688773, a0=11.6, skew=0.0, spans=(14.7, 25, 14.7), wd=9.2, t=(-2.4, 6.8), n=3, cols=[-0.6, 5.0], cap_mid=True, r=0.5, gsw='CONCD', dmax=1.2, clr=5.0, lamps=0.0, lanes=2, carriage=7.2, t_c=2.3),
]  # fmt: skip
MARKS = {
    "S": dict(strips=[(-7.0, -4.6, 0.15)]),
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
