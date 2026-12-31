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
from walled_bank import bank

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
        app=(40.0, 90.0),  # the bank below carries the road from there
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
# The bank between retaining walls south of 23 Avenue: the southbound road back down to Calgary Trail (WEST) and the road up to the flyover (EAST),
# side by side until they part.  The bare-earth LiDAR and the sim's ground lack it.  From the 2018 first returns and the 2019 aerial, in metres from
# Q101's centre (north, west edge, east edge, level over 678 m), see walled_bank.py.
WEST = [
    (-472, -80.0, -68.0, 4.4),
    (-460, -81.5, -69.0, 6.25),
    (-448, -83.0, -70.0, 6.8),
    (-435, -85.0, -72.0, 7.25),
    (-420, -86.5, -74.5, 7.65),
    (-400, -88.0, -76.0, 7.95),
    (-380, -88.2, -75.6, 7.95),
    (-355, -88.0, -74.5, 7.6),
    (-340, -87.6, -73.2, 7.2),
    (-320, -87.5, -71.8, 6.7),
    (-300, -87.3, -70.5, 6.1),
    (-280, -87.0, -69.5, 5.6),
    (-260, -86.8, -68.6, 5.1),
    (-240, -86.6, -68.0, 4.9),
    (-225, -86.6, -68.0, 3.4),
]
EAST = [
    (-418, -71.5, -57.2, 9.8),
    (-400, -74.5, -59.3, 9.25),
    (-380, -75.2, -60.4, 8.4),
    (-355, -74.5, -62.0, 7.6),
    (-340, -73.2, -62.2, 7.2),
    (-320, -71.8, -62.2, 6.7),
    (-300, -70.5, -62.0, 6.1),
    (-280, -69.5, -61.4, 5.6),
    (-260, -68.6, -61.0, 5.1),
    (-240, -68.0, -61.2, 4.9),
    (-225, -68.0, -61.2, 3.4),
]

THIS = sys.modules[__name__]


def sample():
    interchange.sample(THIS)


def build():
    out = interchange.build(THIS)
    m = out["parts"][0][1]
    deck_marks.add(THIS, m)
    e, n = out["frame"].en(53.4539, -113.4921)  # Q101's centre
    at = (e, n, 678.0 - DATUM)
    foot = lambda n: 0.5
    bank(m, WEST, foot, [(1, -448, -240), (2, -448, -380)], left=2, shift=at)
    bank(m, EAST, foot, [(2, -418, -240), (1, -418, -380)], left=2, shift=at)
    return out


if __name__ == "__main__":
    if "--sample" in sys.argv:
        sample()
