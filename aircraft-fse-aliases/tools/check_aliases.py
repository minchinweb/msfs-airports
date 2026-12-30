"""Check the aliases in a running sim, through SimConnect.

First lists which alias titles the sim knows (works from the menus). Then, with
a flight loaded, spawns each alias near the user's plane, compares its tanks,
as the FSEconomy client reads them, with FSEconomy's, and removes it again.

    python tools/check_aliases.py [--list] [title ...]
"""

import ctypes as C
from pathlib import Path
import re
import struct
import sys
import time

sys.path.insert(0, str(Path(__file__).parent))

DLL = r"C:\MSFS 2024 SDK\SimConnect SDK\lib\SimConnect.dll"
SLOT_VARS = {
    "Ext1": "EXTERNAL1", "LTip": "LEFT TIP", "LAux": "LEFT AUX",
    "LMain": "LEFT MAIN", "Center1": "CENTER", "Center2": "CENTER2",
    "Center3": "CENTER3", "RMain": "RIGHT MAIN", "RAux": "RIGHT AUX",
    "RTip": "RIGHT TIP", "Ext2": "EXTERNAL2",
}  # fmt: skip
WEIGHTS = ("EMPTY WEIGHT", "MAX GROSS WEIGHT", "TOTAL WEIGHT")
SYS = [f"FUELSYSTEM TANK CAPACITY:{i}" for i in range(1, 7)]
VARS = (
    [(f"FUEL TANK {v} CAPACITY", "gallons") for v in SLOT_VARS.values()]
    + [("FUEL TOTAL CAPACITY", "gallons")]
    + [(v, "gallons") for v in SYS]
    + [(v, "pounds") for v in WEIGHTS]
)
AIRCRAFT, HELICOPTER = 2, 3


class InitPos(C.Structure):
    _pack_ = 1
    _fields_ = [(n, C.c_double) for n in ("lat", "lon", "alt", "p", "b", "h")] + [
        ("ground", C.c_uint),
        ("speed", C.c_uint),
    ]


class Sim:
    def __init__(self):
        self.S = C.WinDLL(DLL)
        self.h = C.c_void_p()
        if self.S.SimConnect_Open(C.byref(self.h), b"fse-check", None, 0, None, 0):
            raise SystemExit("The sim isn't running.")
        self.S.SimConnect_AddToDataDefinition.argtypes = [
            C.c_void_p, C.c_uint, C.c_char_p, C.c_char_p, C.c_uint, C.c_float, C.c_uint
        ]  # fmt: skip
        self.S.SimConnect_AICreateNonATCAircraft_EX1.argtypes = [
            C.c_void_p, C.c_char_p, C.c_char_p, C.c_char_p, InitPos, C.c_uint
        ]  # fmt: skip
        self.define(1, VARS, title=True)
        self.define(2, [("PLANE LATITUDE", "degrees"), ("PLANE LONGITUDE", "degrees"),
                        ("PLANE ALTITUDE", "feet")])  # fmt: skip
        self.req = 100

    def define(self, i, names, title=False):
        add = self.S.SimConnect_AddToDataDefinition
        if title:
            add(self.h, i, b"TITLE", None, 9, 0, 0xFFFFFFFF)  # STRING256
        for n, u in names:
            add(self.h, i, n.encode(), u.encode(), 4, 0, 0xFFFFFFFF)

    def messages(self, seconds):
        p, n, end = C.c_void_p(), C.c_uint(), time.time() + seconds
        while time.time() < end:
            if self.S.SimConnect_GetNextDispatch(self.h, C.byref(p), C.byref(n)):
                time.sleep(0.02)
                continue
            b = C.string_at(p, n.value)
            yield struct.unpack_from("<I", b, 8)[0], b

    def titles(self):
        out = set()
        for kind in (AIRCRAFT, HELICOPTER):
            self.S.SimConnect_EnumerateSimObjectsAndLiveries(self.h, 10 + kind, kind)
            for mid, b in self.messages(20):
                if mid != 38:
                    continue
                req, count, entry, total = struct.unpack_from("<4I", b, 12)
                if req != 10 + kind:
                    continue
                for i in range(count):
                    out.add(b[28 + 512 * i :][:256].split(b"\0")[0].decode())
                if entry + 1 >= total:
                    break
        return out

    def data(self, definition, obj, count, title, seconds=5):
        self.req += 1
        self.S.SimConnect_RequestDataOnSimObject(
            self.h, self.req, definition, obj, 1, 0, 0, 0, 0
        )
        for mid, b in self.messages(seconds):
            if mid == 8 and struct.unpack_from("<I", b, 12)[0] == self.req:
                name, off = "", 40
                if title:
                    name, off = b[40:296].split(b"\0")[0].decode(), 296
                return name, struct.unpack_from(f"<{count}d", b, off)
        return None

    def spawn(self, title, pos):
        self.req += 1
        self.S.SimConnect_AICreateNonATCAircraft_EX1(
            self.h, title.encode(), b"", b"FSECHK", pos, self.req
        )
        for mid, b in self.messages(90):
            if mid == 1:
                return None, struct.unpack_from("<III", b, 12)
            if mid == 12 and struct.unpack_from("<I", b, 12)[0] == self.req:
                return struct.unpack_from("<I", b, 16)[0], None
        return None, "timed out"

    def remove(self, obj):
        self.req += 1
        self.S.SimConnect_AIRemoveObject(self.h, obj, self.req)


def specs():
    """The alias table, read from the generator's text (it needs Pillow)."""
    src = (Path(__file__).parent / "gen_aliases.py").read_text(encoding="utf-8")
    block = re.search(r"^ALIASES = \[(.*?)^\]", src, re.S | re.M)[1]
    rows = re.findall(r'\("(\w+)", "(\w+)", "([^"]+)",\s*"([^"]+)"\)', block)
    text = (Path(__file__).parents[2] / "docs/fse/aircraft-configs.xml").read_text(
        encoding="cp1252", errors="replace"
    )
    for preset, folder, model, title in rows:
        b = re.search(rf"<MakeModel>{re.escape(model)}</MakeModel>.*?</AircraftConfig>",
                      text, re.S)[0]  # fmt: skip
        tanks = {s: float(re.search(rf"<{s}>(.*?)</{s}>", b)[1]) for s in SLOT_VARS}
        yield preset, model, title, tanks


def main():
    only = [a for a in sys.argv[1:] if a != "--list"]
    todo = [s for s in specs() if not only or s[2] in only]
    sim = Sim()
    known = sim.titles()
    missing = [s[2] for s in todo if s[2] not in known]
    print(f"{len(known)} titles in the sim; {len(todo) - len(missing)} of "
          f"{len(todo)} aliases listed; missing: {missing}")  # fmt: skip
    if "--list" in sys.argv:
        return
    here = sim.data(2, 0, 3, False)
    if not here:
        raise SystemExit("No flight loaded.")
    lat, lon, alt = here[1]
    bad = 0
    for preset, model, title, want in todo:
        obj, err = sim.spawn(title, InitPos(lat + 0.002, lon, alt, 0, 0, 0, 1, 0))
        if obj is None:
            print(f"FAIL {title}: not created ({err})")
            bad += 1
            continue
        time.sleep(3)
        got = sim.data(1, obj, len(VARS), True, 15)
        sim.remove(obj)
        if not got:
            print(f"FAIL {title}: no data")
            bad += 1
            continue
        name, v = got
        n = len(SLOT_VARS)
        slots = {s: x for s, x in zip(SLOT_VARS, v) if x > 0.05}
        wanted = {s: x for s, x in want.items() if x}
        # The C172 and Caravan keep a small reservoir tank FSE doesn't know about.
        extra = {s: x for s, x in slots.items() if s not in wanted}
        same = name == title and wanted.keys() <= slots.keys()
        same = (
            same
            and all(x < 5 for x in extra.values())
            and all(abs(slots[s] - wanted[s]) < 0.1 for s in wanted)
        )
        tanks = [round(x, 1) for x in v[n + 1 : n + 7] if x > 0.05]
        bad += not same
        print(f"{'ok  ' if same else 'DIFF'} {title}: slots "
              f"{ {s: round(x, 1) for s, x in slots.items()} } want {wanted} | "
              f"tanks {tanks} total {v[n]:.1f} | empty {v[-3]:.0f} max {v[-2]:.0f}"
              + (f" | extra {sorted(extra)}" if extra else "")
              + ("" if name == title else f" | title is {name!r}"))  # fmt: skip
    print(f"{len(todo) - bad} of {len(todo)} match")


if __name__ == "__main__":
    main()
