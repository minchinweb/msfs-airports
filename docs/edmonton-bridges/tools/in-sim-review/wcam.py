# wcam.py : SimConnect camera API. shot(name, lat, lon, alt_m, tlat, tlon, talt_m, fov) ; background window capture
import ctypes as C
from ctypes import wintypes as W
import struct
import sys
import time

import slew


class CAM(C.Structure):
    _pack_ = 1
    _fields_ = [
        ("p", C.c_double * 3),
        ("pr", C.c_int),
        ("po", C.c_uint),
        ("t", C.c_double * 3),
        ("pbh", C.c_float * 3),
        ("rr", C.c_int),
        ("ro", C.c_uint),
        ("fov", C.c_double),
    ]


S = slew.S
S.SimConnect_CameraAcquire.argtypes = [C.c_void_p, C.c_char_p]
S.SimConnect_CameraSet.argtypes = [C.c_void_p, CAM, C.c_uint]
S.SimConnect_CameraGet.argtypes = [C.c_void_p, C.c_uint]
S.SimConnect_CameraGetStatus.argtypes = [C.c_void_p]


def pump(sec):
    t = time.time()
    o = []
    while time.time() - t < sec:
        if S.SimConnect_GetNextDispatch(slew.h, C.byref(slew.P), C.byref(slew.N)):
            time.sleep(0.01)
            continue
        b = C.string_at(slew.P, slew.N.value)
        i = struct.unpack_from("<I", b, 8)[0]
        if i == 1:
            o.append(("exc",) + struct.unpack_from("<III", b, 12))
        elif i == 42 or i == 43 or i == 41:
            o.append((i, len(b), b[12:]))
    return o


def acquire():
    S.SimConnect_CameraAcquire(slew.h, b"bridge review")
    return pump(1.5)


def look(la, lo, al, tla, tlo, tal, fov=0.8):
    c = CAM()
    c.p[:] = (la, lo, al)
    c.pr = 2
    c.t[:] = (tla, tlo, tal)
    c.rr = 2
    c.fov = fov
    return S.SimConnect_CameraSet(slew.h, c, 1 | 4 | 8)


def hwnd():
    u = C.windll.user32
    r = []

    @C.WINFUNCTYPE(C.c_bool, W.HWND, W.LPARAM)
    def f(h, _):
        b = C.create_unicode_buffer(200)
        u.GetWindowTextW(h, b, 200)
        if b.value.startswith("Microsoft Flight Simulator 2024") and u.IsWindowVisible(
            h
        ):
            r.append((h, b.value))
        return True

    u.EnumWindows(f, 0)
    return r


def grab(h):
    from PIL import ImageGrab

    return ImageGrab.grab(window=h)


if __name__ == "__main__":
    print(acquire())
    print(hwnd())
    print(look(53.5250, -113.5180, 760, 53.5293, -113.5116, 640))
    print(pump(4))
    S.SimConnect_CameraGet(slew.h, 2)
    print(
        [
            (x[0], x[1], [round(v, 4) for v in struct.unpack_from("<3d", x[2])])
            for x in pump(1)
            if x[0] != "exc"
        ]
    )
    im = grab(hwnd()[0][0])
    print(im.size, im.getextrema())
    im.convert("RGB").resize((1280, round(1280 * im.size[1] / im.size[0]))).save(
        "shots/w.jpg"
    )
