#!/usr/bin/env python3
"""Step 2 of the v15.2436 sandbox request: radar length refinement on
the gate-2539 disk evaluator (snapshots of the gate-2538/2539 run,
nt=25, tf=1.08, A=0.1), vertex origin, t_i = 1.02, protocol identical
to gate 2540 (tau_max=0.055, wl_steps=220, photon nsteps=32; FLRW
background shooter nsteps=64). Per (grid, axis, sign, L): c_i(L) =
delta_Delta_tau / L^3 with delta = field - analytic-FLRW background at
the same vertex time and preparation.

Step 4 radar side: lambda-scaled arms (metric = g_bg + lambda*h via
field scaling in the evaluator, which is exact because the metric
assembly is linear in the snapshot fields) at lambda = +/-0.5, N24,
L = 0.01; the h-linear coefficient is (delta(+lam) - delta(-lam))/(2 lam).

Checkpointed per arm. Background arms cached per L (FLRW isotropy:
Delta_tau_bg independent of axis/sign; one axis-1 spot check kept).
"""
import json, os, sys, time
import numpy as np
sys.path.insert(0, ".")
from evaluator import DiskEvaluator
from curv import tetrad, CENTER
from radar2 import radar_arm, provider_FLRW, SQ3

TI = 1.02
AXES = "xyz"


class ScaledEvaluator(DiskEvaluator):
    """DiskEvaluator with all snapshot fields scaled by lam:
    metric = g_bg + lam * h exactly (assembly linear in fields)."""
    def __init__(self, snapdir, meta, width=5, lam=1.0):
        super().__init__(snapdir, meta, width=width)
        self.lam = lam

    def _field_series(self, t, idx, nodes):
        out = super()._field_series(t, idx, nodes)
        lam = self.lam
        if lam == 1.0:
            return out
        scaled = {}
        for f in ("phi", "psi", "Bv", "h"):
            scaled[f] = tuple(lam * v for v in out[f])
        scaled["hom"] = tuple(lam * v for v in out["hom"])
        scaled["sh"] = tuple(lam * v for v in out["sh"])
        return scaled


def bg_arm(axis, sign, L):
    tag = f"bg_a{axis}s{sign:+d}_L{L}"
    path = f"../outputs/step2_{tag}.json"
    if os.path.exists(path):
        return json.load(open(path))
    tet_bg = (np.array([1., 0, 0, 0]),
              [np.array([0., SQ3 / TI, 0, 0]), np.array([0., 0, SQ3 / TI, 0]),
               np.array([0., 0, 0, SQ3 / TI])])
    t0 = time.time()
    rb = radar_arm(provider_FLRW, np.array([TI, 0., 0, 0]), tet_bg,
                   axis=axis, sign=sign, L=L, tau_max=0.055, wl_steps=220,
                   nsteps=64)
    out = dict(tag=tag, Delta_tau=float(rb["Delta_tau"]),
               null_end=rb["null_end"], null_end_ret=rb["null_end_ret"],
               out_resid=rb["out_resid"], ret_resid=rb["ret_resid"],
               secs=time.time() - t0)
    with open(path, "w") as fh:
        json.dump(out, fh, indent=1)
    print(f"[{tag}] bg dtau={out['Delta_tau']:.15f} ({out['secs']:.0f}s)")
    return out


def run_arm(grid, axis, sign, L, lam=1.0):
    ltag = "" if lam == 1.0 else f"_lam{lam:+.2f}"
    tag = f"step2_{grid}_a{axis}s{sign:+d}_L{L}{ltag}"
    path = f"../outputs/{tag}.json"
    if os.path.exists(path):
        print(f"[{tag}] checkpoint hit"); return json.load(open(path))
    snapdir = f"../outputs/snaps_{grid}"
    meta = json.load(open(os.path.join(snapdir, "meta.json")))
    ev = ScaledEvaluator(snapdir, meta, width=5, lam=lam)

    def prov(t, x):
        return ev.metric_g_dg(t, CENTER + x)
    g, _dg, _ddg = ev.metric(TI, CENTER)
    e = tetrad(g)
    tet = (np.array(e[0], float), [np.array(e[a], float) for a in (1, 2, 3)])
    vertex = np.array([TI, 0.0, 0.0, 0.0])
    t0 = time.time()
    r = radar_arm(prov, vertex, tet, axis=axis, sign=sign, L=L,
                  tau_max=0.055, wl_steps=220, nsteps=32)
    bg = bg_arm(0, +1, L)
    out = dict(tag=tag, grid=grid, axis=axis, axis_name=AXES[axis],
               sign=sign, L=L, lam=lam, t_i=TI,
               Delta_tau=float(r["Delta_tau"]),
               Delta_tau_bg=float(bg["Delta_tau"]),
               delta_Delta_tau=float(r["Delta_tau"] - bg["Delta_tau"]),
               c=float((r["Delta_tau"] - bg["Delta_tau"]) / L ** 3),
               t_meet=r["t_meet"], t_return=r["t_return"],
               out_resid=r["out_resid"], ret_resid=r["ret_resid"],
               null_end=r["null_end"], null_end_ret=r["null_end_ret"],
               bg_null_end=bg["null_end"], bg_null_end_ret=bg["null_end_ret"],
               secs=time.time() - t0)
    with open(path, "w") as fh:
        json.dump(out, fh, indent=1)
    print(f"[{tag}] delta={out['delta_Delta_tau']:+.6e} "
          f"c={out['c']:+.6e} ({out['secs']:.0f}s)")
    return out


if __name__ == "__main__":
    mode = sys.argv[1]
    if mode == "bgcheck":
        # isotropy spot check: axis 1 background at L=0.01 vs axis 0
        bg_arm(1, +1, 0.01)
    elif mode == "arms":
        grid = sys.argv[2]
        axes = [int(a) for a in sys.argv[3].split(",")]
        for axis in axes:
            for L in (0.01, 0.005, 0.0025):
                run_arm(grid, axis, +1, L)
            run_arm(grid, axis, -1, 0.01)
    elif mode == "lam":
        for lam in (+0.5, -0.5):
            for axis in (0, 1, 2):
                run_arm("n24", axis, +1, 0.01, lam=lam)
    print("STEP2 DONE", mode)
