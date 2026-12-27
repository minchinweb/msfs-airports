"""S344 CPKC Scotford Subdivision over Sherwood Park Freeway: Alberta 76096-1 (B108), a two-track deck with one track (1968).

Sourced (docs/edmonton-bridges/reference/S344-cpkc-sherwood-park-freeway, HANDOFF-T2.md):
  * plan: OSM ways in geometry.json; the deck is 4 m south of the OSM line on the 2018 LiDAR and the 2019 aerial;
  * heights: 2018 LiDAR.  A train stood on the track, so the deck level is read on the empty south half (sample());
  * Alberta Structure-Export.csv: spans of 11.6, 30.5, 30.5 and 11.6 m, WG (steel girders), 30 degree skew, 10.1 m gross width;
  * 2018 street photos: red plate girders and handrails, two rectangular concrete shafts per pier without a cap.
Assumed (flagged): girder count and depth, shaft widths.
"""

import json
import sys

from bridgelib import *
import interchange

CODE, TITLE = "S344", "CPKC over Sherwood Park Freeway"
DATUM = 664.0
F = "S344-cpkc-sherwood-park-freeway"
LAT0, LON0 = 53.51481, -113.42482
SAMPLES = ROOT / "docs/edmonton-bridges/reference" / F / "elevation/s344-samples.json"
STEP = 6.0
LAST = None
MODEL = "br_s344_cpkc_freeway"
VIEWS = [("a", 205.0, 35.0), ("b", 120.0, 30.0), ("c", 20.0, 10.0)]
PREVIEW_SPAN = 260.0
RAMP_W = 8.6
APPROACH_T = True  # the approaches meet the decks, off-centre on their OSM lines
MAXAPP = 60.0
MAIN_W = 7.0

TRACK = (-1.6,)  # offset of the track from its OSM line
CHAINS = {
    "cp": dict(
        ways=[23245883, 23246266, 348764067], far=MAIN_W, rail=TRACK, app=(60.0, 60.0)
    )
}
YH = {"eb": [995106412], "wb": [995106410]}
RAIL = []
DECKS = [
    dict(name="CP", ab="76096-1", chain="cp", way=23246266, a0=-2.1, skew=-0.577, spans=(11.6, 30.5, 30.5, 11.6), wd=10.1, t=(-9.1, 1.0),
         gsw="RAILRED", lanes=0, rail=TRACK, clr=5.3, dmax=2.0, lamps=0.0, n=4, cols=[-6.6, -1.5],
         shafts=(0.8, [(-8.3, -5.0), (-3.1, 0.2)])),
]  # fmt: skip


THIS = sys.modules[__name__]


def sample():
    """As interchange.sample, with the deck level read 6.3 m right of the OSM line, clear of the train on the track."""
    from lidar_pil import Grid

    interchange.sample(THIS)
    smp = json.loads(SAMPLES.read_text(encoding="utf-8"))
    dsm = Grid(SAMPLES.parent / "dsm-2018-1m.tif")
    fr = Frame(LAT0, LON0)
    ax, marks = interchange.chain(THIS, fr, CHAINS["cp"]["ways"])
    base, d = marks[23246266], DECKS[0]
    a0, a1 = base + d["a0"], base + d["a0"] + sum(d["spans"])
    smp["cp"]["dsm"] = [
        round(dsm.at(*fr.ll(*ax.en(s, -6.3))) - DATUM, 3) if a0 < s < a1 else None
        for s in smp["cp"]["ss"]
    ]
    SAMPLES.write_text(json.dumps(smp), encoding="utf-8")


def build():
    return interchange.build(THIS)


if __name__ == "__main__":
    if "--sample" in sys.argv:
        sample()
