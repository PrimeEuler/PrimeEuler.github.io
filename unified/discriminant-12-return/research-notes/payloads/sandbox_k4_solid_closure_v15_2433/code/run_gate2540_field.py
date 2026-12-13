#!/usr/bin/env python3
"""Gate 2540 field arms: Fermi radar on the frozen field via the
Gate 2539 DiskEvaluator (N16 primary, N24 spot check), vertex at the
origin point, t_i = 1.02 (interior node). Background subtraction: the
analytic FLRW shooter at the same t_i (Delta tau_bg = 2L exactly,
control-verified). Checkpointed per arm."""
import json, os, sys, time
import numpy as np
sys.path.insert(0, ".")
from evaluator import DiskEvaluator
from curv import tetrad, CENTER
from radar import radar_arm, provider_FLRW, SQ3

TI = 1.02


def field_provider(ev):
    def f(t, x):
        return ev.metric_g_dg(t, CENTER + x)
    return f


def field_tetrad(ev):
    g, _dg, _ddg = ev.metric(TI, CENTER)
    e = tetrad(g)
    return (np.array(e[0], float),
            [np.array(e[a], float) for a in (1, 2, 3)])


def run_arm(grid, axis, sign, L, nsteps=32):
    tag = f"g2540_field_{grid}_a{axis}s{sign:+d}_L{L}"
    path = f"../outputs/{tag}.json"
    if os.path.exists(path):
        print(f"[{tag}] checkpoint hit"); return json.load(open(path))
    snapdir = f"../outputs/snaps_{grid}"
    meta = json.load(open(os.path.join(snapdir, "meta.json")))
    ev = DiskEvaluator(snapdir, meta, width=5)
    prov = field_provider(ev)
    tet = field_tetrad(ev)
    vertex = np.array([TI, 0.0, 0.0, 0.0])
    t0 = time.time()
    r = radar_arm(prov, vertex, tet, axis=axis, sign=sign, L=L,
                  tau_max=0.055, wl_steps=220, nsteps=nsteps)
    # matched background at the same vertex time (analytic FLRW)
    a1 = TI / SQ3
    tet_bg = (np.array([1., 0, 0, 0]),
              [np.array([0., SQ3 / TI, 0, 0]), np.array([0., 0, SQ3 / TI, 0]),
               np.array([0., 0, 0, SQ3 / TI])])
    rb = radar_arm(provider_FLRW, np.array([TI, 0., 0, 0]), tet_bg,
                   axis=axis, sign=sign, L=L, tau_max=0.055, wl_steps=220,
                   nsteps=64)
    out = dict(tag=tag, grid=grid, axis=axis, sign=sign, L=L, t_i=TI,
               Delta_tau=float(r["Delta_tau"]),
               Delta_tau_bg=float(rb["Delta_tau"]),
               delta_Delta_tau=float(r["Delta_tau"] - rb["Delta_tau"]),
               t_meet=r["t_meet"], t_return=r["t_return"],
               out_resid=r["out_resid"], ret_resid=r["ret_resid"],
               null_end=r["null_end"], secs=time.time() - t0)
    with open(path, "w") as fh:
        json.dump(out, fh, indent=1)
    print(f"[{tag}] dtau={out['Delta_tau']:.12f} "
          f"delta={out['delta_Delta_tau']:+.3e} ({out['secs']:.0f}s)")
    return out


if __name__ == "__main__":
    jobs = []
    grid = sys.argv[1] if len(sys.argv) > 1 else "n16"
    for axis, sign in ((0, +1), (0, -1), (1, +1)):
        for L in (0.01, 0.005, 0.0025):
            jobs.append((axis, sign, L))
    if grid == "n24":
        jobs = [(0, +1, 0.01)]
    for axis, sign, L in jobs:
        run_arm(grid, axis, sign, L)
    print("FIELD ARMS DONE", grid)
