"""Load each alias as the user's plane, with full FSEconomy fuel.

Loads each alias on CYEG runway 02, fills the tanks, puts 190 lb of pilot
aboard, checks that an engine runs and compares the weight with the maximum.
A flight must be loaded already. The quantity leaves out unusable fuel.

It doesn't fly: a flight file loaded through SimConnect left the plane fixed in
place (2026-12-30), so takeoffs have to be tried by hand.

    python tools/load_test.py [title ...]
"""

import ctypes as C
from pathlib import Path
import re
import struct
import sys
import tempfile
import time

sys.path.insert(0, str(Path(__file__).parent))

from check_aliases import SLOT_VARS, Sim, specs

# A minimal flight file doesn't load, so start from the bridge review's.
BASE = (
    Path(__file__).parents[2] / "docs/edmonton-bridges/tools/in-sim-review/edmonton.FLT"
)
RUNWAY = {
    "Latitude": "N53\xb0 18' 32.49\"", "Longitude": "W113\xb0 35' 45.69\"",
    "Altitude": "+002310.00", "Pitch": "0", "Bank": "0", "Heading": "34.93",
    "XVelBodyAxis": "0", "YVelBodyAxis": "0", "ZVelBodyAxis": "0",
    "SimOnGround": "True",
}  # fmt: skip
STATE = [
    ("GENERAL ENG COMBUSTION:1", "bool"), ("PAYLOAD STATION COUNT", "number"),
    ("TOTAL WEIGHT", "pounds"), ("MAX GROSS WEIGHT", "pounds"),
    ("FUEL TOTAL QUANTITY", "gallons"),
]  # fmt: skip
EVENTS = ("ENGINE_AUTO_START", "PAUSE_OFF")


class Test(Sim):
    def __init__(self):
        super().__init__()
        S = self.S
        S.SimConnect_SetDataOnSimObject.argtypes = (
            [C.c_void_p] + [C.c_uint] * 5 + [C.c_void_p]
        )
        self.define(3, STATE, title=True)
        for i, e in enumerate(EVENTS):
            S.SimConnect_MapClientEventToSimEvent(self.h, i + 1, e.encode())

    def event(self, name, value=0):
        i = EVENTS.index(name) + 1
        self.S.SimConnect_TransmitClientEvent(self.h, 0, i, value, 1, 16)

    def put(self, definition, values):
        d = (C.c_double * len(values))(*values)
        self.S.SimConnect_SetDataOnSimObject(
            self.h, definition, 0, 0, 0, C.sizeof(d), d
        )

    def state(self, seconds=5):
        return self.data(3, 0, len(STATE), True, seconds)

    def load(self, title):
        p = Path(tempfile.gettempdir()) / "fse_load"
        text = BASE.read_bytes().decode("cp1252", "replace")
        text = re.sub(r"(?m)^Sim=[^\r\n]*", lambda _: f"Sim={title}", text, count=1)
        head, sep, tail = text.partition("[SimVars.0]")
        block, sep2, rest = tail.partition("[Avionics.0]")
        for k, v in RUNWAY.items():
            block = re.sub(rf"(?m)^{k}=[^\r\n]*", lambda _: f"{k}={v}", block)
        text = head + sep + block + sep2 + rest
        p.with_suffix(".FLT").write_bytes(text.encode("cp1252", "replace"))
        self.S.SimConnect_FlightLoad(self.h, str(p).encode())
        end = time.time() + 150
        while time.time() < end:
            time.sleep(3)
            s = self.state(3)
            if s and s[0] == title and s[1][3] > 100:
                time.sleep(12)
                return self.state()
        return None

    def run(self, title, tanks, n):
        s = self.load(title)
        if not s:
            return "FAIL: did not load as the user's plane"
        self.event("PAUSE_OFF")
        slots = {k: v for k, v in tanks.items() if v}
        d = 100 + 2 * n
        self.define(
            d, [(f"FUEL TANK {SLOT_VARS[k]} QUANTITY", "gallons") for k in slots]
        )
        self.put(d, list(slots.values()))
        stations = int(s[1][1])
        if stations:
            self.define(d + 1, [(f"PAYLOAD STATION WEIGHT:{i + 1}", "pounds")
                                for i in range(stations)])  # fmt: skip
            self.put(d + 1, [190.0] + [0.0] * (stations - 1))
        time.sleep(2)
        if not self.state()[1][0]:
            self.event("ENGINE_AUTO_START")
            for _ in range(30):
                time.sleep(3)
                if self.state()[1][0]:
                    break
            time.sleep(10)
        v = self.state()[1]
        head = (f"{v[2]:.0f} of {v[3]:.0f} lb, {v[4]:.0f} of "
                f"{sum(slots.values()):.0f} gal")  # fmt: skip
        if not v[0]:
            return f"FAIL: engine not running ({head})"
        verdict = "ok" if v[2] <= v[3] else "FAIL: overweight"
        return f"{verdict}: {head}, engine running"


def main():
    todo = list(specs())
    if sys.argv[1:]:
        todo = [s for s in todo if s[2] in sys.argv[1:]]
    sim = Test()
    for n, (_, _, title, tanks) in enumerate(todo):
        print(f"{title}: {sim.run(title, tanks, n)}", flush=True)


if __name__ == "__main__":
    main()
