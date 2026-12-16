#!/usr/bin/env python3
"""Stage 3 radar driver: direction-generalized free-mirror arms,
protocol identical to v15.2441 step2 (tau_max=0.055, wl_steps=220,
photon nsteps=32 field / 64 FLRW background), observer worldline
cached per (grid, vertex). Checkpointed per arm.
Usage: stage3_radar.py <snapdir> <grid> <vertex_name> <plan>
Plans (arm = direction, L, sign folded into direction):
  axes_full : axes x L{0.01,0.005,0.0025} plus axes x {-0.01}
  diag_mid  : diagonals x L{0.01,0.005} plus diagonals x {-0.01}
  diag_001  : diagonals x {+0.01, -0.01}
  axes_001  : axes x {+0.01, -0.01}
  ctrl_mix  : axes x {+0.01} plus diagonals x {+0.01}
Direction sign: arm direction n already encodes the ray direction;
the '-0.01' entries use direction -n at L=0.01 (odd-part check).
Background Delta_tau per (L, direction) from provider_FLRW with the
step2 background tetrad; cached globally (bg is homogeneous/isotropic;
one diagonal spot check was run in the controls).
"""
import json
import os
import sys
import time

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, "/home/hatch/workspace/d12/lane_b/sandbox/runs/"
                   "2026-12-12-v152436-radar-convergence/work")
import curv  # noqa: E402
import radar2  # noqa: E402
from fast_evaluator import CENTER, FastEvaluator  # noqa: E402
from radar2 import integrate_worldline  # noqa: E402
from radar_dir import DIRECTIONS, radar_arm_dir  # noqa: E402

RUN = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TI = 1.02
SQ3 = np.sqrt(3.0)
OUTDIR = os.path.join(RUN, "outputs", "radar")
os.makedirs(OUTDIR, exist_ok=True)

PLANS = {
    "axes_full": [(d, L) for d in "xyz" for L in (0.01, 0.005, 0.0025)]
                 + [(d, -0.01) for d in "xyz"],
    "diag_mid": [(d, L) for d in ("x+y", "x-y", "x+z", "x-z", "y+z", "y-z")
                 for L in (0.01, 0.005)]
                + [(d, -0.01) for d in
                   ("x+y", "x-y", "x+z", "x-z", "y+z", "y-z")],
    "diag_001": [(d, L) for d in ("x+y", "x-y", "x+z", "x-z", "y+z", "y-z")
                 for L in (0.01, -0.01)],
    "axes_001": [(d, L) for d in "xyz" for L in (0.01, -0.01)],
    "ctrl_mix": [(d, 0.01) for d in
                 ("x", "y", "z", "x+y", "x-y", "x+z", "x-z", "y+z", "y-z")],
    "axes_9": [(d, L) for d in "xyz" for L in (0.01, 0.005)]
              + [(d, -0.01) for d in "xyz"],
    "diag_p001": [(d, 0.01) for d in
                  ("x+y", "x-y", "x+z", "x-z", "y+z", "y-z")],
    "axes_p001": [(d, 0.01) for d in "xyz"],
}


def bg_arm(L, nvec):
    """FLRW background arm (nsteps=64), cached per (L, direction)."""
    key = f"bg_L{abs(L)}_n{'_'.join(f'{v:+.3f}' for v in nvec)}"
    path = os.path.join(OUTDIR, key + ".json")
    if os.path.exists(path):
        return json.load(open(path))
    tet_bg = (np.array([1., 0, 0, 0]),
              [np.array([0., SQ3 / TI, 0, 0]),
               np.array([0., 0, SQ3 / TI, 0]),
               np.array([0., 0, 0, SQ3 / TI])])
    vertex = np.array([TI, 0., 0, 0])
    t0 = time.time()
    r = radar_arm_dir(radar2.provider_FLRW, vertex, tet_bg,
                      np.asarray(nvec, float), abs(L), nsteps=64)
    out = dict(L=abs(L), nvec=np.asarray(nvec, float).tolist(),
               Delta_tau=float(r["Delta_tau"]),
               null_end=r["null_end"], null_end_ret=r["null_end_ret"],
               secs=time.time() - t0)
    json.dump(out, open(path, "w"), indent=1)
    return out


def main():
    snapdir, grid, vname, plan = sys.argv[1:5]
    meta = json.load(open(os.path.join(snapdir, "meta.json")))
    ev = FastEvaluator(snapdir, meta)
    off = curv.POINTS[vname]
    Xv = CENTER + off

    def prov(t, x):
        return ev.metric_g_dg(t, Xv + x)

    g, _dg, _ddg = ev.metric(TI, Xv)
    e = curv.tetrad(g)
    tet = (np.array(e[0], float), [np.array(e[a], float) for a in (1, 2, 3)])
    vertex = np.array([TI, 0., 0, 0])
    obs = integrate_worldline(prov, vertex, tet[0], tet[1], 0.055, 220)
    for dname, L in PLANS[plan]:
        nvec = DIRECTIONS[dname] * (1 if L > 0 else -1)
        La = abs(L)
        tag = f"{grid}_{vname}_{dname}_L{La}" + ("_neg" if L < 0 else "")
        path = os.path.join(OUTDIR, tag + ".json")
        if os.path.exists(path):
            print(f"[{tag}] checkpoint hit", flush=True)
            continue
        t0 = time.time()
        r = radar_arm_dir(prov, vertex, tet, nvec, La, obs=obs)
        bg = bg_arm(La, nvec)
        dtau = float(r["Delta_tau"]); dtau_bg = float(bg["Delta_tau"])
        out = dict(tag=tag, grid=grid, vertex=vname, direction=dname,
                   nvec=nvec.tolist(), L=La, sign=1 if L > 0 else -1,
                   Delta_tau=dtau, Delta_tau_bg=dtau_bg,
                   delta_Delta_tau=dtau - dtau_bg,
                   c=float((dtau - dtau_bg) / La ** 3),
                   c_raw=float((dtau - 2 * La) / La ** 3),
                   t_meet=r["t_meet"], t_return=r["t_return"],
                   out_resid=r["out_resid"], ret_resid=r["ret_resid"],
                   null_end=r["null_end"], null_end_ret=r["null_end_ret"],
                   secs=time.time() - t0)
        json.dump(out, open(path, "w"), indent=1)
        print(f"[{tag}] c={out['c']:+.6e} ({out['secs']:.0f}s)", flush=True)


if __name__ == "__main__":
    main()
