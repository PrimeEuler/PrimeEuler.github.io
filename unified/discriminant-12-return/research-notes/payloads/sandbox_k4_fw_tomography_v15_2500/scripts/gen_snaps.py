#!/usr/bin/env python3
"""Stage 1: generate disk-backed snapshot sets needed for gate 2578
(A=0 background, A=0.05 strict small amplitude, nt=49 temporal
refinement). Reuses snapshots.write_snapshots from the v15.2433/34
solid-closure run (frozen v15.1347 runner_core2). Checkpointed:
write_snapshots skips a set whose meta.json already exists."""
import json, os, sys, time
WORK = "/home/hatch/workspace/d12/lane_b/sandbox/runs/" \
       "2026-12-12-v152431-solid-closure/work"
sys.path.insert(0, WORK)
from snapshots import write_snapshots

BASE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "snaps")
SETS = [
    ("n16_a0",       16, 25, 0.0),
    ("n24_a0",       24, 25, 0.0),
    ("n16_a005",     16, 25, 0.05),
    ("n24_a005",     24, 25, 0.05),
    ("n24_a0_nt49",  24, 49, 0.0),
    ("n24_a01_nt49", 24, 49, 0.1),
    ("n32_a0",       32, 25, 0.0),
    ("n32_a005",     32, 25, 0.05),
]
for name, N, nt, amp in SETS:
    outdir = os.path.join(BASE, name)
    t0 = time.time()
    meta = write_snapshots(N, nt, amp, outdir)
    ok = (meta["N"] == N and meta["nt"] == nt
          and abs(meta["amplitude"] - amp) < 1e-15
          and meta["nodes"] == nt)
    print(f"[gen] {name}: N={N} nt={nt} amp={amp} nodes={meta['nodes']} "
          f"ok={ok} dt={time.time()-t0:.1f}s", flush=True)
    assert ok, name
print("ALL_SNAP_SETS_DONE")
