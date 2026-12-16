#!/usr/bin/env python3
"""Stage 3 Jacobi driver: 6 rays (+/- x 3 axes) per (snapdir, vertex),
checkpointed per ray. Usage:
  stage3_jacobi.py <snapdir> <grid> <vertex_name>
vertex_name in {origin, offcenter, generic} (curv.POINTS offsets)."""
import json
import os
import sys
import time

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, "/home/hatch/workspace/d12/lane_b/sandbox/runs/"
                   "2026-12-12-v152436-radar-convergence/work")
import curv  # noqa: E402
from fast_evaluator import CENTER, FastEvaluator  # noqa: E402
from jacobi import FieldProvider, ladder_estimates, run_ray  # noqa: E402

RUN = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def main():
    snapdir, grid, vname = sys.argv[1], sys.argv[2], sys.argv[3]
    meta = json.load(open(os.path.join(snapdir, "meta.json")))
    ev = FastEvaluator(snapdir, meta)
    fp = FieldProvider(ev)
    vertex_X = CENTER + curv.POINTS[vname]
    outdir = os.path.join(RUN, "outputs", "jacobi")
    os.makedirs(outdir, exist_ok=True)
    rays = {}
    for axis in range(3):
        for sign in (+1, -1):
            tag = f"{grid}_{vname}_a{axis}s{sign:+d}"
            path = os.path.join(outdir, tag + ".json")
            if os.path.exists(path):
                rays[(axis, sign)] = json.load(open(path))
                print(f"[{tag}] checkpoint hit", flush=True)
                continue
            t0 = time.time()
            r = run_ray(fp, axis, sign, vertex_X=vertex_X)
            r["secs"] = time.time() - t0
            r["grid"] = grid
            json.dump(r, open(path, "w"), indent=1)
            rays[(axis, sign)] = r
            print(f"[{tag}] done {r['secs']:.0f}s", flush=True)
    est = {}
    for axis in range(3):
        est["xyz"[axis]] = ladder_estimates(rays[(axis, +1)],
                                           rays[(axis, -1)])
    outp = os.path.join(outdir, f"{grid}_{vname}_estimates.json")
    json.dump(est, open(outp, "w"), indent=1)
    print(f"[{grid}_{vname}] estimates written", flush=True)


if __name__ == "__main__":
    main()
