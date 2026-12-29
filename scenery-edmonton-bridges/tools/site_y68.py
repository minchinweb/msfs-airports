"""Y68 Yellowhead / 170 Street: Alberta 79483-1, 170 Street over Yellowhead Trail (1983), and 78239-1 and -2, 170 Street over the CN
tracks just north (1983).

Sourced (docs/edmonton-bridges/reference/Y68-yellowhead-170-street NOTES.md, HANDOFF-T2.md):
  * plan: OSM ways in geometry.json;
  * heights and deck edges: 2018 LiDAR (interchange.py);
  * Alberta Structure-Export.csv: 79483-1, two spans of 31 and 35.6 m (FM), gross width 37.8 m, 5.8 m clearance; 78239, two parallel
    bridges of five spans, 19.8, 37.3, 39.6, 36.8 and the balance of the 160.7 m length (27.2 m), DBT girders, gross 18.3 and 15.5 m,
    7.3 m clearance.
Skews measured on the 2019 aerial (Alberta lists none).
Assumed (flagged): the Yellowhead deck drawn as two road halves and a footway deck, girder count and depth, pier columns.
"""

import sys

from bridgelib import ROOT
import interchange

CODE, TITLE = "Y68", "Yellowhead / 170 Street"
DATUM = 675.00
F = "Y68-yellowhead-170-street"
LAT0, LON0 = 53.5742, -113.6153
SAMPLES = ROOT / "docs/edmonton-bridges/reference" / F / "elevation/y68-samples.json"
STEP = 6.0
LAST = None
MODEL = "br_y68_yellowhead_170_street"
VIEWS = [("a", 205.0, 35.0), ("b", 120.0, 30.0), ("c", 20.0, 60.0)]
PREVIEW_SPAN = 700.0
DECK_LIFT = APP_LIFT = 0.3  # small patches of ground showed (2026-12-29)
MAXAPP = 150.0
RAMP_W = 8.6
MAIN_W = 12.5
DECK_REF_PCT = 30  # vehicles on the deck always read high
DSM_NEAR = 11.0  # the open side slope runs 10 m past the north abutment; a sign gantry stands 11.4 m before the south one

APPROACH_T = (
    True  # the approaches meet the decks, which are off-centre on their OSM lines
)

CHAINS = {
    "nb": dict(
        ways=[472597646, 472597648, 153737331, 502009507, 127496993, 472597650, 31684375, 97935569],
        far=MAIN_W,
        inner=True,
    ),
    "sb": dict(
        ways=[838029572, 22939116, 241143868, 472597642, 127496991, 22916254, 472597643, 472597645],
        far=MAIN_W,
        inner=True,
    ),
    "path": dict(ways=[1543946733], far=4.0),
    "path_cn": dict(ways=[1543946731], far=4.0),
}  # fmt: skip
YH = {"yh_w": [61433293], "yh_e": [61599226]}
RAIL = [37684076, 37684078, 37684083]
ROAD = dict(
    ab="79483-1",
    gsw="CONCD",
    spans=(31.0, 35.6),
    r=0.5,
    clr=5.8,
    dmax=1.7,
    lamps=0.0,
    cap_mid=True,
)
# the joints on the 2019 aerial lie 0.32 m along per metre across (18 deg)
CN = dict(
    gsw="CONCD",
    spans=(19.8, 37.3, 39.6, 36.8, 27.2),
    r=0.6,
    clr=7.3,
    dmax=1.9,
    lamps=0.0,
    cap_mid=True,
)
DECKS = [
    dict(ROAD, name="NB", skew="road", chain="nb", way=153737331, wd=15.9, t=(-7.8, 8.1), carriage=14.4, lanes=4, n=8, cols=[-5.0, 0.15, 5.3]),
    dict(ROAD, name="SB", twin="NB", chain="sb", way=22916254, wd=17.1, t=(-8.6, 8.5), carriage=14.4, lanes=3, n=8, cols=[-5.4, 0.0, 5.4]),
    dict(ROAD, name="PATH", twin="NB", chain="path", way=1543946733, wd=4.0, lanes=1, n=3, cols=[0.0], inner=0),
    dict(CN, ab="78239-2", name="NB CN", skew=-0.32, chain="nb", way=31684375, wd=14.4, t=(-7.6, 6.8), carriage=13.4, lanes=3, n=6, cols=[-4.4, 3.6]),
    dict(CN, ab="78239-1", name="SB CN", twin="NB CN", chain="sb", way=22939116, wd=15.5, t=(-7.9, 7.6), carriage=13.3, lanes=3, n=6, cols=[-4.2, 3.9]),
    dict(CN, ab="78239-2", name="PATH CN", twin="NB CN", chain="path_cn", way=1543946731, wd=4.0, lanes=1, n=2, cols=[0.0], inner=0),
]  # fmt: skip

THIS = sys.modules[__name__]


def sample():
    interchange.sample(THIS)


def build():
    return interchange.build(THIS)


if __name__ == "__main__":
    if "--sample" in sys.argv:
        sample()
