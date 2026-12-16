#!/usr/bin/env python3
"""Stage 3 phase-2 sequencer (trimmed plans for the expensive grids).
Same checkpoint discipline as stage3_driver.py; status in
outputs/stage3_status2.json."""
import json
import os
import subprocess
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
RUN = os.path.dirname(HERE)
RAD = "/home/hatch/workspace/d12/lane_b/sandbox/runs/" \
      "2026-12-12-v152436-radar-convergence/outputs"
OUT = os.path.join(RUN, "outputs")
STATUS = os.path.join(OUT, "stage3_status2.json")

ITEMS = [
    ("jacobi", f"{OUT}/snaps_n48nt17", "n48", "origin"),
    ("jacobi", f"{OUT}/snaps_n64nt9", "n64", "origin"),
    ("radar", f"{OUT}/snaps_n48nt17", "n48", "origin", "axes_9"),
    ("radar", f"{OUT}/snaps_n48nt17", "n48", "origin", "diag_p001"),
    ("radar", f"{OUT}/snaps_n64nt9", "n64", "origin", "axes_p001"),
    ("jacobi", f"{RAD}/snaps_n32", "n32", "offcenter"),
    ("jacobi", f"{RAD}/snaps_n32", "n32", "generic"),
    ("radar", f"{RAD}/snaps_n32", "n32", "generic", "ctrl_mix"),
]


def main():
    status = {"items": {}, "started": time.time()}
    if os.path.exists(STATUS):
        status = json.load(open(STATUS))
    for item in ITEMS:
        key = " ".join(item)
        script = "stage3_jacobi.py" if item[0] == "jacobi" \
            else "stage3_radar.py"
        t0 = time.time()
        r = subprocess.run(
            [sys.executable, os.path.join(HERE, script), *item[1:]],
            capture_output=True, text=True)
        status["items"][key] = {
            "rc": r.returncode, "secs": time.time() - t0,
            "stdout_tail": r.stdout.strip().splitlines()[-4:],
            "stderr_tail": r.stderr.strip().splitlines()[-4:]}
        json.dump(status, open(STATUS, "w"), indent=1)
        print(key, "rc", r.returncode, f"{time.time() - t0:.0f}s",
              flush=True)
    status["finished"] = time.time()
    json.dump(status, open(STATUS, "w"), indent=1)
    print("STAGE3 PHASE2 DONE", flush=True)


if __name__ == "__main__":
    main()
