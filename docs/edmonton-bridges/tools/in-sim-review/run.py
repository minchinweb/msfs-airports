# run.py N : photograph the next N sites of order.txt that have no sheet yet; stops after 3 failures in a row
import os
import subprocess
import sys
import time

o = [
    k for k in open("order.txt").read().split() if not os.path.exists(f"sheets/{k}.jpg")
][: int(sys.argv[1])]
h = subprocess.Popen(
    [sys.executable, "-u", "hold_camera.py"],
    stdout=open("hold.log", "w"),
    stderr=subprocess.STDOUT,
)
time.sleep(8)
t = time.time()
bad = 0
try:
    for i, k in enumerate(o):
        if os.path.exists("stop") or h.poll() is not None:
            print("stopped", k, h.poll())
            break
        r = subprocess.run(
            [sys.executable, "sheet.py", k], capture_output=True, text=True
        )
        print(
            i + 1,
            len(o),
            (r.stdout.strip() or r.stderr[-200:])[:150],
            round(time.time() - t),
            flush=True,
        )
        bad = 0 if r.returncode == 0 else bad + 1
        if bad == 3:
            print("three failures, stopping")
            break
finally:
    h.terminate()
