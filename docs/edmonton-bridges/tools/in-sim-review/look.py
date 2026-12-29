# look.py NAME LAT LON ALT X Z Y [dist] [az] : close view of a model point (model east = -x, north = +z)
import math
import subprocess
import sys
import time

import cap

n, la, lo, al, x, z, y = sys.argv[1], *map(float, sys.argv[2:8])
d = float(sys.argv[8]) if len(sys.argv) > 8 else 80
az = math.radians(float(sys.argv[9]) if len(sys.argv) > 9 else 180)
kx = 111320 * math.cos(math.radians(la))
f = lambda e, nn: (la + nn / 111300, lo + e / kx)
e, nn = -x, z
c = f(e + d * math.sin(az), nn + d * math.cos(az))
t = f(e, nn)
pl = f(e, nn - 900)
i = f"{n}{time.time():.0f}"
open("cmd.txt", "w").write(
    f"{i} {c[0]:.7f} {c[1]:.7f} {al+y+d*.35:.1f} {t[0]:.7f} {t[1]:.7f} {al+y:.1f} 0.8 {pl[0]:.6f} {pl[1]:.6f} {al+900:.0f}"
)
time.sleep(9)
im = cap.grab()
im.resize((960, int(960 * im.height / im.width))).save(f"look_{n}.jpg", quality=80)
print(n, open("ack.txt").read()[:80])
