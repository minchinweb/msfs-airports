"""The three Capital Line underpasses (U404-U406): a walled trench and a plain concrete mouth at each end."""

from lrtlib import *
from lrtlib import _f


def underpass(code, title, ends, sw, coping=None, strut=None):
    """ends = [dict(rid, s0, s1, R, L, mouth, top=[(s, elevation)], right=(a, b), left=(a, b), struts=(a, b, step))]."""

    def rest(lod, lines, extra):
        for ln, e in zip(lines, ends):
            ax = ln.ax
            top = profile([(s, y - ln.datum) for s, y in e["top"]])
            for m in lod:
                for t, th, (a, b) in (
                    (e["R"], -0.5, e["right"]),
                    (e["L"], 0.5, e["left"]),
                ):
                    us = grid(a, b, 8.0) if m is not lod[2] else [a, b]
                    wall(m, ax, us, t, lambda s: ln.Y(s) - 1.0, lambda s: top(s) + 0.6, th, sw, coping=coping if m is lod[0] else None)  # fmt: skip
                s = e["mouth"]
                d = -1 if s == e["s0"] else 1
                mouth(
                    m,
                    ax,
                    s,
                    d,
                    _f(e["R"])(s),
                    _f(e["L"])(s),
                    ln.Y(s),
                    top(s),
                    sw,
                    clear=5.0,
                    lid=5.0,
                )
            for t, (a, b) in (
                (e["R"] - 0.25, e["right"]),
                (e["L"] if callable(e["L"]) else e["L"] + 0.25, e["left"]),
            ):
                if callable(
                    t
                ):  # a wall that is not parallel to the track: a rail along its own line
                    own = Axis([ax.en(s, t(s) + 0.25) for s in grid(a, b, 8.0)])
                    pipe_rail(lod[0], own, 0.0, own.L, 0.0, lambda s: top(a + s) + (0.76 if coping is not None else 0.6), DARK)  # fmt: skip
                    continue
                pipe_rail(
                    lod[0],
                    ax,
                    a,
                    b,
                    t,
                    lambda s: top(s) + (0.76 if coping is not None else 0.6),
                    DARK,
                )
            if "struts" in e:
                a, b, st = e["struts"]
                for i in range(int((b - a) / st) + 1):
                    s = a + i * st
                    for m in lod[:2]:
                        beam(
                            m,
                            ax.p3(s, e["R"], top(s) + 0.05),
                            ax.p3(s, e["L"], top(s) + 0.05),
                            0.8,
                            0.6,
                            sw,
                        )
            extra += cut(ln, code, title, *sorted((s, s + d * 4.0)), e["R"], e["L"])

    return portal(
        code, title, [(e["rid"], e["s0"], e["s1"], e["R"], e["L"]) for e in ends], rest
    )
