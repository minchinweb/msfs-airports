"""Z361 Ray Gibbon Drive / Sturgeon River: Ray Gibbon Drive over the Sturgeon River, twin three-span bridges

Sourced (docs/edmonton-bridges/reference/Z361-ray-gibbon-drive-sturgeon-river NOTES.md, HANDOFF-T2.md, geometry.json):
  * plan: OSM; deck levels, deck edges, openings (abutment stations) and skew: 2018 LiDAR (interchange.py);
  * Alberta Structure-Export.csv (79146-1, 79146-2): spans, girder type, published widths and skew;
Assumed (flagged): girder count and depth, columns, 5.0 m clearance limit (none published), 4:1 slopes, lane lines at 3.6 m, no lamps; the southbound bridge (2022, newer than the LiDAR): its width, and its level, taken from the northbound one.
"""

import sys

from bridgelib import *
import deck_marks
import interchange

CODE, TITLE = "Z361", "Ray Gibbon Drive / Sturgeon River"
DATUM = 651.00
F = "Z361-ray-gibbon-drive-sturgeon-river"
LAT0, LON0 = 53.6196, -113.657
SAMPLES = ROOT / "docs/edmonton-bridges/reference" / F / "elevation/z361-samples.json"
STEP = 6.0
LAST = None
MODEL = "br_z361_ray_gibbon_drive_sturgeon_river"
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
    "W": dict(ways=[245389529, 168103469, 168103470], far=8.4, app=(90.0, 90.0)),
    "E": dict(ways=[1552207375, 1018161748, 1018161747], far=8.4, app=(90.0, 90.0)),
}
YH = {"under": [27145270]}
RAIL = []
DECKS = [
    dict(name='W', ab='79146-1', chain='W', way=168103469, a0=10.8, skew=-0.1, spans=(16.4, 20, 16.4), wd=16.1, t=(-10.5, 5.6), n=6, cols=[-8.7, -2.5, 3.8], cap_mid=True, r=0.5, gsw='CONCD', dmax=1.1, clr=5.0, lamps=0.0, lanes=2, carriage=7.2, t_c=0.0),
    dict(name='E', ab='79146-2', chain='E', way=1018161748, a0=10.1, skew=-0.1, spans=(16, 20, 16), wd=12.4, t=(-6.2, 6.2), n=4, cols=[-4.4, 0.0, 4.4], cap_mid=True, r=0.5, gsw='CONCD', dmax=1.1, clr=5.0, lamps=0.0, level_of='W', lanes=2, carriage=7.2, t_c=0.0),
]  # fmt: skip
MARKS = {
    "W": dict(strips=[(-10.0, -7.0, 0.1)]),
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
