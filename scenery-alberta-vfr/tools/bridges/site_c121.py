"""C121 Ada Boulevard flyover (1968, City B114): Ada Boulevard over Wayne Gretzky Drive, north of R312.

Sourced (docs/edmonton-bridges/reference/C121-ada-boulevard NOTES.md, geometry.json "alberta_structures"): plan, OSM ways 27259449 +
708321745 (two-way, mapped east to west); heights, 2018 LiDAR (interchange.py); Alberta Structure-Export.csv 76880-1: span type FR
(steel rigid frame), 22.9, 48.8, 22.9 m, gross deck 11.3 m, clear roadway 8.5 m.  Form: a green steel frame girder on two
slant legs that land on the side slopes (Mapillary 2018 frames; repainted 2021, new colour not published).
Assumed (flagged): girder depth (capped at 1.6 m; the haunches at the legs are not drawn), leg slope (0.8 m out per metre down),
leg size, the 5.0 m clearance (not published), the 7.4 m carriageway inside the 8.5 m clear roadway, white centre dashes for a
two-way road (interchange.py draws one-way markings), the north path within the deck width.
"""

import sys

from bridgelib import ROOT
import interchange

CODE, TITLE = "C121", "Ada Boulevard flyover"
DATUM = 632.00
F = "C121-ada-boulevard"
LAT0, LON0 = 53.5602, -113.4427
SAMPLES = ROOT / "docs/edmonton-bridges/reference" / F / "elevation/c121-samples.json"
STEP = 6.0
LAST = None
MODEL = "br_c121_ada_boulevard"
VIEWS = [("a", 205.0, 35.0), ("b", 120.0, 30.0), ("c", 20.0, 60.0)]
PREVIEW_SPAN = 400.0
MAXAPP = 150.0
RAMP_W = 7.4
MAIN_W = 7.4

CHAINS = {
    # westward: the east approaches reversed (negative ids), then the deck and the west approaches in their own node order
    "ada": dict(
        ways=[
            -697833949,
            -27266453,
            -1120702495,
            -1271031173,
            -1070500658,
            27259449,
            708321745,
            27259451,
            27265772,
            697833950,
        ],
        far=MAIN_W,
    ),
}
YH = {"gretzky_sb": [297774808], "gretzky_nb": [1285921051]}
RAIL = []
DECKS = [
    dict(
        name="ADA",
        skew="road",
        chain="ada",
        way=27259449,
        ways=[27259449, 708321745],
        ab="76880-1",
        wd=11.3,
        carriage=7.4,
        lanes=2,
        n=4,
        gsw="GREEN",
        spans=(22.9, 48.8, 22.9),
        cols=[0.0],
        r=0.5,
        clr=5.0,
        dmax=1.6,
        lamps=0.0,
        legs=0.8,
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
