"""W385 Whitemud / Terwillegar Drive: Terwillegar Drive over Whitemud Drive, one bridge each way

Sourced (docs/edmonton-bridges/reference/W385-whitemud-terwillegar-drive NOTES.md, HANDOFF-T2.md, geometry.json):
  * plan: OSM; deck levels, deck edges, openings (abutment stations) and skew: 2018 LiDAR (interchange.py);
  * Alberta Structure-Export.csv (79646-2, 79646-1): spans, girder type, published widths and skew;
  * 2019 aerial: checked against the deck outline, footways and lanes.
Assumed (flagged): girder count and depth, columns, 5.0 m clearance limit (none published), 4:1 slopes, lane lines at 3.6 m, no lamps.
"""

import sys

from bridgelib import *
import deck_marks
import interchange

CODE, TITLE = "W385", "Whitemud / Terwillegar Drive"
DATUM = 664.00
F = "W385-whitemud-terwillegar-drive"
LAT0, LON0 = 53.4825, -113.5703
SAMPLES = ROOT / "docs/edmonton-bridges/reference" / F / "elevation/w385-samples.json"
STEP = 6.0
LAST = None
MODEL = "br_w385_whitemud_terwillegar_drive"
VIEWS = [("a", 205.0, 35.0), ("b", 120.0, 30.0), ("c", 20.0, 60.0)]
PREVIEW_SPAN = 420.0
APP_LIFT = 0.3  # a patch of ground showed (2026-12-29)
MAXAPP = 300.0
RAMP_W = 8.6
RAIL_SW = RAILSTEEL  # galvanized
MAIN_W = 8.4
APPROACH_T = True  # the approaches meet the decks, off-centre on their OSM lines
KEEP_CLEAR = True  # no slope over the roads below
NEAR_FIT = 27.0  # no first returns (vehicles, gantries) in the approach levels

CHAINS = {
    "S": dict(
        ways=[22892634, 22904249, 22916333, 1583058760, 37691630],
        far=8.4,
        app=(90.0, 90.0),
    ),
    "N": dict(ways=[22904250, 22916335, 22916336], far=4.8, app=(90.0, 90.0)),
}
YH = {"under": [21127962, 246568259]}
RAIL = []
DECKS = [
    dict(name='S', ab='79646-2', chain='S', way=22916333, a0=-0.1, skew=0.125, spans=(26.4, 26.3), wd=15.6, t=(-5.8, 9.8), n=6, cols=[2.0], cap_mid=True, r=1.2, gsw='CONCD', dmax=1.8, clr=5.0, lamps=0.0, lanes=2, carriage=7.2, t_c=0.0),
    dict(name='N', ab='79646-1', chain='N', way=22916335, a0=1.7, skew=0.115, spans=(24.4, 25.9), wd=11.9, t=(-6.6, 5.3), n=4, cols=[-0.6], cap_mid=True, r=1.2, gsw='CONCD', dmax=1.8, clr=5.0, lamps=0.0, lanes=1, carriage=3.6, t_c=0.0),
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
