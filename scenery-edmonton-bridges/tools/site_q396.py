"""Q396 Calgary Trail / 19 Avenue flyover: the 19 Avenue flyover, a ramp over Calgary Trail and Gateway Boulevard

Sourced (docs/edmonton-bridges/reference/Q396-19-avenue-flyover NOTES.md, HANDOFF-T2.md, geometry.json):
  * plan: OSM; deck levels, deck edges, openings (abutment stations) and skew: 2018 LiDAR (interchange.py);
  * Alberta Structure-Export.csv (85250-1): spans, girder type, published widths and skew;
  * 2019 aerial: checked against the deck outline, footways and lanes.
Assumed (flagged): girder count and depth, columns, 5.0 m clearance limit (none published), 4:1 slopes, lane lines at 3.6 m, no lamps.
"""

import sys

from bridgelib import *
import deck_marks
import interchange

CODE, TITLE = "Q396", "Calgary Trail / 19 Avenue flyover"
DATUM = 680.00
F = "Q396-19-avenue-flyover"
LAT0, LON0 = 53.4497, -113.4927
SAMPLES = ROOT / "docs/edmonton-bridges/reference" / F / "elevation/q396-samples.json"
STEP = 6.0
LAST = None
MODEL = "br_q396_19_avenue_flyover"
VIEWS = [("a", 205.0, 35.0), ("b", 120.0, 30.0), ("c", 20.0, 60.0)]
PREVIEW_SPAN = 420.0
MAXAPP = 300.0
RAMP_W = 8.6
RAIL_SW = RAILSTEEL  # galvanized
MAIN_W = 8.4
APPROACH_T = True  # the approaches meet the decks, off-centre on their OSM lines
KEEP_CLEAR = True  # no slope over the roads below

CHAINS = {
    "R": dict(
        ways=[537266143, 40711526, 734604262, 734604261],
        far=8.4,
        app=(90.0, 90.0),
        near=200.0,
        slope=0.12,
        side_sw=CONC,
    ),
}
YH = {"under": [513666085, 654078945, 938246730]}
RAIL = []
DECKS = [
    dict(name='R', ab='85250-1', chain='R', way=40711526, a0=6.9, skew=-1.643, spans=(55, 53.3), wd=14.09, t=(-8.1, 5.99), t1=(-8.1, 1.0), n=5, cols=[-6.3, -1.1, 4.2], cap_mid=True, r=0.5, gsw='RUST', dmax=1.8, clr=5.0, lamps=0.0, lanes=2, carriage=7.2, t_c=-2.6),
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
