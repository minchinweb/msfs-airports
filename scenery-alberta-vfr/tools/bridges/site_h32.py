"""H32 Henday / 184 Street (Cameron Heights Drive): 184 Street (Cameron Heights Drive) over Henday Drive, one skewed structure for both directions

Sourced (docs/edmonton-bridges/reference/H32-henday-184-street NOTES.md, HANDOFF-T2.md, geometry.json):
  * plan: OSM; deck levels, deck edges, openings (abutment stations) and skew: 2018 LiDAR (interchange.py);
  * Alberta Structure-Export.csv (85013-1): spans, girder type, published widths and skew;
  * 2019 aerial: checked against the deck outline, footways and lanes.
Assumed (flagged): girder count and depth, columns, 5.0 m clearance limit (none published), 4:1 slopes, lane lines at 3.6 m, lamps on the outer barriers (places read from the 2019 aerial, height not measured).
"""

import sys

from bridgelib import *
import deck_marks
import interchange

CODE, TITLE = "H32", "Henday / 184 Street (Cameron Heights Drive)"
DATUM = 681.00
F = "H32-henday-184-street"
LAT0, LON0 = 53.4666, -113.6315
SAMPLES = ROOT / "docs/edmonton-bridges/reference" / F / "elevation/h32-samples.json"
STEP = 6.0
LAST = None
MODEL = "br_h32_henday_184_street"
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
    "E": dict(
        ways=[
            136537517,
            471374490,
            763517715,
            91972084,
            91972082,
            1293344244,
            91972077,
        ],
        far=12.0,
        app=(90.0, 90.0),
    ),
    "W": dict(
        ways=[
            1279311412,
            471374486,
            91972065,
            1293344245,
            91972086,
            763517714,
            471374493,
            471374492,
        ],
        far=8.4,
        app=(90.0, 90.0),
    ),
}
YH = {"under": [25394487, 40710270, 91972077]}
RAIL = []
DECKS = [
    dict(name='E', ab='85013-1', chain='E', way=763517715, ways=[763517715, 91972084], a0=12.2, skew=-0.6, spans=(49.025, 66.037), wd=10.95, t=(-4.01, 6.94), n=4, cols=[-2.2, 5.1], cap_mid=True, r=0.5, gsw='RUST', dmax=1.8, clr=5.0, lamps=0.0, bare=(1,), inner=0, lanes=3, carriage=10.8, t_c=1.2),
    dict(name='W', ab='85013-1', chain='W', way=91972086, ways=[91972086, 763517714], twin='E', skew=-0.6, spans=(66.037, 49.025), wd=18.73, t=(-11.65, 7.08), n=7, cols=[-9.9, -4.8, 0.2, 5.3], cap_mid=True, r=0.5, gsw='RUST', dmax=1.8, clr=5.0, lamps=0.0, bare=(1,), inner=0, lanes=2, carriage=7.2, t_c=0.0),
]  # fmt: skip
MARKS = {
    "E": dict(strips=[(5.75, 6.94, 0.16)], lamps=[(49.0, -1)]),
    "W": dict(strips=[(3.95, 7.08, 0.16), (-11.15, -3.9, 0.18)], lamps=[(66.0, -1)]),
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
