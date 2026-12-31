"""Y66 184 Street over CN at 118 Avenue: Alberta 85131-1 (B294), 184 Street over the two CN main tracks (2004).

Sourced (docs/edmonton-bridges/reference/Y66-184-street-cn, HANDOFF-T2.md):
  * plan: OSM ways in geometry.json;
  * heights and deck edges: 2018 LiDAR (interchange.py); abutment lines: 2019 aerial, parallel to the tracks;
  * Alberta Structure-Export.csv: one span of 18 m, 26 deg skew, SCM (precast concrete deck), 32 m gross width, 28.975 m clear
    roadway, 2.5 m left sidewalk.  18 m square to the tracks is 20 m along the road, which fits the abutment lines on the aerial.
Assumed (flagged): one structure drawn as two road decks and a path deck side by side, girder count and depth; no published
clearance (7.0 m assumed).  The wing walls at the four corners are left out.
"""

import sys

from bridgelib import ROOT
import interchange

CODE, TITLE = "Y66", "184 Street over CN at 118 Avenue"
DATUM = 682.0
F = "Y66-184-street-cn"
LAT0, LON0 = 53.5699, -113.6401
SAMPLES = ROOT / "docs/edmonton-bridges/reference" / F / "elevation/y66-samples.json"
STEP = 2.0  # a short deck
LAST = None
MODEL = "br_y66_184_street_cn"
VIEWS = [("a", 205.0, 35.0), ("b", 120.0, 30.0), ("c", 285.0, 15.0)]
PREVIEW_SPAN = 260.0
MAXAPP = 150.0
RAMP_W = 8.6
MAIN_W = 11.0
DECK_REF_PCT = 30  # vehicles on the deck always read high
DSM_NEAR = 10.0  # a signal mast stands about 20 m north of the deck

DECK_LIFT = 0.4  # a patch of ground showed through the decks (2026-12-29)
APPROACH_T = True  # the approaches meet the decks, off-centre on their OSM lines

# north of the bridge 184 Street meets 118 Avenue at 50 m, then Y65's south approach begins at 110 m: a short approach there
CHAINS = dict(
    nb=dict(
        ways=[25531791, 1279226741, 1279226742, 25531602, 472626987, 1265078583, 25531566],
        far=MAIN_W,
        inner=True,
        app=(150.0, 60.0),
        slope=3.0,
    ),
    sb=dict(
        ways=[31686096, 44669946, 174189195, 174189194],
        far=MAIN_W,
        inner=True,
        app=(60.0, 150.0),
        slope=3.0,
    ),
    path=dict(
        ways=[234183150, 234183144, 1540925553, 1540925554, 234183149],
        far=2.5,
        app=(150.0, 30.0),
        slope=3.0,
    ),
)  # fmt: skip
YH = {}
RAIL = [1308985561, 1101741971]
BASE = dict(
    ab="85131-1",
    gsw="CONCD",
    spans=(20.0,),
    r=0.5,
    clr=7.0,
    dmax=1.0,
    lamps=0.0,
    cols=[],
)
DECKS = [
    dict(BASE, name="NB", skew="road", a0=0.6, chain="nb", way=25531602, wd=17.0, t=(-10.7, 6.3), carriage=15.6, lanes=4, n=9),
    dict(BASE, name="SB", twin="NB", chain="sb", way=174189195, wd=11.5, t=(-5.1, 6.4), carriage=10.3, lanes=3, n=6),
    dict(BASE, name="PATH", twin="NB", chain="path", way=234183144, wd=3.1, level_of="SB", t=(-2.7, 0.4), carriage=2.5, lanes=1, n=2, inner=0),
]  # fmt: skip


THIS = sys.modules[__name__]


def sample():
    interchange.sample(THIS)


def build():
    return interchange.build(THIS)


if __name__ == "__main__":
    if "--sample" in sys.argv:
        sample()
