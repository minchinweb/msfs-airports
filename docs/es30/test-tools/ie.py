# Cockpit input events. usage: ie.py list [filter] | ie.py NAME=value ... | wait=sec
import ctypes as C
import struct
import sys
import time

S = C.WinDLL(r"C:\MSFS 2024 SDK\SimConnect SDK\lib\SimConnect.dll")
h = C.c_void_p()
assert S.SimConnect_Open(C.byref(h), b"es30-ie", None, 0, None, 0) == 0
S.SimConnect_EnumerateInputEvents.argtypes = [C.c_void_p, C.c_uint]
S.SimConnect_SetInputEvent.argtypes = [C.c_void_p, C.c_uint64, C.c_uint, C.c_void_p]
S.SimConnect_EnumerateInputEvents(h, 1)
p = C.c_void_p()
n = C.c_uint()
ev = {}
t = time.time()
while time.time() - t < 3:
    if S.SimConnect_GetNextDispatch(h, C.byref(p), C.byref(n)):
        time.sleep(0.01)
        continue
    b = C.string_at(p, n.value)
    i = struct.unpack_from("<I", b, 8)[0]
    if i == 1:
        print("exception", struct.unpack_from("<III", b, 12))
    if n.value > 400 and i != 2:
        cnt = struct.unpack_from("<I", b, 16)[0]
        sz = (n.value - 28) // max(cnt, 1)
        for k in range(cnt):
            o = 28 + k * sz
            ev[b[o : o + 64].split(b"\0")[0].decode("latin1")] = struct.unpack_from(
                "<Q", b, o + 64
            )[0]
if sys.argv[1] == "list":
    f = sys.argv[2].upper() if len(sys.argv) > 2 else ""
    print(len(ev), "events")
    print(*sorted(k for k in ev if f in k.upper()), sep="\n")
else:
    for a in sys.argv[1:]:
        k, v = a.rsplit("=", 1)
        if k == "wait":
            time.sleep(float(v))
            continue
        d = C.c_double(float(v))
        print(
            k, v, hex(S.SimConnect_SetInputEvent(h, ev[k], 8, C.byref(d)) & 0xFFFFFFFF)
        )
        time.sleep(0.1)
time.sleep(0.5)
S.SimConnect_Close(h)
