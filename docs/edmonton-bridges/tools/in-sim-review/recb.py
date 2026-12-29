# recb.py FILE : lines "CODE ooboo note" -> rows of IN-SIM-REVIEW.md ('+' before the code = keep a photo although all is right). No commit.
import datetime
import os
import re
import sys

from PIL import Image

M = "D:/Code/msfs-airports/docs/edmonton-bridges/"
F = M + "IN-SIM-REVIEW.md"
t = open(F, encoding="utf8", newline="").read()
nl = "\r\n" if "\r\n" in t else "\n"
t = t.replace("\r\n", "\n")
d = 0
out = []
for l in open(sys.argv[1], encoding="utf8"):
    if not l.strip():
        continue
    c, m, note = (
        (l.strip() + " ").split(" ", 2) if l.count(" ") > 1 else (l.split() + [""])[:3]
    )
    keep = c[0] == "+"
    c = c.lstrip("+")
    assert len(m) == 5 and not set(m) - set("obn?"), l
    if keep or set(m) & set("b?"):
        Image.open(f"sheets/{c.lower()}.jpg").resize((1536, 640)).save(
            M + f"in-sim/review/{c}.jpg", quality=68
        )
        note = note.strip() + f" [photos](in-sim/review/{c}.jpg)"
    v = " | ".join(
        {"o": "ok", "b": "**BAD**", "n": "n/a", "?": "unclear"}[x] for x in m
    )
    t, n = re.subn(
        rf"^\| {c} \| ([^|]*) \| ([^|]*) \|.*$",
        lambda q: f"| {c} | {q[1]} | {q[2]} | {v} | {datetime.date.today()} | {note.strip()} |",
        t,
        flags=re.M,
    )
    assert n == 1, c
    d += 1
R = [l for l in t.split("\n") if re.match(r"\| [A-Z]+\d+\w* \|", l)]
left = sum("not checked" in l for l in R)
bad = sum("**BAD**" in l for l in R)
t = re.sub(
    r"\*\*Progress:\*\*.*",
    f"**Progress:** {len(R)-left} of {len(R)} checked, {bad} with a problem.",
    t,
)
open(F, "w", encoding="utf8", newline="").write(t.replace("\n", nl))
print(d, "rows;", len(R) - left, "of", len(R), "bad", bad)
