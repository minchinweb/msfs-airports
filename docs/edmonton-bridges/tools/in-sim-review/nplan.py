# points along every drawn piece of road beside a deck (interchange.short_road) -> nplan.json
from concurrent.futures import ProcessPoolExecutor, as_completed
import contextlib
import glob
import importlib
import io
import json
import re
import sys
import time

T = "D:/Code/msfs-airports/scenery-alberta-vfr/tools/bridges/"
sys.path.insert(0, T)


def one(c):
    try:
        with contextlib.redirect_stdout(io.StringIO()):
            import interchange as I

            seen = []
            o = I.short_road

            def rec(m, ax, s0, s1, y, w, bare, dives, decks, *a, **k):
                seen.append(
                    (ax, s0, s1, I.eased(y, bare, s0, s1, decks), bare, w, dives, decks)
                )
                return o(m, ax, s0, s1, y, w, bare, dives, decks, *a, **k)

            I.short_road = rec
            cfg = importlib.import_module("site_" + c)
            cfg.build()
            from bridgelib import Frame

            fr = Frame(cfg.LAT0, cfg.LON0)
            out = []
            for ax, s0, s1, lv, bare, w, dv, dk in seen:
                for q, sg, d in ((s0, -1, dv[0]), (s1, 1, dv[1])):
                    if not d:
                        continue
                    ss = [q + sg * x for x in (2, 8, 16, 30)]
                    out.append(
                        dict(
                            s0=s0,
                            s1=s1,
                            decks=dk,
                            dives=dv,
                            end=q,
                            rows=[
                                [
                                    s,
                                    round(lv(q - sg * 14) + cfg.DATUM, 2),
                                    round(bare(max(0, min(ax.L, s))) + cfg.DATUM, 2),
                                    round(w(q), 1),
                                    [round(x, 7) for x in fr.ll(*ax.en(s, 0))],
                                ]
                                for s in ss
                                if 0 <= s <= ax.L
                            ],
                        )
                    )
        return c, dict(datum=cfg.DATUM, lat=cfg.LAT0, lon=cfg.LON0, segs=out)
    except Exception as e:
        return c, repr(e)[:160]


if __name__ == "__main__":
    cs = [
        re.search(r"site_(\w+)\.py", f)[1]
        for f in glob.glob(T + "site_*.py")
        if "interchange" in open(f, encoding="utf8").read()
    ]
    if len(sys.argv) > 1:
        cs = sys.argv[1:]
    R = {}
    bad = {}
    with ProcessPoolExecutor(5) as ex:
        for f in as_completed([ex.submit(one, c) for c in cs]):
            c, o = f.result()
            (R if isinstance(o, dict) else bad)[c] = o
    json.dump(R, open("nplan.json" if len(sys.argv) < 2 else "eplan.json", "w"))
    print(
        len(R),
        "segs",
        sum(len(v["segs"]) for v in R.values()),
        "points",
        sum(len(s["rows"]) for v in R.values() for s in v["segs"]),
    )
    print(bad)
