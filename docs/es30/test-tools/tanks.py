import ctypes as C
import struct
import time

S = C.WinDLL(r"C:\MSFS 2024 SDK\SimConnect SDK\lib\SimConnect.dll")
h = C.c_void_p()
assert S.SimConnect_Open(C.byref(h), b"es30-tanks", None, 0, None, 0) == 0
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
V = [
    ("FUELSYSTEM TANK CAPACITY:1", "Gallons"),
    ("FUELSYSTEM TANK CAPACITY:2", "Gallons"),
    ("FUELSYSTEM TANK CAPACITY:3", "Gallons"),
    ("FUEL TOTAL CAPACITY", "Gallons"),
    ("FUEL TOTAL QUANTITY", "Gallons"),
    ("ELECTRICAL BATTERY LOAD:3", "Amperes"),
    ("ELECTRICAL BATTERY ESTIMATED CAPACITY PCT:3", "Percent"),
    ("TOTAL WEIGHT", "Pounds"),
    ("MAX GROSS WEIGHT", "Pounds"),
]
A(h, 1, b"TITLE", None, 9, 0, 0xFFFFFFFF)
for n, u in V:
    A(h, 1, n.encode(), u.encode(), 4, 0, 0xFFFFFFFF)
G(h, 1, 1, 0, 1, 0, 0, 0, 0)
p = C.c_void_p()
n = C.c_uint()
t = time.time()
while time.time() - t < 5:
    if S.SimConnect_GetNextDispatch(h, C.byref(p), C.byref(n)):
        time.sleep(0.01)
        continue
    b = C.string_at(p, n.value)
    i = struct.unpack_from("<I", b, 8)[0]
    if i == 1:
        print("exception", struct.unpack_from("<III", b, 12))
    if i == 8:
        print("title:", b[40:296].split(b"\0")[0].decode())
        [
            print(f"{k[0]:48s}{x:10.2f}")
            for k, x in zip(V, struct.unpack_from(f"<{len(V)}d", b, 296))
        ]
        break
