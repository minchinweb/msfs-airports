import os
import re
import subprocess
import sys
import time

T = open(
    "D:/Code/msfs-airports/docs/edmonton-bridges/IN-SIM-REVIEW.md", encoding="utf8"
).read()
for c in re.findall(r"^\| ([A-Z]+\d+\w*) \|", T, re.M):
    k = c.lower()
    while os.path.exists("hold"):
        time.sleep(1)
    if os.path.exists("stop"):
        break
    if not os.path.exists(f"sheets/{k}.jpg"):
        print(
            c,
            subprocess.run(
                [sys.executable, "sheet.py", k], capture_output=True, text=True
            ).stdout.strip(),
            flush=True,
        )
