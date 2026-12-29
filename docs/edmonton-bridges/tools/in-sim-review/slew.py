# Place the user aircraft / read state. usage: slew.py read | place LAT LON ALT_FT HDG [PITCH] | ev NAME[=v] ... | time H M
import ctypes as C
import struct
import sys
import time

S = C.WinDLL(r"C:\MSFS 2024 SDK\SimConnect SDK\lib\SimConnect.dll")
h = C.c_void_p()
assert (
    S.SimConnect_Open(C.byref(h), b"cyxd-check", None, 0, None, 0) == 0
), "open failed"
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
P = C.c_void_p()
N = C.c_uint()
V = [
    ("PLANE LATITUDE", "Degrees"),
    ("PLANE LONGITUDE", "Degrees"),
    ("PLANE ALTITUDE", "Feet"),
    ("PLANE HEADING DEGREES TRUE", "Degrees"),
    ("PLANE PITCH DEGREES", "Degrees"),
    ("PLANE ALT ABOVE GROUND", "Feet"),
    ("GROUND ALTITUDE", "Meters"),
    ("SIM ON GROUND", "Bool"),
    ("LOCAL TIME", "Hours"),
    ("AIRSPEED INDICATED", "Knots"),
    ("SURFACE TYPE", "Enum"),
    ("ON ANY RUNWAY", "Bool"),
    ("PLANE BANK DEGREES", "Degrees"),
    ("NAV SIGNAL:1", "Number"),
    ("NAV LOCALIZER:1", "Degrees"),
    ("NAV HAS LOCALIZER:1", "Bool"),
    ("NAV HAS GLIDE SLOPE:1", "Bool"),
    ("NAV CDI:1", "Number"),
    ("NAV GSI:1", "Number"),
    ("NAV HAS DME:1", "Bool"),
    ("NAV DME:1", "Nautical miles"),
    ("ADF SIGNAL:1", "Number"),
    ("ADF RADIAL:1", "Degrees"),
    ("NAV ACTIVE FREQUENCY:1", "MHz"),
    ("ADF ACTIVE FREQUENCY:1", "KHz"),
]
for n, u in V:
    A(h, 1, n.encode(), u.encode(), 4, 0, 0xFFFFFFFF)


def read(tmo=8):
    G(h, 1, 1, 0, 1, 0, 0, 0, 0)
    t = time.time()
    while time.time() - t < tmo:
        if S.SimConnect_GetNextDispatch(h, C.byref(P), C.byref(N)):
            time.sleep(0.01)
            continue
        b = C.string_at(P, N.value)
        i = struct.unpack_from("<I", b, 8)[0]
        if i == 1:
            print("exception", struct.unpack_from("<III", b, 12))
        if i == 8:
            return dict(
                zip([x[0] for x in V], struct.unpack_from("<%dd" % len(V), b, 40))
            )


def ev(n, v=0):
    ev.i += 1
    M(h, ev.i, n.encode())
    T(h, 0, ev.i, int(v) & 0xFFFFFFFF, 1, 16)
    time.sleep(0.1)


ev.i = 100


def place(lat, lon, alt, hdg, pitch=0):
    if not place.d:
        for n, u in (
            ("PLANE LATITUDE", "Degrees"),
            ("PLANE LONGITUDE", "Degrees"),
            ("PLANE ALTITUDE", "Feet"),
            ("PLANE PITCH DEGREES", "Degrees"),
            ("PLANE BANK DEGREES", "Degrees"),
            ("PLANE HEADING DEGREES TRUE", "Degrees"),
        ):
            A(h, 2, n.encode(), u.encode(), 4, 0, 0xFFFFFFFF)
        place.d = 1
    W(h, 2, 0, 0, 0, 48, (C.c_double * 6)(lat, lon, alt, -pitch, 0, hdg))


place.d = 0


def show(r):
    print(
        "no data"
        if not r
        else "  ".join(
            (
                f"{k.lower()}={v:.6f}"
                if "TITUDE" in k and k != "PLANE ALTITUDE"
                else f"{k.lower()}={v:.2f}"
            )
            for k, v in r.items()
        )
    )


if __name__ == "__main__":
    a = sys.argv[1:]
    if a[0] == "place":
        place(*map(float, a[1:]))
        time.sleep(1)
        show(read())
    elif a[0] == "ev":
        for e in a[1:]:
            k, _, v = e.partition("=")
            ev(k, v or 0)
        time.sleep(0.3)
        show(read())
    elif a[0] == "time":
        ev("ZULU_HOURS_SET", int(a[1]))
        ev("ZULU_MINUTES_SET", int(a[2]))
        show(read())
    else:
        show(read())
    time.sleep(0.2)
    S.SimConnect_Close(h)
