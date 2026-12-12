#!/usr/bin/env python3
"""Feasibility-limited N=64 benchmark-event evaluation (Gate 2535):
runner_core at (64, nt=9) -- the deposited runner's internal source
series + spline stack peaks ~5 GB at nt=17 in this environment
(two OOM kills recorded), so nt is reduced to 9 and only the
benchmark event (offcenter, t=1) is evaluated. Temporal error at
nt=9 is bounded by the nt17/25/49 spread measured at N=24/32 in the
main runs (~1e-5 in Ric components; nt=9 expected ~1e-4)."""
import json, sys, time
import numpy as np
sys.path.insert(0, ".")
sys.path.insert(0, "../src")
import runner_core
from curv import (PointCollector, build_metric_series, metric_at, curvature,
                  tetrad, to_tetrad, to_tetrad2, decompose, background_metric,
                  background_gamma, CENTER)
from maxwell import MaxwellSource
from run_gate2535 import Q_all

grid_out = {}
col = PointCollector(grid_out)
t0 = time.time()
row = runner_core.run(64, nt=9, tf=1.08, amplitude=0.1, on_step=col,
                      grid_out=grid_out)
series_all = build_metric_series(col)
name = "offcenter"
X = CENTER + np.array([.5, 0., 0.])
ts = series_all[name]["ts"]
j0 = int(np.argmin(np.abs(ts - 1.0)))
g, dg, ddg = metric_at(series_all[name], j0, route="A", width=7)
gb, dgb, ddgb, ginvb = background_metric(1.0)
GamBG, Rbg = background_gamma(1.0)
cur = curvature(g, dg, ddg, linearized_bg=(ginvb, dgb, ddgb, GamBG, Rbg))
e = tetrad(g)
Ric_t = to_tetrad2(cur["Ric"], e)
ER, E, B, opt = decompose(to_tetrad(cur["Rlow"], e), Ric_t, to_tetrad(cur["C"], e))
ms = MaxwellSource(64, 0.1)
src = ms.source(1.0)
Trec = ms.reconstruct_T(src)
Tc = ms.eval_at(Trec, X)
rho_c = ms.eval_at(src["r"], X)
F_c = ms.eval_at(src["Fh"], X)
a = 1.0 / np.sqrt(3)
S = np.zeros((4, 4)); S[0, 0] = rho_c
for i in range(3):
    S[0, i + 1] = S[i + 1, 0] = -F_c[i]
    for j2 in range(3):
        S[i + 1, j2 + 1] = Tc[i, j2]
Sp = S.copy(); Sp[0, 0] = S[0, 0] / a ** 2; Sp[0, 1:] = S[0, 1:] / a; Sp[1:, 0] = S[1:, 0] / a
T_t = to_tetrad2(Sp / a ** 2, e)
Qm, Qc, Qs = Q_all(Ric_t, E, ER, T_t)
out = dict(tag="n64lite", N=64, nt=9, tf=1.08, amplitude=0.1,
           parent_row={k: (float(v) if isinstance(v, float) else v) for k, v in row.items()},
           wall_secs=time.time() - t0,
           event=dict(Q_metric=Qm, Q_coeff=Qc, Q_source=Qs,
                      benchmark_Qz=-0.02129565443903839,
                      Ric_tet=Ric_t.tolist(), T_tet=T_t.tolist()))
with open("../outputs/g2535_n64lite.json", "w") as f:
    json.dump(out, f, indent=1)
print("n64lite wrote:", Qm, Qs)
