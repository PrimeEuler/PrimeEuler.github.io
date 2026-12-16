#!/usr/bin/env python3
"""Gate 2638 item 3 (optical half): ACTUAL centered opposite-direction
full-null screen/Jacobi bundles. Real integrated null geodesics with
parallel-transported observer velocity u and screen legs e_A; the
2x2 Jacobi matrix D obeys D'' = -T D with the tidal matrix
T_AB = R_{abcd} k^a e_A^b k^c e_B^d evaluated from the FULL curvature
(curv.curvature) at the actual ray event -- not STF, not Born/frozen.

Vertex: t=1.02, X = CENTER (+ optional offset), tetrad = curv.tetrad
(unit slice normal, GS x,y,z -- the archive tetrad). Initial data:
k = e_0 +/- e_k (so k.u = -1: matched affine photon energy), screen
legs the cyclic (a,b) pair, D(0)=0, D'(0)=I.
Records at lambda in {0.0025, 0.005, 0.01}: D, p = ln sqrt(det(D/lambda))
(det(D)/lambda^2 inside), q = half diagonal difference of D/lambda,
r = symmetric off-diagonal of D/lambda, plus transport diagnostics.
"""
import os
import sys

import numpy as np

sys.path.insert(0, "/home/hatch/workspace/d12/lane_b/sandbox/runs/"
                   "2026-12-12-v152436-radar-convergence/work")
import curv  # noqa: E402

CENTER = curv.CENTER
TI = 1.02
LAMS = (0.0025, 0.005, 0.01)
NSTEPS = 400          # h = 0.01/400 = 2.5e-5


def christoffel(g, dg):
    ginv = np.linalg.inv(g)
    return 0.5 * (np.einsum('ad,bdc->abc', ginv, dg)
                  + np.einsum('ad,cdb->abc', ginv, dg)
                  - np.einsum('ad,dbc->abc', ginv, dg))


class FLRWProvider:
    """Analytic coasting background (curv.background_metric)."""

    def metric(self, t, X):
        g, dg, ddg, _ginv = curv.background_metric(t)
        return g, dg, ddg

    def metric_g_dg(self, t, X):
        g, dg, ddg, _ginv = curv.background_metric(t)
        return g, dg


class FieldProvider:
    """Wraps an evaluator with .metric(t, X) (absolute FFT-frame X)."""

    def __init__(self, ev):
        self.ev = ev

    def metric(self, t, X):
        return self.ev.metric(t, X)

    def metric_g_dg(self, t, X):
        return self.ev.metric_g_dg(t, X)


def _rhs(provider, y):
    x = y[0:4]; k = y[4:8]; e1 = y[8:12]; e2 = y[12:16]; u = y[16:20]
    D = y[20:24].reshape(2, 2); P = y[24:28].reshape(2, 2)
    g, dg, ddg = provider.metric(x[0], x[1:])
    Gam = christoffel(g, dg)
    dk = -np.einsum('abc,b,c->a', Gam, k, k)
    de1 = -np.einsum('abc,b,c->a', Gam, k, e1)
    de2 = -np.einsum('abc,b,c->a', Gam, k, e2)
    du = -np.einsum('abc,b,c->a', Gam, k, u)
    Rlow = curv.curvature(g, dg, ddg)["Rlow"]
    T = np.array([[np.einsum('abcd,a,b,c,d', Rlow, k, e1, k, e1),
                   np.einsum('abcd,a,b,c,d', Rlow, k, e1, k, e2)],
                  [np.einsum('abcd,a,b,c,d', Rlow, k, e2, k, e1),
                   np.einsum('abcd,a,b,c,d', Rlow, k, e2, k, e2)]])
    dy = np.empty(28)
    dy[0:4] = k; dy[4:8] = dk; dy[8:12] = de1; dy[12:16] = de2
    dy[16:20] = du
    dy[20:24] = P.ravel()
    dy[24:28] = (-T @ D).ravel()
    return dy


def _diag(provider, y):
    x = y[0:4]; k = y[4:8]; e1 = y[8:12]; e2 = y[12:16]; u = y[16:20]
    g, _dg = provider.metric_g_dg(x[0], x[1:])
    return dict(
        kk=float(k @ g @ k), e1k=float(e1 @ g @ k), e2k=float(e2 @ g @ k),
        e1u=float(e1 @ g @ u), e2u=float(e2 @ g @ u),
        e1e2=float(e1 @ g @ e2), e1e1=float(e1 @ g @ e1),
        e2e2=float(e2 @ g @ e2), uu=float(u @ g @ u), ku=float(k @ g @ u))


def run_ray(provider, axis, sign, vertex_X=None, t0=TI,
            nsteps=NSTEPS, lams=LAMS):
    if vertex_X is None:
        vertex_X = CENTER
    g, _dg, _ddg = provider.metric(t0, vertex_X)
    e = curv.tetrad(g)
    a, b = (axis + 1) % 3, (axis + 2) % 3
    y = np.zeros(28)
    y[0:4] = np.concatenate([[t0], vertex_X])
    y[4:8] = e[0] + sign * e[axis + 1]
    y[8:12] = e[a + 1]
    y[12:16] = e[b + 1]
    y[16:20] = e[0]
    y[24:28] = np.eye(2).ravel()
    h = max(lams) / nsteps
    rec_at = {int(round(l / h)): l for l in lams}
    samples = {}
    for i in range(1, nsteps + 1):
        k1 = _rhs(provider, y)
        k2 = _rhs(provider, y + h / 2 * k1)
        k3 = _rhs(provider, y + h / 2 * k2)
        k4 = _rhs(provider, y + h * k3)
        y = y + h * (k1 + 2 * k2 + 2 * k3 + k4) / 6
        if i in rec_at:
            lam = rec_at[i]
            D = y[20:24].reshape(2, 2)
            det = float(np.linalg.det(D))
            Dl = D / lam
            samples[f"{lam}"] = dict(
                lam=lam, D=D.tolist(), det=det,
                p=float(0.5 * np.log(det / lam ** 2)),
                q=float((Dl[0, 0] - Dl[1, 1]) / 2),
                r=float((Dl[0, 1] + Dl[1, 0]) / 2),
                diag=_diag(provider, y),
                x_end=y[0:4].tolist())
    return dict(axis=axis, axis_name="xyz"[axis], sign=sign, t0=t0,
                vertex_X=np.asarray(vertex_X, float).tolist(),
                nsteps=nsteps, samples=samples)


def ladder_estimates(ray_plus, ray_minus):
    """Even/odd decomposition and L->0 estimates per axis from a
    +/- ray pair. p_even/lambda^2 and q_even/lambda^2, r_even/lambda^2
    are fit linearly in lambda^2 (3 ladder points, exact-ish) and also
    by 2-point (smallest pair) extrapolation; spread = uncertainty."""
    out = {}
    for key in ("p", "q", "r"):
        rows = []
        for lam in LAMS:
            sp = ray_plus["samples"][f"{lam}"]
            sm = ray_minus["samples"][f"{lam}"]
            ev = 0.5 * (sp[key] + sm[key])
            od = 0.5 * (sp[key] - sm[key])
            rows.append((lam, ev, od))
        xs = np.array([r[0] ** 2 for r in rows])
        ys = np.array([r[1] / r[0] ** 2 for r in rows])
        # linear fit in lambda^2 through 3 points (least squares)
        A = np.vstack([np.ones_like(xs), xs]).T
        coef, *_ = np.linalg.lstsq(A, ys, rcond=None)
        # 2-point exact fit on the two smallest lambda
        c2 = np.polyfit(xs[:2], ys[:2], 1)
        out[key] = dict(
            per_lambda=[dict(lam=r[0], even=r[1], odd=r[2],
                             even_over_lam2=r[1] / r[0] ** 2) for r in rows],
            intercept_3pt=float(coef[0]), slope_3pt=float(coef[1]),
            intercept_2pt=float(c2[1]),
            spread=float(abs(coef[0] - c2[1])))
    return out
