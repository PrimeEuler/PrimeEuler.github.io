#!/usr/bin/env python3
"""Stage 2 driver: run archive jobs sequentially as subprocesses,
checkpointing via per-job output files; record status JSON.
Refinement jobs (documented memory gaps) run last; a failed job is
recorded, not fatal."""
import json
import os
import subprocess
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
RUN = os.path.dirname(HERE)
STATUS = os.path.join(RUN, "outputs", "stage2_status.json")

JOBS = [
    (24, 25, 0.1, "archive_n24nt25_A01.json"),
    (32, 25, 0.1, "archive_n32nt25_A01.json"),
    (48, 17, 0.1, "archive_n48nt17_A01.json"),
    (64, 9, 0.1, "archive_n64nt9_A01.json"),
    (24, 25, 0.0, "archive_n24nt25_A00.json"),
    (32, 25, 0.0, "archive_n32nt25_A00.json"),
    (48, 17, 0.0, "archive_n48nt17_A00.json"),
    (64, 9, 0.0, "archive_n64nt9_A00.json"),
    (48, 25, 0.1, "archive_n48nt25_A01.json"),   # time refinement attempt
    (64, 13, 0.1, "archive_n64nt13_A01.json"),   # time refinement attempt
]


def main():
    status = {"jobs": {}, "started": time.time()}
    if os.path.exists(STATUS):
        status = json.load(open(STATUS))
    for N, nt, amp, outname in JOBS:
        out = os.path.join(RUN, "outputs", outname)
        if os.path.exists(out):
            status["jobs"][outname] = "done (checkpoint)"
            continue
        t0 = time.time()
        r = subprocess.run(
            [sys.executable, os.path.join(HERE, "stage2_archive.py"),
             str(N), str(nt), str(amp), outname],
            capture_output=True, text=True)
        status["jobs"][outname] = (
            {"rc": r.returncode, "secs": time.time() - t0,
             "stdout_tail": r.stdout.strip().splitlines()[-3:],
             "stderr_tail": r.stderr.strip().splitlines()[-5:]})
        json.dump(status, open(STATUS, "w"), indent=1)
        print(outname, "rc", r.returncode, flush=True)
    status["finished"] = time.time()
    json.dump(status, open(STATUS, "w"), indent=1)
    print("STAGE2 DRIVER DONE", flush=True)


if __name__ == "__main__":
    main()
