"""H56 Henday / 50 Street: 50 Street over Henday Drive, one structure for both directions

Sourced (docs/edmonton-bridges/reference/H56-henday-50-street NOTES.md, HANDOFF-T2.md, geometry.json):
  * plan: OSM; deck levels, deck edges, openings (abutment stations) and skew: 2018 LiDAR (interchange.py);
  * Alberta Structure-Export.csv (85068-1): spans, girder type, published widths and skew;
  * 2019 aerial: checked against the deck outline, footways and lanes.
Assumed (flagged): girder count and depth, columns, 5.0 m clearance limit (none published), 4:1 slopes, lane lines at 3.6 m, lamps on the outer barriers (places read from the 2019 aerial, height not measured).
"""

import sys

from bridgelib import *
import deck_marks
import interchange

CODE, TITLE = "H56", "Henday / 50 Street"
DATUM = 711.00
F = "H56-henday-50-street"
LAT0, LON0 = 53.4356, -113.418
SAMPLES = ROOT / "docs/edmonton-bridges/reference" / F / "elevation/h56-samples.json"
STEP = 6.0
LAST = None
MODEL = "br_h56_henday_50_street"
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
    "S": dict(
        ways=[471123473, 1351748776, 25957005, 25957003], far=8.4, app=(90.0, 90.0)
    ),
    "N": dict(
        ways=[116721347, 25961243, 1275952449, 1275952450, 472513379, 471118819],
        far=8.4,
        app=(90.0, 90.0),
    ),
}
YH = {"under": [23405742, 22893194, 23426536, 116721338]}
RAIL = []
DECKS = [
    dict(name='S', ab='85068-1', chain='S', way=25957005, a0=7.7, skew=0.0, spans=(55.317, 55.317), wd=13.62, t=(-8.2, 5.42), n=5, cols=[-6.4, -1.4, 3.6], cap_mid=True, r=0.5, gsw='RUST', dmax=1.8, clr=5.0, lamps=0.0, bare=(1,), inner=0, lanes=2, carriage=7.2, t_c=0.0),
    dict(name='N', ab='85068-1', chain='N', way=25961243, twin='S', skew=0.0, spans=(55.317, 55.317), wd=13.02, t=(-7.6, 5.42), t1=(-5.7, 5.42), n=5, cols=[-5.8, -1.1, 3.6], cap_mid=True, r=0.5, gsw='RUST', dmax=1.8, clr=5.0, lamps=0.0, bare=(1,), inner=0, lanes=2, carriage=7.2, t_c=0.0),
]  # fmt: skip
MARKS = {
    "S": dict(
        strips=[(3.95, 5.42, 0.16), (-7.7, -4.96, 0.18)], lamps=[(22.0, -1), (77.0, -1)]
    ),
    "N": dict(strips=[(3.95, 5.42, 0.16)], lamps=[(28.0, -1), (81.0, -1)]),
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
