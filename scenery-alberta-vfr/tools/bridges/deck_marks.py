"""Lane lines, raised medians, walks, barriers and lamps on the decks of an interchange.py site, read off the aerial.

add(cfg) draws cfg.MARKS on the model that interchange.build(cfg) has just laid out: {deck name: dict of
  yellow / solid = [offsets], dash = [offsets]          lines, metres left of the deck's OSM line
  strips = [(t0, t1, height)]                           concrete strips on the deck (raised median, walk, barrier)
  hatch = (t0, t1, step)                                yellow gore bars, 9 m long, from t0 to t1
  lamps = [(s, side)]}                                  lamps at station s of the deck way, on the right (-1) or left (+1) edge
Site decks set lanes=1 and carriage = wd - 0.6, which hides girder_deck's own edge lines under its barriers.
"""

from bridgelib import *
import interchange

H = 0.02  # paint above the deck


def _band(m, dax, yl, s0, s1, t0, t1, h, sw, slant=None, n=1):
    """A strip from s0 to s1 between offsets t0 < t1, h above the deck; `slant` = offsets (at s0, at s1) of a slanted bar's centre."""
    for i in range(n):
        a, b = s0 + (s1 - s0) * i / n, s0 + (s1 - s0) * (i + 1) / n
        oa, ob = slant or (0.0, 0.0)
        P = lambda s, t, y: dax.p3(s, t, yl(s) + y)
        c = dax.p3((a + b) / 2, (t0 + t1 + oa + ob) / 2, yl((a + b) / 2) - 1.0)
        m.poly([P(a, oa + t0, h), P(b, ob + t0, h), P(b, ob + t1, h), P(a, oa + t1, h)], sw, c)  # fmt: skip
        if h > 0.05:
            c = dax.p3((a + b) / 2, (t0 + t1) / 2, yl((a + b) / 2) + h / 2)
            for t in (t0, t1):
                m.poly([P(a, t, -0.02), P(b, t, -0.02), P(b, t, h), P(a, t, h)], sw, c)


def add(cfg, m):
    roads, lay = cfg.LAST
    for d in cfg.DECKS:
        k = cfg.MARKS.get(d["name"])
        if not k:
            continue
        ax, L = roads[d["chain"]]["ax"], lay[d["name"]]
        sub = Axis([ax.en(s, 0) for s in ax.stations(L["a0"], L["a1"], 0)])
        yl = lambda s, d=d, L=L: d["ydeck"](s + L["s0"])
        dax = interchange._skew_deck(
            sub, L["k"], yl, {a: b for a, b in d.items() if a != "t1"}
        )
        n = max(1, int(sub.L / 12))
        for key, sw in (("yellow", YELLOWR), ("solid", WHITE)):
            for t in k.get(key, ()):
                _band(m, dax, yl, 0.0, sub.L, t - 0.08, t + 0.08, H, sw, n=n)
        for t in k.get("dash", ()):
            s = 2.0
            while s + 3.0 < sub.L:
                _band(m, dax, yl, s, s + 3.0, t - 0.07, t + 0.07, H, WHITE)
                s += 9.0
        for t0, t1, h in k.get("strips", ()):
            _band(m, dax, yl, 0.0, sub.L, t0, t1, h, CONC, n=n)
        if "hatch" in k:
            t0, t1, step = k["hatch"]
            s = 4.0
            while s + 9.0 < sub.L:
                _band(m, dax, yl, s, s + 9.0, -0.3, 0.3, H, YELLOWR, (t0, t1))
                s += step
        lo, hi = d.get("t", (-d["wd"] / 2, d["wd"] / 2))
        for s, sg in k.get("lamps", ()):
            s -= L["s0"]
            t = hi - 0.5 if sg > 0 else lo + 0.5
            (e, y, nn), (e2, _y, n2) = dax.p3(s, t, yl(s)), dax.p3(s, t - sg, yl(s))
            lamp(m, e, nn, y, 11.0, 2.4, e2 - e, n2 - nn)
