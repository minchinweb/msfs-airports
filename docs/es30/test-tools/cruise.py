# Level cruise speeds: flies from wherever the plane is (airborne), holds each altitude and throttle, prints steady figures, pauses at the end.
# usage: cruise.py ALT:THR[,THR...] ...   e.g. cruise.py 10000:100,80 15000:E100,E80   (E = turbines at idle, electric motors only)
import ctypes as C
import struct
import sys
import time

S = C.WinDLL(r"C:\MSFS 2024 SDK\SimConnect SDK\lib\SimConnect.dll")
h = C.c_void_p()
assert S.SimConnect_Open(C.byref(h), b"es30-cruise", None, 0, None, 0) == 0
A = S.SimConnect_AddToDataDefinition
A.argtypes = [
    C.c_void_p,
    C.c_uint,
    C.c_char_p,
    C.c_char_p,
    C.c_uint,
    C.c_float,
    C.c_uint,
]
G = S.SimConnect_RequestDataOnSimObject
G.argtypes = [C.c_void_p] + [C.c_uint] * 8
W = S.SimConnect_SetDataOnSimObject
W.argtypes = [C.c_void_p] + [C.c_uint] * 5 + [C.c_void_p]
M = S.SimConnect_MapClientEventToSimEvent
M.argtypes = [C.c_void_p, C.c_uint, C.c_char_p]
T = S.SimConnect_TransmitClientEvent
T.argtypes = [C.c_void_p] + [C.c_uint] * 5
for n, u in [
    ("AIRSPEED INDICATED", "Knots"),
    ("AIRSPEED TRUE", "Knots"),
    ("PLANE PITCH DEGREES", "Degrees"),
    ("PLANE BANK DEGREES", "Degrees"),
    ("PLANE HEADING DEGREES TRUE", "Degrees"),
    ("INDICATED ALTITUDE", "Feet"),
    ("VERTICAL SPEED", "Feet per minute"),
    ("PLANE ALT ABOVE GROUND", "Feet"),
    ("ENG FUEL FLOW PPH:1", "Pounds per hour"),
    ("ENG FUEL FLOW PPH:4", "Pounds per hour"),
    ("ELECTRICAL BATTERY ESTIMATED CAPACITY PCT:3", "Percent"),
    ("TOTAL WEIGHT", "Pounds"),
    ("GENERAL ENG THROTTLE LEVER POSITION:2", "Percent"),
    ("OVERSPEED WARNING", "Bool"),
    ("PROP RPM:2", "Rpm"),
]:
    A(h, 1, n.encode(), u.encode(), 4, 0, 0xFFFFFFFF)
for n in ("ELEVATOR POSITION", "AILERON POSITION"):
    A(h, 2, n.encode(), b"Position", 4, 0, 0xFFFFFFFF)
for i, e in enumerate(
    (
        b"THROTTLE_SET",
        b"PAUSE_ON",
        b"PAUSE_OFF",
        b"FLAPS_UP",
        b"THROTTLE1_SET",
        b"THROTTLE2_SET",
        b"THROTTLE3_SET",
        b"THROTTLE4_SET",
    ),
    1,
):
    M(h, i, e)
ev = lambda i, v=0: T(h, 0, i, v, 1, 16)
c = lambda x, m=1: max(-m, min(m, x))
steps = [
    (float(a), float(t.strip("E")), "E" in t)
    for s in sys.argv[1:]
    for a, ts in [s.split(":")]
    for t in ts.split(",")
]
G(h, 1, 1, 0, 3, 0, 0, 0, 0)
p = C.c_void_p()
n = C.c_uint()
h0 = None
I = 0
last = time.time()
k = 0
t0 = last
since = None
nxt = 0
hist = []
tset = 0
ev(1, 16383)
ev(4)
ev(3)
cap = (
    100  # cap: throttle limit that keeps it at or below 245 kt indicated (red line 250)
)
try:
    while k < len(steps) and time.time() - t0 < 2700:
        if S.SimConnect_GetNextDispatch(h, C.byref(p), C.byref(n)):
            time.sleep(0.002)
            continue
        b = C.string_at(p, n.value)
        i = struct.unpack_from("<I", b, 8)[0]
        if i == 1:
            print("exception", struct.unpack_from("<III", b, 12))
        if i == 3:
            print("sim quit")
            break
        if i != 8:
            continue
        ias, tas, pit, bank, hdg, alt, vs, agl, f1, f4, bat, wt, thr, ov, rpm = (
            struct.unpack_from("<15d", b, 40)
        )
        pit = -pit
        bank = -bank
        now = time.time()
        dt = min(now - last, 0.1)
        last = now
        tgt, want, el = steps[k]
        if h0 is None:
            h0 = hdg
            pt = pit
        lvl = abs(alt - tgt) < 150
        if lvl and since is None:
            since = now
            hist = []
            bat0 = bat
        if not lvl and abs(alt - tgt) > 400:
            since = None
        if now - tset > 1:
            cap = max(20, min(100, cap + c((245 - ias) * 0.3, 2)))
            x = int(min(want if since else 30 if alt > tgt else 100, cap) * 163.83)
            lo = since and el
            for q in (5, 6, 7, 8):
                ev(q, 0 if lo and q in (5, 8) else x)
            tset = now
        vt = (
            max(-1200, min(2500, (tgt - alt) * 4)) if ias > 165 or alt > tgt else 500
        )  # climb no slower than 165 kt
        pt = max(-4, min(12, pt + c((vt - vs) * 0.0015, 1.5) * dt))
        err = pt - pit
        I = c(I + err * dt * 0.03, 0.6)
        e = (h0 - hdg + 180) % 360 - 180
        d = (C.c_double * 2)(c(err * 0.05 + I, 0.6), c((c(e, 15) - bank) * 0.02, 0.4))
        W(h, 2, 0, 0, 0, 16, d)
        if now >= nxt:
            print(
                f"{now-t0:5.0f}s alt {alt:6.0f} ias {ias:4.0f} tas {tas:4.0f} vs {vs:6.0f} pitch {pit:5.1f} bank {bank:4.1f} thr {thr:4.0f} pph {f1+f4:5.0f} batt {bat:6.2f} motor {rpm:5.0f} ovsp {ov:.0f} wt {wt:6.0f}",
                flush=True,
            )
            nxt = now + 10
        if since:
            hist.append((now, tas))
            old = [x for t_, x in hist if t_ < now - 20]
            if (
                now - since > 60
                and old
                and abs(tas - old[-1]) < 0.4
                and abs(vs) < 150
                or now - since > 240
            ):
                print(
                    f"== {tgt:.0f} ft, {"electric only, " if el else ""}{want:.0f}% throttle (set {thr:.0f}): {tas:.0f} KTAS ({ias:.0f} IAS), {f1+f4:.0f} lb/h = {(f1+f4)/6.7:.0f} gph, battery {(bat0-bat)/(now-since)*3600:.1f} %/h, {now-since:.0f}s",
                    flush=True,
                )
                k += 1
                since = now if k < len(steps) and steps[k][0] == tgt else None
                hist = []
                bat0 = bat
        if (
            abs(bank) > 50
            or since
            and ias < 135
            or agl < 1500
            or vs < -4000
            and now - t0 > 40
        ):
            print("upset, stopping")
            break
finally:
    ev(2)
    time.sleep(0.5)
    print("paused")
    S.SimConnect_Close(h)
