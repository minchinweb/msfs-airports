# fl.py save|load PATH(no ext) : flight file through SimConnect; prints exceptions for a few seconds
import ctypes as C
import struct
import sys
import time

import slew

p = sys.argv[2].encode()
if sys.argv[1] == "save":
    f = slew.S.SimConnect_FlightSave
    f.argtypes = [C.c_void_p, C.c_char_p, C.c_char_p, C.c_char_p, C.c_uint]
    print(f(slew.h, p, b"bridge review", b"bridge review", 0))
else:
    f = slew.S.SimConnect_FlightLoad
    f.argtypes = [C.c_void_p, C.c_char_p]
    print(f(slew.h, p))
t = time.time()
while time.time() - t < float(sys.argv[3] if len(sys.argv) > 3 else 6):
    if slew.S.SimConnect_GetNextDispatch(slew.h, C.byref(slew.P), C.byref(slew.N)):
        time.sleep(0.02)
        continue
    b = C.string_at(slew.P, slew.N.value)
    i = struct.unpack_from("<I", b, 8)[0]
    print("id", i, struct.unpack_from("<III", b, 12) if i == 1 else "")
