# Test: does ELECTRICAL_CIRCUIT_POWER_SETTING_SET change heavy-battery drain? Restores 100% at the end.
import ctypes as C
import struct
import time

S = C.WinDLL(r"C:\MSFS 2024 SDK\SimConnect SDK\lib\SimConnect.dll")
h = C.c_void_p()
assert S.SimConnect_Open(C.byref(h), b"es30-circ", None, 0, None, 0) == 0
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
M = S.SimConnect_MapClientEventToSimEvent
M.argtypes = [C.c_void_p, C.c_uint, C.c_char_p]
T = S.SimConnect_TransmitClientEvent_EX1
T.argtypes = [C.c_void_p] + [C.c_uint] * 9
for n, u in [
    ("ELECTRICAL BATTERY ESTIMATED CAPACITY PCT:3", "Percent"),
    ("ELECTRICAL BATTERY LOAD:3", "Amperes"),
    ("CIRCUIT ON:1", "Bool"),
    ("SIM ON GROUND", "Bool"),
]:
    A(h, 1, n.encode(), u.encode(), 4, 0, 0xFFFFFFFF)
M(h, 1, b"ELECTRICAL_CIRCUIT_POWER_SETTING_SET")
G(h, 1, 1, 0, 4, 0, 0, 0, 0)
p = C.c_void_p()
n = C.c_uint()
t0 = time.time()
ph = -1
st = None
seq = [100, 0, 30, 100]
while (t := time.time() - t0) < 48:
    k = int(t // 12)
    if k != ph:
        ph = k
        st = None
        for c in (1, 2):
            T(h, 0, 1, 1, 16, c, seq[k], 0, 0, 0)
    if S.SimConnect_GetNextDispatch(h, C.byref(p), C.byref(n)):
        time.sleep(0.01)
        continue
    b = C.string_at(p, n.value)
    i = struct.unpack_from("<I", b, 8)[0]
    if i == 1:
        print("exception", struct.unpack_from("<III", b, 12))
    if i == 8:
        v = struct.unpack_from("<4d", b, 40)
        if t % 12 > 2 and st is None:
            st = (t, v[0])
        if t % 12 > 10.8 and st:
            print(
                f"setting {seq[k]:3d}%  drain {(st[1]-v[0])/(t-st[0])*60:5.2f} %/min  load {v[1]:8.1f} A  circuit {v[2]:.0f} ground {v[3]:.0f}"
            )
            st = (1e9, 0) if False else None
            time.sleep(1.3)
S.SimConnect_Close(h)
