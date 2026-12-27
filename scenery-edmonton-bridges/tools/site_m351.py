"""M351 Highway 15 (Manning Drive) over CN: Highway 15 (Manning Drive) over the CN railway, twin skewed three-span bridges

Sourced (docs/edmonton-bridges/reference/M351-highway-15-railway NOTES.md, HANDOFF-T2.md, geometry.json):
  * plan: OSM; deck levels, deck edges, openings (abutment stations) and skew: 2018 LiDAR (interchange.py);
  * Alberta Structure-Export.csv (76805-1, 76805-2): spans, girder type, published widths and skew;
Assumed (flagged): girder count and depth, columns, 5.0 m clearance limit (none published), 4:1 slopes, lane lines at 3.6 m, no lamps.
"""

import sys

from bridgelib import *
import deck_marks
import interchange

CODE, TITLE = "M351", "Highway 15 (Manning Drive) over CN"
DATUM = 655.00
F = "M351-highway-15-railway"
LAT0, LON0 = 53.6529, -113.3809
SAMPLES = ROOT / "docs/edmonton-bridges/reference" / F / "elevation/m351-samples.json"
STEP = 6.0
LAST = None
MODEL = "br_m351_highway_15_railway"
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
    "E": dict(ways=[613371255, 27139679, 1028944070], far=8.4, app=(90.0, 90.0)),
    "W": dict(ways=[1028944068, 27139681, 27139674], far=8.4, app=(90.0, 90.0)),
}
YH = {"under": []}
RAIL = [518448948]
DECKS = [
    dict(name='E', ab='76805-1', chain='E', way=27139679, a0=0.8, skew=0.62, spans=(16.8, 16.8, 16.8), wd=14.42, t=(-7.49, 6.93), t1=(-7.31, 6.86), n=5, cols=[-5.7, -0.3, 5.1], cap_mid=True, r=0.5, gsw='CONCD', dmax=1.0, clr=5.0, lamps=0.0, lanes=2, carriage=7.2, t_c=0.0),
    dict(name='W', ab='76805-2', chain='W', way=27139681, a0=7.3, skew=0.62, spans=(16.8, 16.8, 16.8), wd=14.68, t=(-7.77, 6.91), t1=(-7.83, 6.1), n=5, cols=[-6.0, -0.4, 5.1], cap_mid=True, r=0.5, gsw='CONCD', dmax=1.0, clr=5.0, lamps=0.0, lanes=2, carriage=7.2, t_c=0.0),
]  # fmt: skip
MARKS = {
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
