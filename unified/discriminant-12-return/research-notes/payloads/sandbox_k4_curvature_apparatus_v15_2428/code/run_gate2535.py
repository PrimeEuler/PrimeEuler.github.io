#!/usr/bin/env python3
"""Gate 2535 driver: Q_k three routes at matched events/tetrad/grid.
Route 1 (metric):  Q_k/L^2 = -(Ric_aa - Ric_bb)/12, Ric from the
  independently differentiated frozen metric (linearized-in-h mode).
Route 2 (coeffs):  q_even/L^2 - T_free/(4 L^2) with
  q_even/L^2 = -(E_aa - E_bb)/6, T_free/L^2 = -2(E^R_aa - E^R_bb)/3.
Route 3 (source):  -kappa (T_aa - T_bb)/12, kappa = C = 1, T the
  independently reconstructed retained Maxwell stress at the SAME
  grid/band, physical tetrad components via a^-4 conversion
  (gate 2533): build S (eta,x chart: S_00 = rho_c, S_0i = -F_i,
  S_ij = T^c_ij), convert to (t,x) chart (S'_00 = a^-2 S_00,
  S'_0i = a^-1 S_0i, S'_ij = S_ij), physical T = a^-2 S', then the
  event tetrad. Einstein residual G_tet - kappa T_tet also reported.
Solid sector: the frozen v15.1347 assembly's evolution is sourced by
the Maxwell stress alone (see ledger text); the F(M) solid of the
parent K4 line is not an independent source of THIS frozen metric,
and at t = 1 its tracefree strain vanishes (gate 2533). Evolved-slice
comparisons are therefore Maxwell-sector comparisons, reported as
such -- not closure of an independent solid sector."""
import json, os, sys, time
import numpy as np
sys.path.insert(0, ".")
sys.path.insert(0, "../src")
import runner_core
from curv import (PointCollector, build_metric_series, metric_at, curvature,
                  tetrad, to_tetrad, to_tetrad2, decompose, background_metric,
                  background_gamma, POINTS, CENTER, SQ3)
from maxwell import MaxwellSource

TARGET_T = [1.0, 1.02, 1.04, 1.06]

def Q_all(Ric_t, E, ER, T_t):
    Qm, Qc, Qs = {}, {}, {}
    for k in range(3):
        a, b = (k + 1) % 3, (k + 2) % 3
        Qm["xyz"[k]] = -(Ric_t[a + 1, a + 1] - Ric_t[b + 1, b + 1]) / 12
        q_even = -(E[a, a] - E[b, b]) / 6
        T_free = -2 * (ER[a, a] - ER[b, b]) / 3
        Qc["xyz"[k]] = q_even - T_free / 4
        Qs["xyz"[k]] = -(T_t[a + 1, a + 1] - T_t[b + 1, b + 1]) / 12
    return Qm, Qc, Qs

def run_config(tag, N, nt, amp, tf=1.08):
    path = f"../outputs/g2535_{tag}.json"
    if os.path.exists(path):
        print(f"[{tag}] checkpoint hit"); return json.load(open(path))
    grid_out = {}
    col = PointCollector(grid_out)
    t0 = time.time()
    row = runner_core.run(N, nt=nt, tf=tf, amplitude=amp, on_step=col,
                          grid_out=grid_out)
    series_all = build_metric_series(col)
    ts = series_all["origin"]["ts"]
    jmap = {tt: int(np.argmin(np.abs(ts - tt))) for tt in TARGET_T}
    ms = MaxwellSource(N, amp)
    events = {}
    for name, delta in POINTS.items():
        X = CENTER + delta
        events[name] = {}
        for tt in TARGET_T:
            j0 = jmap[tt]
            g, dg, ddg = metric_at(series_all[name], j0, route="A", width=7)
            gb, dgb, ddgb, ginvb = background_metric(tt)
            GamBG, Rbg = background_gamma(tt)
            cur = curvature(g, dg, ddg, linearized_bg=(ginvb, dgb, ddgb, GamBG, Rbg))
            e = tetrad(g)
            Ric_t = to_tetrad2(cur["Ric"], e)
            C_t = to_tetrad(cur["C"], e)
            Rlow_t = to_tetrad(cur["Rlow"], e)
            ER, E, B, opt = decompose(Rlow_t, Ric_t, C_t)
            # source at same t, same grid/band
            src = ms.source(tt)
            Trec = ms.reconstruct_T(src)
            Tc = ms.eval_at(Trec, X)
            rho_c = ms.eval_at(src["r"], X)
            F_c = ms.eval_at(src["Fh"], X)
            a = tt / SQ3
            S = np.zeros((4, 4))
            S[0, 0] = rho_c
            for i in range(3):
                S[0, i + 1] = S[i + 1, 0] = -F_c[i]
                for j2 in range(3):
                    S[i + 1, j2 + 1] = Tc[i, j2]
            Sp = S.copy()
            Sp[0, 0] = S[0, 0] / a ** 2
            Sp[0, 1:] = S[0, 1:] / a; Sp[1:, 0] = S[1:, 0] / a
            Tphys = Sp / a ** 2
            T_t = to_tetrad2(Tphys, e)
            Qm, Qc, Qs = Q_all(Ric_t, E, ER, T_t)
            G_t = Ric_t - 0.5 * cur["Rsc"] * np.diag([-1., 1, 1, 1])
            resid = G_t - T_t
            events[name][str(tt)] = dict(
                Q_metric=Qm, Q_coeff=Qc, Q_source=Qs,
                closure_metric=float(sum(Qm.values())),
                closure_source=float(sum(Qs.values())),
                max_abs_einstein_resid=float(np.abs(resid).max()),
                einstein_resid=resid.tolist(),
                G_tet=G_t.tolist(), T_tet=T_t.tolist(),
                Ric_tet=Ric_t.tolist())
    d = dict(tag=tag, N=N, nt=nt, tf=tf, amplitude=amp,
             parent_row={k: (float(v) if isinstance(v, float) else v)
                         for k, v in row.items()},
             wall_secs=time.time() - t0, events=events)
    with open(path, "w") as f:
        json.dump(d, f, indent=1)
    print(f"[{tag}] wrote {path} ({d['wall_secs']:.1f}s)")
    return d

if __name__ == "__main__":
    jobs = {"n16": (16, 25, 0.1), "n24": (24, 25, 0.1), "n32": (32, 25, 0.1),
            "n48": (48, 17, 0.1), "n64": (64, 17, 0.1),
            "amp05": (32, 25, 0.05), "nt49": (32, 49, 0.1)}
    for tag in (sys.argv[1:] or list(jobs)):
        N, nt, amp = jobs[tag]
        run_config(tag, N, nt, amp)
    print("GATE2535 RUNS DONE")
