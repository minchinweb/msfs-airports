"""R297 Devon Bridge: the Devon Bridge, Highway 60 over the North Saskatchewan River, twin steel girder bridges

Sourced (docs/edmonton-bridges/reference/R297-devon NOTES.md, HANDOFF-T2.md, geometry.json):
  * plan: OSM; deck levels, deck edges, openings (abutment stations) and skew: 2018 LiDAR (interchange.py);
  * Alberta Structure-Export.csv (73694-1, 73694-2): spans, girder type, published widths and skew;
Assumed (flagged): girder count and depth, columns, 5.0 m clearance limit (none published), 4:1 slopes, lane lines at 3.6 m, no lamps, girder colour (weathering steel).
"""

import sys

from bridgelib import *
import deck_marks
import interchange

CODE, TITLE = "R297", "Devon Bridge"
DATUM = 632.60
F = "R297-devon"
LAT0, LON0 = 53.3702, -113.7522
SAMPLES = ROOT / "docs/edmonton-bridges/reference" / F / "elevation/r297-samples.json"
STEP = 6.0
LAST = None
MODEL = "br_r297_devon"
VIEWS = [("a", 205.0, 35.0), ("b", 120.0, 30.0), ("c", 20.0, 60.0)]
PREVIEW_SPAN = 520.0
MAXAPP = 300.0
RAMP_W = 8.6
RAIL_SW = RAILSTEEL  # galvanized
MAIN_W = 8.4
APPROACH_T = True  # the approaches meet the decks, off-centre on their OSM lines
KEEP_CLEAR = True  # no slope over the roads below
NEAR_FIT = 27.0  # no first returns (vehicles, gantries) in the approach levels

CHAINS = {
    "S": dict(
        ways=[31707221, 42527512, 42527514], far=8.4, inner=True, app=(160.0, 160.0)
    ),
    "N": dict(
        ways=[278419612, 42527510, 42844847], far=8.4, inner=True, app=(160.0, 160.0)
    ),
}
YH = {"under": [103596635, 324170019, 444079794]}
RAIL = []
DECKS = [
    dict(name='S', ab='73694-1', chain='S', way=42527512, a0=-2.8, skew=0.0, spans=(70, 90, 90, 70), wd=13.7, t=(-5.74, 7.96), n=5, cols=[-3.9, 1.1, 6.2], cap_mid=True, r=1.1, gsw='RUST', dmax=3.4, clr=5.0, lamps=0.0, inner=1, lanes=2, carriage=7.2, t_c=0.0),
    dict(name='N', ab='73694-2', chain='N', way=42527510, a0=3.6, skew=0.0, spans=(70, 90, 90, 70), wd=13.2, t=(-8.91, 4.29), n=5, cols=[-7.1, -2.3, 2.5], cap_mid=True, r=1.1, gsw='RUST', dmax=3.4, clr=5.0, lamps=0.0, inner=1, lanes=2, carriage=7.2, t_c=0.0),
]  # fmt: skip
MARKS = {
    "N": dict(strips=[(-8.41, -7.48, 0.18)]),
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
