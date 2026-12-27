# Stand-in motor driver: writes N1 for engines 2/3 from the throttle, prints prop rpm. Not a fix, just a test.
import ctypes as C
import struct
import time

S = C.WinDLL(r"C:\MSFS 2024 SDK\SimConnect SDK\lib\SimConnect.dll")
h = C.c_void_p()
assert S.SimConnect_Open(C.byref(h), b"es30-drive", None, 0, None, 0) == 0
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
    ("GENERAL ENG THROTTLE LEVER POSITION:2", "Percent"),
    ("PROP RPM:2", "Rpm"),
    ("PROP RPM:3", "Rpm"),
    ("TURB ENG N1:2", "Percent"),
    ("PROP RPM:1", "Rpm"),
]:
    A(h, 1, n.encode(), u.encode(), 4, 0, 0xFFFFFFFF)
for e in (2, 3):
    A(h, 2, f"TURB ENG CORRECTED N1:{e}".encode(), b"Percent", 4, 0, 0xFFFFFFFF)
M(h, 1, b"THROTTLE_SET")
G(h, 1, 1, 0, 3, 0, 0, 0, 0)  # every sim frame
p = C.c_void_p()
n = C.c_uint()
t0 = time.time()
nxt = 0
ph = -1
while (t := time.time() - t0) < 50:
    k = 0 if t < 20 else 1 if t < 35 else 2 if t < 43 else 3
    if k != ph:
        ph = k
        print(
            [
                "-- driving, idle",
                "-- driving, 40%",
                "-- driving, idle",
                "-- driver off",
            ][k]
        )
        T(h, 0, 1, [0, 6500, 0, 0][k], 1, 16)
    if S.SimConnect_GetNextDispatch(h, C.byref(p), C.byref(n)):
        time.sleep(0.002)
        continue
    b = C.string_at(p, n.value)
    i = struct.unpack_from("<I", b, 8)[0]
    if i == 1:
        print("exception", struct.unpack_from("<III", b, 12))
    if i == 8:
        thr, r2, r3, n1, r1 = struct.unpack_from("<5d", b, 40)
        if k < 3:
            v = 55.8 + thr * 0.4
            d = (C.c_double * 2)(v, v)
            W(h, 2, 0, 0, 0, 16, d)
        if t >= nxt:
            print(
                f"{t:5.1f} thr {thr:4.0f} N1:2 {n1:5.1f} prop2 {r2:6.0f} prop3 {r3:6.0f} turbine1 {r1:6.0f}"
            )
            nxt = t + 2.5
S.SimConnect_Close(h)
