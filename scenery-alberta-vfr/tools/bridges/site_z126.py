"""Z126 50 Street over the CPKC tracks and 82 Avenue, just north of Sherwood Park Freeway: twin overpasses (2024 and 2025).

Sourced (docs/edmonton-bridges/reference/Z126-50-street-rail-overpass, HANDOFF-T2.md):
  * plan, deck outline and skew: OSM ways in geometry.json;
  * City of Edmonton project page, newsletter and photos (August 2026), and the APEGA tour notice: one structure per direction, two spans,
    steel girders, round pier columns between the track and 82 Avenue, three lanes each way, a sidewalk on the west side and a shared path
    on the east side, retaining walls (MSE) along both approaches;
  * conference abstract: about 70 m long, approach fills up to 11 m high.
Assumed (flagged): everything else.  The bridges are newer than the 2018 LiDAR and not in Alberta's export, so the levels are designed here:
7.1 m over the rail, girders of span / 22, grades of up to 4.4 % and 5.8 % down to the 2018 street level at both ends.
"""

import json
import math
import sys

from bridgelib import *
import interchange

CODE, TITLE = "Z126", "50 Street rail overpass"
DATUM = 670.0
F = "Z126-50-street-rail-overpass"
LAT0, LON0 = 53.51813, -113.41848
SAMPLES = ROOT / "docs/edmonton-bridges/reference" / F / "elevation/z126-samples.json"
STEP = 6.0
LAST = None
MODEL = "br_z126_50_street_rail"
VIEWS = [("a", 205.0, 35.0), ("b", 120.0, 30.0), ("c", 20.0, 10.0)]
PREVIEW_SPAN = 800.0
RAMP_W = 8.6
APPROACH_T = True  # the approaches meet the decks, off-centre on their OSM lines
APP_WHOLE = True  # built after the sim's aerial: cut short, the approaches ended in mid-air (2026-12-29)
MAXAPP = 1e9  # the whole approach is drawn, from street level to street level
MAIN_W = 14.3
SAME = dict(slope=0.03, side_sw=CONC)

CHAINS = {
    "nb": dict(
        SAME,
        ways=[1315454813, 1315454814, 1283801422, 1266762008],
        far=MAIN_W,
        inner=True,
    ),
    "sb": dict(
        SAME,
        ways=[1283803922, 1283803923, 1283803921, 1315454812],
        far=MAIN_W,
        inner=True,
    ),
    "path": dict(SAME, ways=[1539607480, 1539607481, 1539607479], far=4.0),
}
YH = {"ave82": [1371196918, 1536575806]}
RAIL = [1308613064]
BASE = dict(
    ab="not in the export",
    gsw="RUST",
    spans=(36.0, 36.0),
    r=0.6,
    clr=7.1,
    dmax=1.64,
    lamps=36.0,
    rail_sw=RAILSTEEL,
    cap_mid=True,
)
DECKS = [
    dict(BASE, name="NB", chain="nb", way=1283801422, a0=2.3, skew=-0.8, wd=14.3, t=(-7.8, 6.5), carriage=12.6, lanes=3, n=6,
         cols=[-5.6, -0.65, 4.3]),
    dict(BASE, name="SB", chain="sb", way=1283803923, twin="NB", skew=-0.8, wd=16.4, t=(-9.9, 6.5), t_c=-0.7, carriage=12.6, lanes=3, n=7,
         sidewalk=-1, sidewalk_w=2.1, cols=[-7.4, -1.7, 4.0]),
    dict(BASE, name="PATH", chain="path", way=1539607481, twin="NB", skew=-0.8, wd=4.05, t=(-2.1, 1.95), carriage=3.2, lanes=1, n=2,
         cols=[0.0], lamps=0.0, bare=(1,)),
]  # fmt: skip
# designed road level against distance north along the northbound line from the south end of its bridge way
RAIL_TOP = 671.5  # 2018 LiDAR at the crossing, plus the rail
CREST = RAIL_TOP + 7.1 + 0.12 + 1.64 + 0.3 + 0.1
SOUTH, NORTH = (-270.0, -10.0), (87.0, 405.0)


THIS = sys.modules[__name__]


def _ease(u, f=0.2):
    """0 to 1 with a straight middle and parabolic ends over the fraction f."""
    u = max(0.0, min(1.0, u))
    g = 1 / (1 - f)
    if u < f:
        return g * u * u / (2 * f)
    if u > 1 - f:
        return 1 - g * (1 - u) ** 2 / (2 * f)
    return g * (u - f / 2)


def sample():
    """As interchange.sample, with the 2018 street levels replaced by the designed profile between SOUTH and NORTH."""
    interchange.sample(THIS)
    smp = json.loads(SAMPLES.read_text(encoding="utf-8"))
    fr = Frame(LAT0, LON0)
    nax, marks = interchange.chain(THIS, fr, CHAINS["nb"]["ways"])
    base = marks[1283801422]
    street = profile(
        [
            (s - base, c)
            for s, c in zip(smp["nb"]["ss"], smp["nb"]["crown"])
            if c is not None
        ]
    )
    top = CREST - DATUM

    def level(q):
        if q <= SOUTH[1]:
            y0 = street(SOUTH[0])
            return y0 + (top - y0) * _ease((q - SOUTH[0]) / (SOUTH[1] - SOUTH[0]))
        if q >= NORTH[0]:
            y1 = street(NORTH[1])
            return y1 + (top - y1) * _ease((NORTH[1] - q) / (NORTH[1] - NORTH[0]))
        return top

    for name in CHAINS:
        ax, _ = interchange.chain(THIS, fr, CHAINS[name]["ways"])
        rec = smp[name]
        for i, s in enumerate(rec["ss"]):
            q = project(nax, *ax.en(s, 0), 2000)[0] - base
            if SOUTH[0] < q < NORTH[1]:
                y = level(q)
                rec["crown"][i], rec["dsm"][i] = round(y + 0.1, 3), round(y + 0.12, 3)
    SAMPLES.write_text(json.dumps(smp), encoding="utf-8")


def _approaches(name):
    """The drawn approach roads of a chain, turned to the skewed joints as in interchange.build: [(axis, first and last station)]."""
    roads, lay = LAST
    r = roads[name]
    out = []
    for s0, s1, *_ in r["segs"]:
        ends = []
        for d in r["brs"]:
            L = lay[d["name"]]
            for q, a in ((s0, "s1"), (s1, "s0")):
                if abs(q - L["base"] - L[a]) < 0.01:
                    y = lambda x, d=d, c=L[a]: d["ydeck"](c + x)
                    ends.append((q, L["k"], interchange._t_end(d, a == "s1"), y))
        out.append((interchange._skew_road(r["ax"], s0, s1, ends, r["side"]), s0, s1))
    return out


def _high(r, ax, s0, s1):
    """Stations where the road stands more than 1.5 m above the ground."""
    ground = lambda s: (r["gl"](s) + r["gr"](s)) / 2
    return [s for s in ax.stations(s0, s1, 6.0) if r["y"](s) - ground(s) > 1.5]


def _details(m):
    """Barriers on the retaining walls, the abutment faces and the fill between the two carriageways."""
    roads, lay = LAST
    for name in CHAINS:
        r = roads[name]
        y = r["y"]
        for ax, s0, s1 in _approaches(name):
            st = _high(r, ax, s0, s1)
            # the abutment face, from the girders down to the ground: the 2018 terrain is flat here
            for q, inward in ((s0, 1.0), (s1, -1.0)):
                if any(
                    abs(q - lay[d["name"]][k]) < 0.01
                    for d in r["brs"]
                    for k in ("a0", "a1")
                ):
                    w, low = r["w0"](q) / 2, min(r["gl"](q), r["gr"](q)) - 0.5
                    face = [
                        ax.p3(q, -w, y(q) - 0.3),
                        ax.p3(q, w, y(q) - 0.3),
                        ax.p3(q, w, low),
                        ax.p3(q, -w, low),
                    ]
                    m.poly(face, CONC, ax.p3(q + 5.0 * inward, 0.0, y(q) - 5.0))
            for sg in (-1, 1):
                P = lambda s, dt, h: ax.p3(
                    s, sg * (r["w0"](s) / 2 - 0.25) + dt, y(s) + h
                )
                for a, b in zip(st, st[1:]):
                    c = P((a + b) / 2, 0.0, 0.4)
                    m.poly(
                        [
                            P(a, -0.15, 0.85),
                            P(b, -0.15, 0.85),
                            P(b, 0.15, 0.85),
                            P(a, 0.15, 0.85),
                        ],
                        CONC,
                        c,
                    )
                    for t in (-0.15, 0.15):
                        m.poly(
                            [P(a, t, 0.0), P(b, t, 0.0), P(b, t, 0.85), P(a, t, 0.85)],
                            CONC,
                            c,
                        )
    nb, sb = roads["nb"], roads["sb"]
    west = _approaches("sb")
    for ax, s0, s1 in _approaches("nb"):
        rows = []
        for s in _high(nb, ax, s0, s1):
            p = ax.p3(s, nb["w0"](s) / 2, nb["y"](s) - 0.03)
            # the point of the southbound inner edge straight across
            best = None
            for wx, w0, w1 in west:
                for k in range(int((w1 - w0) / 1.5) + 1):
                    q = w0 + 1.5 * k
                    e, n = wx.en(q, sb["w0"](q) / 2)
                    dist = math.hypot(e - p[0], n - p[2])
                    if best is None or dist < best[0]:
                        best = (dist, (e, sb["y"](q) - 0.03, n))
            rows.append((p, best[1], nb["gl"](s)))
        for (p, q, _g), (p1, q1, _g1) in zip(rows, rows[1:]):
            c = ((p[0] + q1[0]) / 2, p[1] - 5.0, (p[2] + q1[2]) / 2)
            m.poly([p, p1, q1, q], GRASS, c)
        for (p, q, g), (o, *_rest) in (
            (rows[0], rows[1]),
            (rows[-1], rows[-2]),
        ):  # end walls
            low = lambda v: (v[0], min(g, v[1]) - 0.5, v[2])
            m.poly([p, q, low(q), low(p)], CONC, (o[0], o[1] - 3.0, o[2]))


def build():
    out = interchange.build(THIS)
    _details(out["parts"][0][1])
    return out


if __name__ == "__main__":
    if "--sample" in sys.argv:
        sample()
