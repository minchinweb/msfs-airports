# Master-switch test with the safety covers opened first. usage: seq2.py <csv being written>
import os
import re
import sys

d = os.path.dirname(os.path.abspath(__file__))
s = open(os.path.join(d, "seq.py")).read()
exec(
    compile(
        s[: s.index('show("idle")')].replace(
            "__file__", repr(os.path.join(d, "seq.py"))
        ),
        "seq",
        "exec",
    )
)
show("idle")
run(
    "ie.py",
    "COMMON_ENGINE_2_MASTER_COVER=1",
    "COMMON_ENGINE_3_MASTER_COVER=1",
    "wait=1",
    "ENGINE_2_MASTER=0",
    "wait=2",
)
show("master 2 off +2s")
run("ie.py", "wait=16")
show("master 2 off +20s")
run("ie.py", "ENGINE_2_MASTER=1", "wait=2")
show("master 2 on +2s")
run("ie.py", "wait=14")
show("master 2 on +18s")
run("ie.py", "ENGINE_3_MASTER=0", "wait=5")
show("master 3 off +5s")
run(
    "ie.py",
    "COMMON_ENGINE_3_MASTER_COVER=0",
    "COMMON_ENGINE_2_MASTER_COVER=0",
    "wait=6",
)
show("covers closed +6s")
