# pg.py N : pages of 6 from order.txt for sheets not yet on a page (paged.txt); makes at most N full pages
import glob
import os
import subprocess
import sys

o = open("order.txt").read().split()
d = set(open("paged.txt").read().split()) if os.path.exists("paged.txt") else set()
t = [k for k in o if k not in d and os.path.exists(f"sheets/{k}.jpg")]
part = "all" in sys.argv
for _ in range(int(sys.argv[1])):
    p = t[:6]
    t = t[6:]
    if len(p) < 6 and not (part and p):
        break
    n = len(glob.glob("pp*.jpg")) + 1
    f = f"pp{n:02d}.jpg"
    subprocess.run([sys.executable, "page.py", f, *p], check=True)
    open("paged.txt", "a").write(" ".join(p) + "\n")
    print(f, *p)
