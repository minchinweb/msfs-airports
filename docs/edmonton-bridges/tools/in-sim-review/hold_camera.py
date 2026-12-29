# holds the SimConnect camera; reads one-line commands from cmd.txt: "ID lat lon alt tlat tlon talt fov plat plon palt"
import math
import os
import time

import slew
import wcam
from wcam import *

slew.ev("ZULU_DAY_SET", int(os.environ.get("DAY", "172")))
slew.ev("ZULU_HOURS_SET", 19)
slew.ev("ZULU_MINUTES_SET", 0)
slew.ev("PAUSE_ON")
# from the outside view the sim refuses every camera move (exception 46), so go to the cockpit first (CAMERA STATE 2)
slew.A(slew.h, 772, b"CAMERA STATE", b"number", 4, 0, 0xFFFFFFFF)
slew.W(slew.h, 772, 0, 0, 0, 8, C.byref(C.c_double(2)))
time.sleep(2)
print(acquire(), flush=True)
last = None
cur = None
t0 = time.time()
open("ack.txt", "w").write("")
while time.time() - t0 < 6 * 3600:
    try:
        s = open("cmd.txt").read().strip()
    except OSError:
        s = ""
    if s and s != last:
        last = s
        i, *v = s.split()
        if i == "quit":
            break
        v = list(map(float, v))
        cur = v
        if len(v) > 7:
            slew.place(v[7], v[8], v[9] * 3.2808, 0)
        r = look(*v[:7])
        e = pump(0.3)
        open("ack.txt", "w").write(f"{i} {r} {e}")
    elif cur:
        look(*cur[:7])
        pump(0.4)
    else:
        pump(0.2)
