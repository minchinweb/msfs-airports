"""H283 Henday / 34 Street: 34 Street over Henday Drive, one two-way bridge

Sourced (docs/edmonton-bridges/reference/H283-henday-34-street NOTES.md, HANDOFF-T2.md, geometry.json):
  * plan: OSM; deck levels, deck edges, openings (abutment stations) and skew: 2018 LiDAR (interchange.py);
  * Alberta Structure-Export.csv (85069-1): spans, girder type, published widths and skew;
  * 2019 aerial: checked against the deck outline, footways and lanes.
Assumed (flagged): girder count and depth, columns, 5.0 m clearance limit (none published), 4:1 slopes, lane lines at 3.6 m, lamps on the outer barriers (places read from the 2019 aerial, height not measured).
"""

import sys

from bridgelib import *
import deck_marks
import interchange

CODE, TITLE = "H283", "Henday / 34 Street"
DATUM = 719.00
F = "H283-henday-34-street"
LAT0, LON0 = 53.4355, -113.3943
SAMPLES = ROOT / "docs/edmonton-bridges/reference" / F / "elevation/h283-samples.json"
STEP = 6.0
LAST = None
MODEL = "br_h283_henday_34_street"
VIEWS = [("a", 205.0, 35.0), ("b", 120.0, 30.0), ("c", 20.0, 60.0)]
PREVIEW_SPAN = 420.0
MAXAPP = 300.0
RAMP_W = 8.6
RAIL_SW = RAILSTEEL  # galvanized
MAIN_W = 8.4
APPROACH_T = True  # the approaches meet the decks, off-centre on their OSM lines
KEEP_CLEAR = True  # no slope over the roads below
NEAR_FIT = 27.0  # no first returns (vehicles, gantries) in the approach levels

CHAINS = {
    "R": dict(ways=[687848974, 25457132, 25457140], far=8.4, app=(90.0, 90.0)),
}
YH = {"under": [23405742, 1289615969]}
RAIL = []
DECKS = [
    dict(name='R', ab='85069-1', chain='R', way=25457132, a0=6.1, skew=0.0, spans=(36.907, 36.907), wd=14.38, t=(-9.45, 4.49), t1=(-9.51, 4.87), n=5, cols=[-7.9, -2.5, 2.9], cap_mid=True, r=0.5, gsw='CONCD', dmax=1.8, clr=5.0, lamps=0.0, lanes=1, carriage=13.78),
]  # fmt: skip
MARKS = {
    "R": dict(
        yellow=[-0.12, 0.12],
        solid=[3.6, -3.6],
        strips=[(-8.98, -5.06, 0.18)],
        lamps=[(15.0, -1), (62.0, -1)],
    ),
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
