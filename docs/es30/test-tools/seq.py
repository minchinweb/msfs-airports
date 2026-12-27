# Same control sequence for either aircraft. Prints the state at the end of each step. usage: seq.py <eslog csv being written>
import csv
import os
import subprocess
import sys
import time

d = os.path.dirname(os.path.abspath(__file__))
log = sys.argv[1]
run = lambda s, *a: subprocess.run(
    [sys.executable, "-I", os.path.join(d, s), *a], stdout=subprocess.DEVNULL
)


def show(name):
    R = list(csv.DictReader(open(log)))
    R = [r for r in R if None not in r.values()]
    b = R[-2]
    a = R[-14]
    f = lambda r, k: float(r[k])
    K = "ELECTRICAL BATTERY ESTIMATED CAPACITY PCT:3"
    dt = f(b, "t") - f(a, "t")
    g = lambda k, w=6: " ".join(f"{f(b,k+':'+str(i)):{w}.0f}" for i in (1, 2, 3, 4))
    print(
        f"{name:18s} thr {f(b,'GENERAL ENG THROTTLE LEVER POSITION:2'):5.0f} N1 {g('TURB ENG N1',4)} prop {g('PROP RPM')} thrust {g('PROP THRUST')} sw {b['CIRCUIT SWITCH ON:1'][:1]}{b['CIRCUIT SWITCH ON:2'][:1]} on {b['CIRCUIT ON:1'][:1]}{b['CIRCUIT ON:2'][:1]} drain {(f(a,K)-f(b,K))/dt*60:5.2f}",
        flush=True,
    )


show("idle")
run("ie.py", "ENGINE_2_MASTER=0", "wait=14")
show("master 2 off")
run("ie.py", "ENGINE_2_MASTER=1", "wait=14")
show("master 2 on again")
run("ie.py", "ENGINE_3_MASTER=0", "wait=8")
show("master 3 off")
run("ie.py", "ENGINE_3_MASTER=1", "wait=8")
show("master 3 on again")
run("esctl.py", "THROTTLE_SET=-16383", "wait=8")
show("full reverse")
run("esctl.py", "THROTTLE_SET=16383", "wait=8")
show("full throttle")
run("esctl.py", "THROTTLE_SET=0", "wait=1")
show("idle again")
