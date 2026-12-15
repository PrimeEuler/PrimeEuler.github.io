#!/usr/bin/env python3
"""Frozen-curvature optical cross-check (gates 2587/2588/2590):
screen Jacobi propagator with the optical operator frozen at the
event, odd responses q/r/p per axis, inversion to M via the 2587
formulas. FIRST calibrated on the v15.2497 synthetic combined
control (target M given), THEN applied to the frozen K4 field at
the off-center event (t_i and midpoint extractions)."""
import json, os, sys
import numpy as np
from scipy.linalg import expm
sys.path.insert(0, ".")
sys.path.insert(0, "/home/hatch/workspace/d12/lane_b/sandbox/runs/"
                   "2026-12-12-v152431-solid-closure/work")
import fw
import run_field
from curv import curvature
from extract import SyntheticProvider, EPS

HERE = os.path.dirname(os.path.abspath(__file__))
BASE = fw.CENTER + np.array([0.7, -0.5, 0.3])
CYCLIC = [(1, 2, 0), (2, 0, 1), (0, 1, 2)]  # (a, b, k)


def optical_obs(Rt, L):
    """Rt: tetrad all-lowered Riemann. Returns Q,X,P estimates
    (odd/L^2) per axis k=0,1,2."""
    Q = np.zeros(3); X = np.zeros(3); P = np.zeros(3)
    for a, b, k in CYCLIC:
        vals = {}
        for sgn in (1, -1):
            kv = np.zeros(4); kv[0] = 1.0; kv[k + 1] = sgn
            O = np.zeros((2, 2))
            for ii, A in enumerate((a, b)):
                for jj, B in enumerate((a, b)):
                    O[ii, jj] = np.einsum('mn,mn->', Rt[A + 1, :, B + 1, :],
                                          np.outer(kv, kv))
            Mblk = np.zeros((4, 4))
            Mblk[:2, 2:] = np.eye(2); Mblk[2:, :2] = -O
            D = expm(Mblk * L)[:2, 2:]
            d = D / L
            vals[sgn] = ((d[0, 0] - d[1, 1]) / 2, (d[0, 1] + d[1, 0]) / 2,
                         np.log(np.linalg.det(d)) / 2)
        Q[k] = (vals[1][0] - vals[-1][0]) / 2 / L ** 2
        X[k] = (vals[1][1] - vals[-1][1]) / 2 / L ** 2
        P[k] = (vals[1][2] - vals[-1][2]) / 2 / L ** 2
    return Q, X, P


def invert_M(Q, X, P):
    """Gate 2587 inversion: M_ab = 3(Q_k - P_k), M_ba = 3(Q_k + P_k)
    cyclic (a,b,k); M_xx = -2(X_z - X_y) etc."""
    M = np.zeros((3, 3))
    for a, b, k in CYCLIC:
        M[a, b] = 3 * (Q[k] - P[k])
        M[b, a] = 3 * (Q[k] + P[k])
    M[0, 0] = -2 * (X[2] - X[1])
    M[1, 1] = -2 * (X[0] - X[2])
    M[2, 2] = -2 * (X[1] - X[0])
    return M


def richardson_M(Rt, Ls=(0.12, 0.06, 0.03, 0.015)):
    ests = {}
    for L in Ls:
        Q, X, P = optical_obs(Rt, L)
        ests[L] = (invert_M(Q, X, P), Q, X, P)
    (M1, *_), (M2, *_) = ests[Ls[0]], ests[Ls[1]]
    Mr = (4 * ests[Ls[2]][0] - ests[Ls[1]][0]) / 3 \
        if len(Ls) >= 3 else (4 * M2 - M1) / 3
    if len(Ls) >= 4:
        Mr2 = (4 * ests[Ls[3]][0] - ests[Ls[2]][0]) / 3
        Mr = Mr2
    return ests, Mr


def riemann_tetrad(g, dg, ddg, T):
    cur = curvature(g, dg, ddg)
    return np.einsum('am,bn,cr,ds,mnrs->abcd', T, T, T, T,
                     cur["Rlow"])


def main():
    out = {}
    # ---- synthetic calibration (v15.2497 combined control: the
    # printed M is the full mixed matrix of the metric)
    END = np.array([[.1, .03, -.02], [.03, -.06, .04],
                    [-.02, .04, -.04]])
    MT = np.array([[.04, .12, .01], [.02, -.02, .08],
                   [-.07, .02, -.02]])
    prov = SyntheticProvider(MT, END)
    g, dg, ddg = prov.metric_full(0.0, np.zeros(3))
    Rt = riemann_tetrad(g, dg, ddg, np.eye(4))
    ests, Mr = richardson_M(Rt)
    cal = dict(per_L={str(L): dict(
        M_err=float(np.linalg.norm(ests[L][0] - MT)),
        closure_X=float(np.sum(ests[L][3]))) for L in ests},
        richardson_err=float(np.linalg.norm(Mr - MT)),
        M_rich=Mr.tolist(), M_target=MT.tolist())
    out["synthetic_calibration"] = cal
    print("synthetic:", json.dumps({k: cal[k] for k in
                                    ("per_L", "richardson_err")}),
          flush=True)
    # ---- frozen K4 field at off-center event
    for t, tag in [(1.02, "t102"), (1.04, "t104")]:
        provf, meta = run_field.get_provider(24, 0.1, 25)
        g, dg, ddg = provf.ev.metric(t, BASE)
        T = fw.slice_normal_tetrad(g, np.linalg.inv(g))
        Rt = riemann_tetrad(g, dg, ddg, T)
        ests, Mr = richardson_M(Rt)
        out[f"field_{tag}"] = dict(
            per_L={str(L): dict(M=ests[L][0].tolist(),
                                closure_X=float(np.sum(ests[L][3])))
                   for L in ests},
            M_rich=Mr.tolist())
        print(f"field {tag} done", flush=True)
    json.dump(out, open(os.path.join(HERE, "summary_optical.json"),
                        "w"), indent=1)
    print("OPTICAL_DONE")


if __name__ == "__main__":
    main()
