"""R298 Henday southwest river bridges: the twin steel bridges of Highway 216 over the North Saskatchewan River, southwest Edmonton (2005), with the path hung under the eastbound one (R299 is the westbound bridge)

Sourced (docs/edmonton-bridges/reference/R298-henday-southwest-river NOTES.md, HANDOFF-T2.md, geometry.json):
  * plan: OSM; deck levels, deck edges, openings (abutment stations) and skew: 2018 LiDAR (interchange.py);
  * Alberta Structure-Export.csv (85014-1, 85014-2): spans, girder type, published widths and skew;
  * 2019 aerial: checked against the deck outline, footways and lanes.
Assumed (flagged): girder count and depth, columns, 5.0 m clearance limit (none published), 4:1 slopes, lane lines at 3.6 m, weathering steel, lamps every 45 m on the outer barrier (seen in street photos, spacing not measured), the path's level (straight between its banks) and its line between the pier columns.
"""

import sys

from bridgelib import *
import deck_marks
import interchange

CODE, TITLE = "R298", "Henday southwest river bridges"
DATUM = 621.50
F = "R298-henday-southwest-river"
LAT0, LON0 = 53.4598, -113.6153
SAMPLES = ROOT / "docs/edmonton-bridges/reference" / F / "elevation/r298-samples.json"
STEP = 6.0
LAST = None
MODEL = "br_r298_henday_southwest_river"
VIEWS = [("a", 205.0, 35.0), ("b", 120.0, 30.0), ("c", 20.0, 60.0)]
PREVIEW_SPAN = 560.0
MAXAPP = 300.0
RAMP_W = 8.6
RAIL_SW = RAILSTEEL  # galvanized
MAIN_W = 10.7
APPROACH_T = True  # the approaches meet the decks, off-centre on their OSM lines
KEEP_CLEAR = True  # no slope over the roads below
NEAR_FIT = 27.0  # no first returns (vehicles, gantries) in the approach levels

CHAINS = {
    "EB": dict(
        ways=[1364172092, 22916026, 1287307052, 758869441],
        far=10.7,
        inner=True,
        app=(160.0, 160.0),
    ),
    "WB": dict(
        ways=[1364169899, 22916030, 1290048276, 1290048277, 25394487],
        far=10.7,
        inner=True,
        app=(160.0, 160.0),
    ),
}
YH = {"under": [687227558, 1346598544]}
RAIL = []
DECKS = [
    dict(name='EB', ab='85014-1', chain='EB', way=22916026, a0=15.4, skew=0.0, spans=(80, 100, 100, 80), wd=14.8, t=(-7.3, 7.5), n=5, cols=[-4.1, 4.3], cap_mid=True, r=1.1, gsw='RUST', dmax=3.6, clr=5.0, lamps=0.0, inner=1, lanes=1, carriage=14.2),
    dict(name='WB', ab='85014-2', chain='WB', way=22916030, a0=17.3, skew=0.0, spans=(80, 100, 100, 80), wd=14.9, t=(-7.6, 7.3), n=5, cols=[-4.3, 4.1], cap_mid=True, r=1.1, gsw='RUST', dmax=3.6, clr=5.0, lamps=0.0, inner=1, lanes=1, carriage=14.3),
]  # fmt: skip
MARKS = {
    "EB": dict(
        yellow=[3.7],
        dash=[0.0],
        solid=[-3.7],
        lamps=[
            (40.0, -1),
            (85.0, -1),
            (130.0, -1),
            (175.0, -1),
            (220.0, -1),
            (265.0, -1),
            (310.0, -1),
            (355.0, -1),
        ],
        strips=[(-7.05, -6.6, 0.85)],
    ),
    "WB": dict(
        yellow=[3.7],
        dash=[0.0],
        solid=[-3.7],
        lamps=[
            (40.0, -1),
            (85.0, -1),
            (130.0, -1),
            (175.0, -1),
            (220.0, -1),
            (265.0, -1),
            (310.0, -1),
            (355.0, -1),
        ],
        strips=[(-7.35, -6.9, 0.85)],
    ),
}

THIS = sys.modules[__name__]


def sample():
    interchange.sample(THIS)


PATH_WAY, PATH_W = 75816167, 4.5  # Alberta 85014-3: 4.0 m clear, 4.5 m deck


def _extra(out):
    """The path under the eastbound deck, straight between the 2018 bare earth at the ends of its OSM way, on hangers."""
    m, fr = out["parts"][0][1], out["frame"]
    roads, lay = LAST
    road, L, d = roads["EB"]["ax"], lay["EB"], DECKS[0]
    osm = fr.axis(find_way(F, PATH_WAY))
    ends = [project(road, *osm.en(s), 2000) for s in (0.0, osm.L)]
    (q0, t0), (q1, t1) = ends[0][:2], ends[1][:2]
    pts = []
    for i in range(
        41
    ):  # OSM's line at the banks, between the pier columns in the middle (OSM's own line meets them)
        q = q0 + (q1 - q0) * i / 40
        w = min(1.0, min(abs(q - q0), abs(q - q1)) / 25.0)
        pts.append(fr.ll(*road.en(q, (t0 if i < 20 else t1) * (1 - w))))
    ax = fr.axis(pts)
    y0, y1 = PATH_ENDS
    yp = lambda s: y0 + (y1 - y0) * s / ax.L
    ribbon(
        m,
        ax,
        0.0,
        ax.L,
        -PATH_W / 2,
        PATH_W / 2,
        lambda s: yp(s) - 0.6,
        yp,
        CONC,
        step=10.0,
        sw_bot=CONCD,
    )
    for sg in (-1, 1):
        railing(
            m,
            ax,
            0.0,
            ax.L,
            sg * (PATH_W / 2 - 0.15),
            yp,
            h=1.2,
            post_step=2.5,
            sw_post=RUST,
            rails=3,
            step=10.0,
            post_w=0.1,
        )
    n = int(ax.L // 10)
    for i in range(1, n):
        s = ax.L * i / n
        q = project(road, *ax.en(s), 2000)[0]
        if not L["a0"] + 3 < q < L["a1"] - 3:
            continue
        top = d["ydeck"](q - L["base"]) - 0.3 - d["dmax"]
        for sg in (-1, 1):
            x, _y, z = ax.p3(s, sg * (PATH_W / 2 + 0.1), 0.0)
            if top - yp(s) > 1.0:
                beam(m, (x, yp(s) - 0.6, z), (x, top, z), 0.16, 0.16, RUST)


PATH_ENDS = (636.2 - DATUM, 640.9 - DATUM)


def build():
    out = interchange.build(THIS)
    deck_marks.add(THIS, out["parts"][0][1])
    _extra(out)
    return out


if __name__ == "__main__":
    if "--sample" in sys.argv:
        sample()
