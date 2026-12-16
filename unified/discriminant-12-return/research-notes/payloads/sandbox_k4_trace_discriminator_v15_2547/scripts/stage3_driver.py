#!/usr/bin/env python3
"""Stage 3 sequencer: runs ray/radar items in deposit-priority order
as subprocesses; each item checkpoints itself, so this driver can be
stopped/relaunched freely. Records progress in outputs/stage3_status.
"""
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
STATUS = os.path.join(OUT, "stage3_status.json")

ITEMS = [
    ("jacobi", f"{RAD}/snaps_n24", "n24", "origin"),
    ("jacobi", f"{RAD}/snaps_n32", "n32", "origin"),
    ("radar", f"{RAD}/snaps_n24", "n24", "origin", "axes_full"),
    ("radar", f"{RAD}/snaps_n24", "n24", "origin", "diag_mid"),
    ("radar", f"{RAD}/snaps_n32", "n32", "origin", "axes_full"),
    ("radar", f"{RAD}/snaps_n32", "n32", "origin", "diag_mid"),
    ("jacobi", f"{OUT}/snaps_n48nt17", "n48", "origin"),
    ("jacobi", f"{OUT}/snaps_n64nt9", "n64", "origin"),
    ("radar", f"{OUT}/snaps_n48nt17", "n48", "origin", "axes_full"),
    ("radar", f"{OUT}/snaps_n48nt17", "n48", "origin", "diag_001"),
    ("radar", f"{OUT}/snaps_n64nt9", "n64", "origin", "axes_001"),
    ("radar", f"{OUT}/snaps_n64nt9", "n64", "origin", "diag_001"),
    ("jacobi", f"{RAD}/snaps_n32", "n32", "offcenter"),
    ("jacobi", f"{RAD}/snaps_n32", "n32", "generic"),
    ("radar", f"{RAD}/snaps_n32", "n32", "offcenter", "ctrl_mix"),
    ("radar", f"{RAD}/snaps_n32", "n32", "generic", "ctrl_mix"),
]


def main():
    status = {"items": {}, "started": time.time()}
    if os.path.exists(STATUS):
        status = json.load(open(STATUS))
    for item in ITEMS:
        key = " ".join(item)
        kind = item[0]
        script = "stage3_jacobi.py" if kind == "jacobi" \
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
    print("STAGE3 DRIVER DONE", flush=True)


if __name__ == "__main__":
    main()
