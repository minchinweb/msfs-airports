# Sets both fuel tanks. usage: fill.py GALLONS_PER_TANK
import ctypes as C
import sys
import time

S = C.WinDLL(r"C:\MSFS 2024 SDK\SimConnect SDK\lib\SimConnect.dll")
h = C.c_void_p()
assert S.SimConnect_Open(C.byref(h), b"es30-fill", None, 0, None, 0) == 0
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
W = S.SimConnect_SetDataOnSimObject
W.argtypes = [C.c_void_p] + [C.c_uint] * 5 + [C.c_void_p]
for t in (1, 2):
    A(h, 1, f"FUELSYSTEM TANK QUANTITY:{t}".encode(), b"Gallons", 4, 0, 0xFFFFFFFF)
g = float(sys.argv[1])
W(h, 1, 0, 0, 0, 16, (C.c_double * 2)(g, g))
time.sleep(1)
S.SimConnect_Close(h)
