# Scripted takeoff and straight climb; pauses the sim at the end.
import ctypes as C
import struct
import time

S = C.WinDLL(r"C:\MSFS 2024 SDK\SimConnect SDK\lib\SimConnect.dll")
h = C.c_void_p()
assert S.SimConnect_Open(C.byref(h), b"es30-to", None, 0, None, 0) == 0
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
    ("PLANE PITCH DEGREES", "Degrees"),
    ("PLANE BANK DEGREES", "Degrees"),
    ("PLANE HEADING DEGREES TRUE", "Degrees"),
    ("PLANE ALT ABOVE GROUND", "Feet"),
    ("VERTICAL SPEED", "Feet per minute"),
    ("SIM ON GROUND", "Bool"),
    ("PROP RPM:1", "Rpm"),
    ("PROP RPM:2", "Rpm"),
    ("PROP RPM:3", "Rpm"),
    ("PROP THRUST:1", "Pounds"),
    ("PROP THRUST:2", "Pounds"),
    ("PROP THRUST:3", "Pounds"),
    ("TURB ENG N1:2", "Percent"),
    ("ELECTRICAL BATTERY ESTIMATED CAPACITY PCT:3", "Percent"),
    ("ROTATION VELOCITY BODY X", "Degrees per second"),
    ("ROTATION VELOCITY BODY Y", "Degrees per second"),
]:
    A(h, 1, n.encode(), u.encode(), 4, 0, 0xFFFFFFFF)
for n in ("ELEVATOR POSITION", "AILERON POSITION", "RUDDER POSITION"):
    A(h, 2, n.encode(), b"Position", 4, 0, 0xFFFFFFFF)
for i, e in enumerate(
    (b"THROTTLE_SET", b"PARKING_BRAKE_SET", b"FLAPS_1", b"GEAR_UP", b"PAUSE_ON"), 1
):
    M(h, i, e)
ev = lambda i, v=0: T(h, 0, i, v, 1, 16)
G(h, 1, 1, 0, 3, 0, 0, 0, 0)
p = C.c_void_p()
n = C.c_uint()
t0 = time.time()
h0 = None
nxt = 0
gear = 0
I = 0
last = t0
ev(3)
ev(1, 16383)
time.sleep(4)
ev(2, 0)
c = lambda x, m=1: max(-m, min(m, x))
while (t := time.time() - t0) < 130:
    if S.SimConnect_GetNextDispatch(h, C.byref(p), C.byref(n)):
        time.sleep(0.002)
        continue
    b = C.string_at(p, n.value)
    i = struct.unpack_from("<I", b, 8)[0]
    if i == 1:
        print("exception", struct.unpack_from("<III", b, 12))
    if i != 8:
        continue
    v = struct.unpack_from("<17d", b, 40)
    ias, pit, bank, hdg, agl, vs, gnd, r1, r2, r3, t1, t2, t3, n1, bat, q, r = v
    now = time.time()
    dt = now - last
    last = now
    if h0 is None:
        h0 = hdg
    e = (h0 - hdg + 180) % 360 - 180
    pit = -pit
    bank = -bank  # now nose-up and right-bank positive
    if ias < 112 and gnd:
        el = 0
    else:
        err = (9 if ias > 125 or gnd else 6) - pit
        I = c(I + err * dt * 0.02, 0.5)
        el = c(err * 0.05 + I, 0.7)
    d = (C.c_double * 3)(
        el,
        c((c(e, 15) - bank) * 0.02, 0.4) if not gnd else 0,
        c(e * 0.06, 0.5) if gnd else 0,
    )
    W(h, 2, 0, 0, 0, 24, d)
    if not gear and agl > 150:
        ev(4)
        gear = 1
    if t >= nxt:
        print(
            f"{t:5.0f}s ias {ias:4.0f} agl {agl:5.0f} vs {vs:6.0f} pitch {pit:5.1f} bank {bank:5.1f} hdg err {e:5.1f} | prop turb {r1:5.0f} motors {r2:5.0f} {r3:5.0f} | thrust turb {t1:5.0f} motors {t2:5.0f} {t3:5.0f} N1 {n1:4.0f} batt {bat:6.2f}",
            flush=True,
        )
        nxt = t + 5
    if agl > 3500:
        break
    if abs(bank) > 50 or (agl > 100 and vs < -2500):
        print("upset, stopping")
        break
ev(5)
time.sleep(0.5)
print("paused")
S.SimConnect_Close(h)
