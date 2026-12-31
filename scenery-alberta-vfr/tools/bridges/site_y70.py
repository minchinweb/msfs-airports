"""Y70 Yellowhead / 156 Street: Alberta 85162-1, 156 Street over Yellowhead Trail (2007), and 85163-1, 156 Street over the CN tracks
170 m further north (2006).

Sourced (docs/edmonton-bridges/reference/Y70-yellowhead-156-street NOTES.md, HANDOFF-T2.md):
  * plan: OSM ways in geometry.json;
  * heights and deck edges: 2018 LiDAR (interchange.py);
  * Alberta Structure-Export.csv: 85162-1, two spans of 33.5 and 30 m, gross width 30.8 m; 85163-1, one span of 39.24 m, gross width
    32.5 m; both WG (welded steel girders).
Joints and pier parallel to the road or tracks below (2019 aerial; Alberta lists no skew).
Assumed (flagged): each structure drawn as two road decks and a footway deck side by side on the OSM lines, girder count
and depth, weathering steel, pier columns; no published clearance (5.4 m assumed over the road, 7.0 m over the tracks).
"""

import sys

from bridgelib import ROOT
import interchange

CODE, TITLE = "Y70", "Yellowhead / 156 Street"
DATUM = 674.00
F = "Y70-yellowhead-156-street"
LAT0, LON0 = 53.5798, -113.591
SAMPLES = ROOT / "docs/edmonton-bridges/reference" / F / "elevation/y70-samples.json"
STEP = 6.0
LAST = None
MODEL = "br_y70_yellowhead_156_street"
VIEWS = [("a", 205.0, 35.0), ("b", 120.0, 30.0), ("c", 20.0, 60.0)]
PREVIEW_SPAN = 700.0
MAXAPP = 150.0
RAMP_W = 8.6
MAIN_W = 11.0
DECK_REF_PCT = 30  # vehicles on the deck always read high
DSM_NEAR = 6.0  # a sign gantry over the south approach reads as road further out

APPROACH_T = (
    True  # the approaches meet the decks, which are off-centre on their OSM lines
)

APP_LIFT = 0.3  # patches of ground showed (2026-12-29)

CHAINS = {
    "nb": dict(
        ways=[1282837625, 38110082, 25532547, 25532551, 61333603, 38071215, 25532561, 25532567],
        far=MAIN_W,
        inner=True,
    ),
    "sb": dict(
        ways=[31677500, 31686844, 31676668, 31673964, 61333604, 38071214, 472627675, 472627674, 1339751354],
        far=MAIN_W,
        inner=True,
    ),
    "path": dict(ways=[1529521611], far=3.6),
    "path_cn": dict(ways=[1543142509], far=3.2, near=12.0),
}  # fmt: skip
YH = {"yh_e": [937503510], "yh_w": [937503512, 1379042187]}
RAIL = [37681999, 37684079, 37684085, 37805639, 686493850, 1337644647, 1337644648]
ROAD = dict(
    ab="85162-1",
    gsw="RUST",
    spans=(33.5, 30.0),
    r=0.5,
    clr=5.4,
    dmax=1.5,
    lamps=0.0,
    cap_mid=True,
)
CN = dict(
    ab="85163-1",
    gsw="RUST",
    spans=(39.24,),
    r=0.5,
    clr=7.0,
    dmax=1.8,
    lamps=0.0,
    cols=[],
)
DECKS = [
    dict(ROAD, name="NB", skew="road", chain="nb", way=25532547, wd=16.0, t=(-7.0, 9.0), carriage=13.0, lanes=3, n=6, cols=[-4.5, 1.0, 6.5]),
    dict(ROAD, name="SB", twin="NB", chain="sb", way=38071214, wd=12.8, t=(-6.0, 6.8), carriage=9.5, lanes=2, n=5, cols=[-3.5, 0.4, 4.3]),
    dict(ROAD, name="PATH", twin="NB", chain="path", way=1529521611, wd=3.6, lanes=1, n=2, cols=[0.0], inner=0),
    dict(CN, name="NB CN", skew="road", chain="nb", way=25532561, wd=15.4, t=(-8.4, 7.0), carriage=12.5, lanes=3, n=6),
    dict(CN, name="SB CN", twin="NB CN", chain="sb", way=31686844, wd=14.4, t=(-7.4, 7.0), carriage=11.5, lanes=3, n=6),
    dict(CN, name="PATH CN", twin="NB CN", chain="path_cn", way=1543142509, wd=3.2, lanes=1, n=2, inner=0),
]  # fmt: skip

THIS = sys.modules[__name__]


def sample():
    interchange.sample(THIS)


def build():
    return interchange.build(THIS)


if __name__ == "__main__":
    if "--sample" in sys.argv:
        sample()
