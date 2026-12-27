# Read-only ES-30 logger: samples simvars ~4x/s to CSV and prints state changes.
# usage: python -I eslog.py <out.csv> <seconds>
import csv
import ctypes as C
import struct
import sys
import time

out, secs = sys.argv[1], float(sys.argv[2])
S = C.WinDLL(r"C:\MSFS 2024 SDK\SimConnect SDK\lib\SimConnect.dll")
h = C.c_void_p()
r = S.SimConnect_Open(C.byref(h), b"es30-log", None, 0, None, 0)
if r:
    sys.exit("open failed %#x" % (r & 0xFFFFFFFF))

V = [
    ("SIM ON GROUND", "Bool"),
    ("BRAKE PARKING POSITION", "Bool"),
    ("AIRSPEED INDICATED", "Knots"),
    ("L:XMLVAR_ES30_ELECTRICAL_ENGINE_MASTER_2", "Number"),
    ("L:XMLVAR_ES30_ELECTRICAL_ENGINE_MASTER_3", "Number"),
    ("CIRCUIT ON:1", "Bool"),
    ("CIRCUIT ON:2", "Bool"),
    ("CIRCUIT SWITCH ON:1", "Bool"),
    ("CIRCUIT SWITCH ON:2", "Bool"),
    ("THROTTLE LOWER LIMIT", "Percent"),
]
for b in range(1, 9):
    V += [
        (f"ELECTRICAL BATTERY VOLTAGE:{b}", "Volts"),
        (f"ELECTRICAL BATTERY ESTIMATED CAPACITY PCT:{b}", "Percent"),
        (f"ELECTRICAL MASTER BATTERY:{b}", "Bool"),
    ]
for e in range(1, 5):
    V += [
        (f"GENERAL ENG RPM:{e}", "Rpm"),
        (f"PROP RPM:{e}", "Rpm"),
        (f"GENERAL ENG THROTTLE LEVER POSITION:{e}", "Percent"),
        (f"GENERAL ENG COMBUSTION:{e}", "Bool"),
        (f"TURB ENG N1:{e}", "Percent"),
        (f"TURB ENG N2:{e}", "Percent"),
        (f"GENERAL ENG FUEL VALVE:{e}", "Bool"),
        (f"TURB ENG FUEL FLOW PPH:{e}", "Pounds per hour"),
        (f"PROP THRUST:{e}", "Pounds"),
    ]
V += [("FUEL TOTAL CAPACITY", "Gallons"), ("FUEL TOTAL QUANTITY", "Gallons")]

add = S.SimConnect_AddToDataDefinition
add.argtypes = [
    C.c_void_p,
    C.c_uint,
    C.c_char_p,
    C.c_char_p,
    C.c_uint,
    C.c_float,
    C.c_uint,
]
add(h, 1, b"TITLE", None, 9, 0, 0xFFFFFFFF)
for n, u in V:
    add(h, 1, n.encode(), u.encode(), 4, 0, 0xFFFFFFFF)
req = S.SimConnect_RequestDataOnSimObject
req.argtypes = [C.c_void_p] + [C.c_uint] * 8

names = [n for n, _ in V]
watch = [
    i
    for i, n in enumerate(names)
    if n.split(":")[0]
    in (
        "L",
        "CIRCUIT ON",
        "CIRCUIT SWITCH ON",
        "GENERAL ENG COMBUSTION",
        "GENERAL ENG FUEL VALVE",
        "ELECTRICAL MASTER BATTERY",
        "BRAKE PARKING POSITION",
        "SIM ON GROUND",
    )
]
prop = [names.index(f"PROP RPM:{e}") for e in range(1, 5)]
thr = [names.index(f"GENERAL ENG THROTTLE LEVER POSITION:{e}") for e in range(1, 5)]
p, n = C.c_void_p(), C.c_uint()
t0 = time.time()
nextreq, nextprint, last, title = 0, 0, None, None
with open(out, "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["t", "title"] + names)
    while time.time() - t0 < secs:
        now = time.time()
        if now >= nextreq:
            req(h, 1, 1, 0, 1, 0, 0, 0, 0)
            nextreq = now + 0.25
        if S.SimConnect_GetNextDispatch(h, C.byref(p), C.byref(n)) != 0:
            time.sleep(0.02)
            continue
        b = C.string_at(p, n.value)
        kind = struct.unpack_from("<I", b, 8)[0]
        if kind == 1:
            ex, sid, idx = struct.unpack_from("<III", b, 12)
            print(f"simconnect exception {ex} send {sid} index {idx}")
        if kind == 3:
            print("sim quit")
            break
        if kind != 8:
            continue
        d = b[40:]
        if len(d) < 256 + 8 * len(V):
            print("short reply", len(d))
            break
        tt = d[:256].split(b"\0")[0].decode(errors="replace")
        v = struct.unpack_from(f"<{len(V)}d", d, 256)
        t = now - t0
        f.flush()
        w.writerow([round(t, 2), tt] + [round(x, 4) for x in v])
        if tt != title:
            print(f"{t:6.1f} TITLE {tt}")
            title = tt
        if last:
            for i in watch:
                if v[i] != last[i]:
                    print(f"{t:6.1f} {names[i]}: {last[i]:g} -> {v[i]:g}")
        last = v
        if now >= nextprint:
            print(
                f"{t:6.1f} prop rpm",
                [round(v[i]) for i in prop],
                "throttle",
                [round(v[i], 1) for i in thr],
                flush=True,
            )
            nextprint = now + 5
S.SimConnect_Close(h)
