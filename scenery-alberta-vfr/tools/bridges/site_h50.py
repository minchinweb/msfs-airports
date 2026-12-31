"""H50 Henday / Yellowhead east (Anthony Henday Drive and Highway 16, Edmonton, opened 2016): twelve decks of Alberta files 76652,
76650 and 78972, the two Henday carriageways and the ramp chains.

Sourced (docs/edmonton-bridges/reference/H50-yellowhead-east NOTES.md, HANDOFF-T2.md, geometry.json "alberta_structures"):
  * plan: OSM ways (decks 220972750 N-3, 103573720 (on N-3, the EN loop beside Henday), 32833848 S-4, 103485475 NW1-5,
    103485477 NW2-6, 496879047 NW3-8, 103485473 SE-7, 103485451 ES-9, 103573718 76650 N-4, 32832866 76650 S-5, 245395445 76650 NW-6,
    375939122 78972 N-1, 103485478 and 984139010 78972 S-2; the chains, the Yellowhead carriageways and the rail lines were added to
    geometry.json from the OSM API on 2026-12-14);
  * heights: 2018 LiDAR.  Roads are the bare-earth crown (max DTM within 3 m of the centreline), sampled by
    `python -I site_h50.py --sample` (needs the gitignored .tif clips) into elevation/h50-samples.json, which build() reads; deck levels
    are a robust quadratic fit to the first returns along each deck, lowered 0.12 m for vehicles and rails;
  * Alberta Structure-Export.csv (2026-12-14): span lengths and their count, girder type (WG welded steel, NU precast concrete),
    total clear roadway, theoretical vertical clearance under.  SE-7 has six spans but the export lists five; the sixth (63.6 m) is
    the nominal 415.5 m less the five listed;
  * deck edges (`t`, off-centre on most OSM lines): the 2018 LiDAR surface and the OSM man_made=bridge outlines, which agree to
    about 1 m, with the width set to the clear roadway plus 1.1 m of barriers (2026-12-23).  N-3 and 78972 S-2 are one deck each,
    the ramp lane marked off by paint (2019 aerial);
  * the Commons photo (photos/h50-henday-yellowhead-interchange-edit1.jpg): the flyovers are weathering-steel girders on single round
    columns with hammerhead caps; the Henday decks stand on rows of columns.
Assumed (flagged): where each structure sits along its OSM line (search below: both span orders, every road and rail under the
deck between the abutments, piers clear of them), girder line counts, column counts and sizes, girder depth (span / 22 for WG,
capped by the published clearance), evenly spaced lane lines, ramp roadway widths, 4:1 slopes, lamps.  Colours: asphalt, concrete, rust (weathering steel), grass slopes.
"""

import sys

from bridgelib import ROOT
import interchange

CODE, TITLE = "H50", "Henday / Yellowhead east"
DATUM = 660.00
F = "H50-yellowhead-east"
LAT0, LON0 = 53.570, -113.345
SAMPLES = ROOT / "docs/edmonton-bridges/reference" / F / "elevation/h50-samples.json"
STEP = 6.0
LAST = None
MODEL = "br_h50_henday_yellowhead_east"
VIEWS = [("a", 205.0, 35.0), ("b", 120.0, 30.0), ("c", 20.0, 60.0)]
PREVIEW_SPAN = 2200.0
MAXAPP = 412.0  # the southbound road reaches the end of its line, where H282 takes over
KEEP_CLEAR = True  # retaining walls: no slope over the roads and tracks below
RAMP_W = 8.6
MAIN_W = 14.5
APPROACH_T = True  # the approaches meet the decks, off-centre on their OSM lines

# chains: ways in travel order; main = Henday carriageway (inner side faces the other)
CHAINS = {
    "hnb": dict(
        ways=[
            368769210,
            103573718,
            103573724,
            220972750,
            82659900,
            377818193,
            984139008,
            375939122,
            984139009,
        ],
        far=MAIN_W,
        inner=True,
    ),
    "hsb": dict(
        ways=[
            984139007,
            103485478,
            103485482,
            32833848,
            32832554,
            1340863039,
            32832866,
            376268943,
        ],
        far=MAIN_W,
        inner=True,
    ),
    "nw": dict(
        ways=[
            245395443,
            245395445,
            103485479,
            103485475,
            103485476,
            103485477,
            103485471,
            496879047,
            245395444,
        ],
        far=RAMP_W,
    ),
    "se": dict(
        ways=[103485472, 984138995, 517657110, 103485473, 103485466],
        far=11.0,
    ),
    "se_w": dict(ways=[103485474], far=RAMP_W),
    "es": dict(ways=[103485461, 103485451, 496879046, 103485459], far=RAMP_W),
    "en": dict(ways=[103573710], far=RAMP_W),
    "en_out": dict(ways=[80312715], far=RAMP_W),
    "wn": dict(ways=[103485470], far=11.0),
    "ws": dict(ways=[32831646], far=11.0),
    "hayter": dict(ways=[450768170], far=RAMP_W),
    "ee": dict(ways=[445403689, 445403688], far=RAMP_W),
}
# not drawn (the sim draws them): Yellowhead carriageways and the rail lines; they are only roads under the decks
YH = {
    "yh_e": [61595685, 1286192399, 444831505],
    "yh_w": [61013981, 1286178499, 64972380],
    "deck_lanes": [
        103573720,
        984139010,
    ],  # the ramp lanes on N3 and S78, kept clear of the flyover piers
}
RAIL = [
    38069884,
    1308985572,
    38069885,
    1305889052,
    38105411,
    1337644644,
    1332984521,
    1332984523,
    1332984524,
    478369254,
    37841291,
    38105409,
    38105427,
    37841292,
]
# deck: chain, way, Alberta id, clear width, lanes, girder lines, girder colour, spans (Alberta order), column offsets, column radius,
#       clearance under (Alberta theoretical), max girder depth, lamp step; t = deck edges off the OSM line
DECKS = [
    dict(
        name="N3",
        chain="hnb",
        way=220972750,
        ab="76652-3 N",
        wd=24.2,
        t=(-17.3, 6.9),
        lanes=5,
        n=10,
        gsw="CONCD",
        spans=(39.4, 36.7, 23.6),
        cols=[-14.7, -9.95, -5.2, -0.45, 4.3],
        cap_mid=True,
        r=0.55,
        clr=7.2,
        dmax=2.0,
        lamps=36.0,
    ),
    dict(
        name="S4",
        chain="hsb",
        way=32833848,
        ab="76652-4 S",
        wd=18.0,
        t=(-10.3, 7.7),
        lanes=3,
        n=6,
        gsw="CONCD",
        spans=(40.8, 36.7, 23.6),
        cols=[-6.8, -1.3, 4.2],
        cap_mid=True,
        r=0.55,
        clr=8.3,
        dmax=2.0,
        lamps=36.0,
    ),
    dict(
        name="NW1",
        chain="nw",
        way=103485475,
        ab="76652-5 NW1",
        wd=10.8,
        lanes=1,
        n=4,
        gsw="RUST",
        spans=(50.0,),
        cols=[],
        r=1.1,
        clr=7.8,
        dmax=2.3,
        lamps=0.0,
    ),
    dict(
        name="NW2",
        chain="nw",
        way=103485477,
        ab="76652-6 NW2",
        wd=11.8,
        t=(-5.0, 6.8),
        lanes=1,
        n=4,
        gsw="RUST",
        spans=(62.2, 57.3, 85.7, 62.0, 48.4),
        cols=[0.9],
        cap_mid=True,
        r=1.25,
        clr=17.2,
        dmax=3.4,
        lamps=0.0,
    ),
    dict(
        name="NW3",
        skew="road",
        chain="nw",
        way=496879047,
        ab="76652-8 NW3",
        wd=15.0,
        lanes=1,
        n=5,
        gsw="RUST",
        spans=(56.6,),
        cols=[],
        r=1.1,
        clr=6.7,
        dmax=2.5,
        lamps=0.0,
    ),
    dict(
        name="SE7",
        chain="se",
        way=103485473,
        ab="76652-7 SE",
        wd=13.9,
        lanes=2,
        n=5,
        gsw="RUST",
        spans=(47.7, 67.1, 91.9, 78.6, 66.6, 63.6),
        cols=[0.0],
        r=1.35,
        clr=8.9,
        dmax=3.6,
        lamps=0.0,
    ),
    dict(
        name="ES9",
        skew="road",
        chain="es",
        way=103485451,
        ab="76652-9 ES",
        wd=14.0,
        t=(-8.0, 6.0),
        lanes=1,
        n=5,
        gsw="RUST",
        spans=(52.0,),
        cols=[],
        r=1.1,
        clr=5.9,
        dmax=2.4,
        lamps=0.0,
    ),
    dict(
        name="N650",
        skew="road",
        chain="hnb",
        way=103573718,
        ab="76650-4 N",
        wd=18.2,
        t=(-11.5, 6.7),
        lanes=3,
        n=7,
        gsw="CONCD",
        spans=(36.0, 30.0),
        cols=[-7.9, -2.4, 3.1],
        cap_mid=True,
        r=0.55,
        clr=7.8,
        dmax=1.8,
        lamps=36.0,
    ),
    dict(
        name="S650",
        skew="road",
        chain="hsb",
        way=32832866,
        ab="76650-5 S",
        wd=22.0,
        t=(-13.9, 8.1),
        lanes=4,
        n=8,
        gsw="CONCD",
        spans=(36.0, 36.0),
        cols=[-10.4, -5.4, -0.4, 4.6],
        cap_mid=True,
        r=0.55,
        clr=7.83,
        dmax=1.8,
        lamps=36.0,
    ),
    dict(
        name="NW650",
        skew="road",
        chain="nw",
        way=245395445,
        ab="76650-6 NW",
        wd=10.4,
        t=(-6.2, 4.2),
        lanes=1,
        n=4,
        gsw="CONCD",
        spans=(33.2, 40.2),
        cols=[-1.0],
        cap_mid=True,
        r=0.9,
        clr=7.1,
        dmax=1.8,
        lamps=0.0,
    ),
    dict(
        name="N78",
        chain="hnb",
        way=375939122,
        ab="78972-1 N",
        wd=21.7,
        t=(-14.7, 7.0),
        lanes=4,
        n=8,
        gsw="CONCD",
        spans=(40.0, 51.0, 26.0),
        cols=[-11.35, -6.35, -1.35, 3.65],
        cap_mid=True,
        r=0.55,
        clr=6.9,
        dmax=2.3,
        lamps=36.0,
    ),
    dict(
        name="S78",
        skew=-0.087,
        chain="hsb",
        way=103485478,
        ab="78972-2 S",
        wd=24.4,
        t=(-17.0, 7.4),
        lanes=5,
        n=10,
        gsw="CONCD",
        spans=(30.0, 45.0, 28.0),
        cols=[-12.3, -7.3, -2.3, 2.7],
        cap_mid=True,
        r=0.55,
        clr=7.2,
        dmax=2.2,
        lamps=36.0,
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
