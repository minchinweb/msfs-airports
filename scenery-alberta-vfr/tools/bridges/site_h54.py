"""H54 Highway 14 / Henday (2007): Alberta 85071-1 to -5, the Southeast Anthony Henday system interchange with Highway 14.

Sourced (docs/edmonton-bridges/reference/H54-henday-highway-14 NOTES.md, geometry.json "alberta_structures"):
  * plan: OSM ways (Henday northbound 23426533 and southbound 23426537 over the Highway 14 S-E ramp and the CN Camrose
    Subdivision; the layer-2 connectors 23426711 to 14 East and 23426717 to 216 West over the same ramp and railway; 23426756, the
    216 West connector over both Henday carriageways);
  * heights: 2018 LiDAR (interchange.py);
  * Alberta Structure-Export.csv: spans 35.76 + 66.554 (85071-1), 37.008 + 67.644 (-2), 30.4 + 40.6 + 50.484 (-3 and -4),
    62.812 + 52.61 (-5); 12.9 m clear roadway (13.9 m on -5), gross deck 13.9 m (14.9 m on -5); weathering steel girders (span
    type WG); posted clearances 5.9 m under -3 and 5.8 m under -5 (2013 inspection forms); a single round column in the Henday
    median under -5 (Mapillary).
Assumed (flagged): girder depth (span/22, capped at 2.6 m; the 2008 TAC paper says the 1/-2 girders are haunched, not drawn),
girder counts, column counts and sizes on -1 to -4, 5.5 m clearance on -1/-2 and 5.9 m on -4 (none published), span order and
abutment stations from the mapped crossings, except -2 (S1): its pier is put 23.6 m from the railway towards the ramp, as the
solver put -1's, so the twin decks share a pier line between the railway and the ramp (a0 7.9 m; open deck over bare earth runs
about 2 to 120 m along its OSM line).
"""

import sys

from bridgelib import ROOT
import interchange

CODE, TITLE = "H54", "Highway 14 / Henday"
DATUM = 720.00
F = "H54-henday-highway-14"
LAT0, LON0 = 53.452, -113.341
SAMPLES = ROOT / "docs/edmonton-bridges/reference" / F / "elevation/h54-samples.json"
STEP = 6.0
LAST = None
MODEL = "br_h54_henday_highway_14"
VIEWS = [("a", 210.0, 35.0), ("b", 120.0, 30.0), ("c", 20.0, 60.0)]
PREVIEW_SPAN = 1300.0
MAXAPP = 400.0
RAMP_W = 11.0
MAIN_W = 13.0
APPROACH_T = True  # the approaches meet the decks, off-centre on their OSM lines

CHAINS = {
    "hnb": dict(ways=[611335407, 23426533, 251254660], far=MAIN_W, inner=True),
    "hsb": dict(ways=[251254663, 23426537, 984139012], far=MAIN_W, inner=True),
    "c14e": dict(ways=[23224986, 23426711, 23426712], far=RAMP_W),
    "c216w": dict(ways=[23224984, 23426717, 23426716, 23426756, 23426749], far=RAMP_W),
}
YH = {"se_ramp": [37662474]}
RAIL = [23426775, 1537626191, 1537626189, 1537626188, 929522007, 618114721]
HCOLS = [-4.0, 0.0, 4.0]
# `t`: deck edges off the OSM line, barriers included, from the 2018 first returns (measured 2026-12-27)
DECKS = [
    dict(
        name="N1",
        skew="road",
        chain="hnb",
        way=23426533,
        ab="85071-1 N1",
        wd=13.9,
        lanes=2,
        n=5,
        gsw="RUST",
        spans=(35.76, 66.554),
        cols=HCOLS,
        r=0.55,
        clr=5.5,
        dmax=2.6,
        lamps=0.0,
    ),
    dict(
        name="S1",
        skew="road",
        chain="hsb",
        way=23426537,
        ab="85071-2 S1",
        wd=14.05,
        t=(-6.3, 7.75),
        lanes=2,
        n=5,
        gsw="RUST",
        spans=(67.644, 37.008),
        cols=[-3.3, 0.7, 4.7],
        cap_mid=True,
        r=0.55,
        clr=5.5,
        dmax=2.6,
        lamps=0.0,
        a0=7.9,
    ),
    dict(
        name="E1",
        chain="c14e",
        way=23426711,
        ab="85071-3 E1",
        wd=13.9,
        lanes=2,
        n=5,
        gsw="RUST",
        spans=(30.4, 40.6, 50.484),
        cols=[0.0],
        r=0.9,
        clr=5.9,
        dmax=2.6,
        lamps=0.0,
    ),
    dict(
        name="W1",
        chain="c216w",
        way=23426717,
        ab="85071-4 W1",
        wd=13.9,
        lanes=2,
        n=5,
        gsw="RUST",
        spans=(30.4, 40.6, 50.484),
        cols=[0.0],
        r=0.9,
        clr=5.9,
        dmax=2.6,
        lamps=0.0,
    ),
    dict(
        name="W2",
        chain="c216w",
        way=23426756,
        ab="85071-5 W2",
        wd=14.9,
        lanes=2,
        n=5,
        gsw="RUST",
        spans=(62.812, 52.61),
        cols=[0.0],
        r=0.9,
        clr=5.8,
        dmax=2.6,
        lamps=0.0,
    ),
]

THIS = sys.modules[__name__]


def sample():
    interchange.sample(THIS)


def build():
    return interchange.build(THIS)


if __name__ == "__main__":
    if "--sample" in sys.argv:
        sample()
