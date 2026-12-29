"""Long railway trestles across Alberta (Z1055 to Z1069), all drawn from one table, trestles.json, by railspan.mixed.

Each row: the centre line of the track from 160 m before the bridge to 160 m past it, the level of the track along it, the ground the
towers stand on, the spans and their kinds (railspan.mixed's letters, plus "f", the banks that run on until the sim's own track is met).
How each was measured, and what is assumed: docs/edmonton-bridges/trestles-alberta.md.
"""

import json
from pathlib import Path

import numpy as np

import bridgelib
from bridgelib import *
from railspan import mixed

DATA = {
    r["code"]: r
    for r in json.loads(
        (Path(__file__).resolve().parent / "trestles.json").read_text(encoding="utf-8")
    )
}


def order():
    return [c.lower() for c in DATA]


def build(code):
    r = DATA[code]
    fr = Frame(*r["centre"])
    line = fr.axis(
        [tuple(p) for p in r["line"]]
    )  # station 0 is r["s0"] before the bridge
    alt = r["alt"]
    a, spans = r["start"], r["spans"]
    b = a + sum(spans)
    ax = Axis([line.en(q) for q in line.stations(a, b, None)])
    prof = lambda t: (
        np.array([p[0] for p in t]) - a,
        np.array([p[1] for p in t]) - alt,
    )
    (ys, yv), (gs, gv) = prof(r["level"]), prof(r["ground"])
    y = lambda s: float(np.interp(s, ys, yv))
    piers = [float(q) for q in np.cumsum(spans[:-1])]
    pg = [float(np.interp(q, gs, gv)) for q in piers]
    sw = getattr(bridgelib, r.get("sw", "BLACKST"))
    d = dict(
        kinds=r["kinds"],
        pier=r.get("pier", "conc"),
        rail=() if r.get("bare") else (0.0,),
        bank=list(zip(gs, gv)),
        steel=dict(
            dict(sw=sw, depth=2.0, track=not r.get("bare")), **r.get("steel", {})
        ),
        timber=dict(
            refuge=not r.get("bare"),
            storey=5.0,
            bare=bool(r.get("bare")) and not r.get("trail"),  # a trail gets guardrails
        ),
    )
    m = BMesh()
    mixed(m, ax, y, *r.get("t", (-2.15, 2.15)), d, piers, pg, y)
    return dict(
        code=code,
        title=r["title"],
        lat0=r["centre"][0],
        lon0=r["centre"][1],
        alt=alt,
        parts=[(r["model"], m)],
        frame=fr,
        axis=ax,
        views=[("a", r.get("az", 205.0), 14.0)],
        preview=dict(span=(b - a) * 1.02, water=False),
    )
