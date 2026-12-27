"""H57 Henday / 91 Street: 91 Street over Henday Drive, one structure for both directions

Sourced (docs/edmonton-bridges/reference/H57-henday-91-street NOTES.md, HANDOFF-T2.md, geometry.json):
  * plan: OSM; deck levels, deck edges, openings (abutment stations) and skew: 2018 LiDAR (interchange.py);
  * Alberta Structure-Export.csv (85023-1): spans, girder type, published widths and skew;
  * 2019 aerial: checked against the deck outline, footways and lanes.
Assumed (flagged): girder count and depth, columns, 5.0 m clearance limit (none published), 4:1 slopes, lane lines at 3.6 m, lamps on the outer barriers (places read from the 2019 aerial, height not measured).
"""

import sys

from bridgelib import *
import deck_marks
import interchange

CODE, TITLE = "H57", "Henday / 91 Street"
DATUM = 681.00
F = "H57-henday-91-street"
LAT0, LON0 = 53.4375, -113.4668
SAMPLES = ROOT / "docs/edmonton-bridges/reference" / F / "elevation/h57-samples.json"
STEP = 6.0
LAST = None
MODEL = "br_h57_henday_91_street"
VIEWS = [("a", 205.0, 35.0), ("b", 120.0, 30.0), ("c", 20.0, 60.0)]
PREVIEW_SPAN = 420.0
MAXAPP = 300.0
RAMP_W = 8.6
RAIL_SW = RAILSTEEL  # galvanized
MAIN_W = 12.0
APPROACH_T = True  # the approaches meet the decks, off-centre on their OSM lines
KEEP_CLEAR = True  # no slope over the roads below
NEAR_FIT = 27.0  # no first returns (vehicles, gantries) in the approach levels

CHAINS = {
    "S": dict(ways=[1290327552, 22916411, 22916070], far=8.4, app=(90.0, 90.0)),
    "N": dict(ways=[470242984, 22916413, 470242979], far=12.0, app=(90.0, 90.0)),
}
YH = {"under": [22903730, 22927748, 22927753, 1287607127, 1289626987]}
RAIL = []
DECKS = [
    dict(name='S', ab='85023-1', chain='S', way=22916411, a0=2.1, skew=-0.082, spans=(55.61, 59.411), wd=16.06, t=(-10.01, 6.05), n=6, cols=[-8.2, -2.0, 4.2], cap_mid=True, r=0.5, gsw='RUST', dmax=1.8, clr=5.0, lamps=0.0, bare=(1,), inner=0, lanes=2, carriage=7.2, t_c=0.0),
    dict(name='N', ab='85023-1', chain='N', way=22916413, twin='S', skew=-0.082, spans=(59.411, 55.61), wd=14.85, t=(-8.8, 6.05), n=5, cols=[-7.0, -1.4, 4.2], cap_mid=True, r=0.5, gsw='RUST', dmax=1.8, clr=5.0, lamps=0.0, bare=(1,), inner=0, lanes=3, carriage=10.8, t_c=-1.4),
]  # fmt: skip
MARKS = {
    "S": dict(
        strips=[(3.95, 6.05, 0.16), (-9.51, -5.53, 0.18)],
        lamps=[(31.0, -1), (82.0, -1)],
    ),
    "N": dict(strips=[(4.1, 6.05, 0.16)], lamps=[(33.0, -1), (82.0, -1)]),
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
