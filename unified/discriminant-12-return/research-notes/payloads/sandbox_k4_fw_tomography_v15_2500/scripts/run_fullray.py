#!/usr/bin/env python3
"""Full-ray optical comparator in the frozen K4 field (gate 2594):
null geodesics launched at the off-center departure event
(t_i=1.02, BASE) along +/- each coordinate axis (tetrad-identified),
parallel-transported screen, 2x2 Jacobi IVP with the optical
operator recomputed from the evaluator's full Riemann along each
ray (NOT frozen). Odd q/r/p -> gate-2587 inversion -> M_ray(L);
Richardson in L; compare against frozen-optical and extracted M.
Conventions calibrated by run_optical.py on the synthetic control.
"""
import json, os, sys, time
import numpy as np
from scipy.integrate import solve_ivp
sys.path.insert(0, ".")
sys.path.insert(0, "/home/hatch/workspace/d12/lane_b/sandbox/runs/"
                   "2026-12-12-v152431-solid-closure/work")
import fw
import run_field
from curv import curvature
from run_optical import invert_M, CYCLIC

HERE = os.path.dirname(os.path.abspath(__file__))
BASE = fw.CENTER + np.array([0.7, -0.5, 0.3])
TI = 1.02


def ray_obs(ev, k_axis, sgn, L, rtol=1e-10):
    """Integrate one ray + screen + Jacobi; return (q, r, p)."""
    g0, dg0 = ev.metric_g_dg(TI, BASE)
    ginv0 = np.linalg.inv(g0)
    T = fw.slice_normal_tetrad(g0, ginv0)
    n = T[:, 0]
    # null tangent: k = n + sgn * E_k (tetrad components (1, sgn e_k))
    kvec = n + sgn * T[:, k_axis + 1]
    # screen initial legs: tetrad legs a, b (k-orthogonal already
    # since tetrad orthonormal and k = n + sgn E_k)
    a, b, k = CYCLIC[k_axis]
    SA0 = T[:, a + 1].copy(); SB0 = T[:, b + 1].copy()

    def rhs(lam, y):
        x = y[:4]; kv = y[4:8]
        SA = y[8:12]; SB = y[12:16]
        D = y[16:20].reshape(2, 2); Dp = y[20:24].reshape(2, 2)
        g, dg, ddg = ev.metric(x[0], x[1:])
        Gam, _ = fw.christoffel(g, dg)
        dk = -np.einsum('mns,n,s->m', Gam, kv, kv)
        def par(V):
            return -np.einsum('mns,n,s->m', Gam, kv, V)
        cur = curvature(g, dg, ddg)
        Rlow = cur["Rlow"]
        S = [SA, SB]
        O = np.zeros((2, 2))
        for ii in range(2):
            for jj in range(2):
                O[ii, jj] = np.einsum('ambn,a,m,b,n->', Rlow, S[ii],
                                      kv, S[jj], kv)
        return np.r_[kv, dk, par(SA), par(SB),
                     Dp.ravel(), (-O @ D).ravel()]

    y0 = np.r_[np.r_[TI, BASE], kvec, SA0, SB0,
               np.zeros(4), np.eye(2).ravel()]
    sol = solve_ivp(rhs, [0, L], y0, method="DOP853", rtol=rtol,
                    atol=1e-12)
    assert sol.success, sol.message
    y = sol.y[:, -1]
    x = y[:4]; kv = y[4:8]
    g, _ = ev.metric_g_dg(x[0], x[1:])
    D = y[16:20].reshape(2, 2)
    d = D / L
    null_res = abs(kv @ g @ kv)
    scr = np.array([y[8:12] @ g @ y[12:16],
                    y[8:12] @ g @ kv, y[12:16] @ g @ kv])
    return dict(q=(d[0, 0] - d[1, 1]) / 2, r=(d[0, 1] + d[1, 0]) / 2,
                p=np.log(np.linalg.det(d)) / 2,
                null_res=float(null_res),
                screen_resid=float(np.max(np.abs(scr))),
                nfev=int(sol.nfev), x_end=x.tolist())


def main():
    prov, meta = run_field.get_provider(24, 0.1, 25)
    ev = prov.ev
    out = dict(meta_parent_row=meta["parent_row"], per_L={})
    for L in (0.015, 0.03, 0.045):
        Q = np.zeros(3); X = np.zeros(3); P = np.zeros(3)
        checks = dict(null=0.0, screen=0.0)
        for a, b, k in CYCLIC:
            vals = {}
            for sgn in (1, -1):
                o = ray_obs(ev, k, sgn, L)
                vals[sgn] = o
                checks["null"] = max(checks["null"], o["null_res"])
                checks["screen"] = max(checks["screen"],
                                        o["screen_resid"])
            Q[k] = (vals[1]["q"] - vals[-1]["q"]) / 2 / L ** 2
            X[k] = (vals[1]["r"] - vals[-1]["r"]) / 2 / L ** 2
            P[k] = (vals[1]["p"] - vals[-1]["p"]) / 2 / L ** 2
        M = invert_M(Q, X, P)
        out["per_L"][str(L)] = dict(M=M.tolist(), Q=Q.tolist(),
                                    X=X.tolist(), P=P.tolist(),
                                    closure_X=float(np.sum(X)),
                                    checks=checks)
        print(f"L={L}: closure={np.sum(X):.3e} null={checks['null']:.2e}",
              flush=True)
    Ls = sorted(out["per_L"], key=float)
    M1 = np.array(out["per_L"][Ls[0]]["M"])
    M2 = np.array(out["per_L"][Ls[1]]["M"])
    M3 = np.array(out["per_L"][Ls[2]]["M"])
    out["richardson_0015_003"] = ((4 * M1 - M2) / 3).tolist()
    out["richardson_003_0045"] = ((4 * M2 - M3) / 3).tolist()
    json.dump(out, open(os.path.join(HERE, "summary_fullray.json"),
                        "w"), indent=1)
    print("FULLRAY_DONE")


if __name__ == "__main__":
    main()
