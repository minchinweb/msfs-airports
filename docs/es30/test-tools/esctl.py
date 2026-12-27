# Send SimConnect events in order. usage: esctl.py EVENT=value ... | wait=sec | L:NAME=value
import ctypes as C
import sys
import time

S = C.WinDLL(r"C:\MSFS 2024 SDK\SimConnect SDK\lib\SimConnect.dll")
h = C.c_void_p()
r = S.SimConnect_Open(C.byref(h), b"es30-ctl", None, 0, None, 0)
if r:
    sys.exit("open failed")
S.SimConnect_MapClientEventToSimEvent.argtypes = [C.c_void_p, C.c_uint, C.c_char_p]
S.SimConnect_TransmitClientEvent.argtypes = [C.c_void_p] + [C.c_uint] * 5
S.SimConnect_AddToDataDefinition.argtypes = [
    C.c_void_p,
    C.c_uint,
    C.c_char_p,
    C.c_char_p,
    C.c_uint,
    C.c_float,
    C.c_uint,
]
S.SimConnect_SetDataOnSimObject.argtypes = [
    C.c_void_p,
    C.c_uint,
    C.c_uint,
    C.c_uint,
    C.c_uint,
    C.c_uint,
    C.c_void_p,
]
for i, a in enumerate(sys.argv[1:], 1):
    k, v = a.rsplit("=", 1)
    if k == "wait":
        time.sleep(float(v))
        continue
    if k.startswith("L:"):
        S.SimConnect_AddToDataDefinition(h, i, k.encode(), b"Number", 4, 0, 0xFFFFFFFF)
        d = C.c_double(float(v))
        rc = S.SimConnect_SetDataOnSimObject(h, i, 0, 0, 0, 8, C.byref(d))
    else:
        S.SimConnect_MapClientEventToSimEvent(h, i, k.encode())
        rc = S.SimConnect_TransmitClientEvent(h, 0, i, int(v) & 0xFFFFFFFF, 1, 16)
    print(k, v, "rc", hex(rc & 0xFFFFFFFF))
    time.sleep(0.1)
time.sleep(0.5)
S.SimConnect_Close(h)
