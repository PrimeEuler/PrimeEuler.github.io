#!/usr/bin/env python3
"""Mixed-curvature extraction (gates 2579-2582): from full curvature
(curv.py Route A, full nonlinear) at an event, in a declared tetrad
(columns of T), build
  M_ik = -eps_iab R_{ab0k}/2          (tetrad components)
  B_ki = +eps_iab C_{k0ab}/2          (magnetic Weyl, STF)
  Ric_0j                              (Ricci momentum flux)
and check the gate-2580 identity M = B^T + eps_ikj Ric_0j/2.
Conventions: metric -+++, eps_xyz=+1, R^a_bmn as in curv.py / the
entry. Calibrated on the gate-2581 synthetic controls."""
import sys
import numpy as np

sys.path.insert(0, "/home/hatch/workspace/d12/lane_b/sandbox/runs/"
                   "2026-12-12-v152431-solid-closure/work")
from curv import curvature  # noqa: E402

EPS = np.zeros((3, 3, 3))
for i, j, k in [(0, 1, 2), (1, 2, 0), (2, 0, 1)]:
    EPS[i, j, k] = 1; EPS[i, k, j] = -1


def extract_M(g, dg, ddg, T):
    """T: 4x4 tetrad matrix (columns = tetrad vectors in coords)."""
    cur = curvature(g, dg, ddg)
    Rlow, Ric, C = cur["Rlow"], cur["Ric"], cur["C"]
    Rt = np.einsum('am,bn,cr,ds,mnrs->abcd', T, T, T, T, Rlow)
    Ct = np.einsum('am,bn,cr,ds,mnrs->abcd', T, T, T, T, C)
    Rict = T.T @ Ric @ T
    M = np.zeros((3, 3)); B = np.zeros((3, 3))
    for k in range(3):
        M[:, k] = -0.5 * np.einsum('iab,ab->i', EPS,
                                   Rt[1:, 1:, 0, k + 1])
        B[k, :] = 0.5 * np.einsum('iab,ab->i', EPS,
                                  Ct[k + 1, 0, 1:, 1:])
    Ric0 = Rict[0, 1:]
    ident = B.T + 0.5 * np.einsum('ikj,j->ik', EPS, Ric0)
    return dict(M=M, B=B, Ric0=Ric0,
                identity_resid=float(np.max(np.abs(M - ident))),
                Rsc=cur["Rsc"], Ric_tet=Rict,
                B_trace=float(np.trace(B)), M_trace=float(np.trace(M)))


class SyntheticProvider:
    """Gate-2581 control metric: g00=-1-x^T E x,
    g0i=(2/3)[x x (M x)]_i, gij=delta_ij. Local coords (t, x)."""

    def __init__(self, M, E):
        self.M = np.asarray(M, float); self.E = np.asarray(E, float)

    def metric_g_dg(self, t, X):
        x = np.asarray(X, float); M, E = self.M, self.E
        g = np.diag([-1.0, 1.0, 1.0, 1.0])
        g[0, 0] -= x @ E @ x
        A = (2.0 / 3.0) * np.cross(x, M @ x)
        g[0, 1:] = g[1:, 0] = A
        dg = np.zeros((4, 4, 4))
        I3 = np.eye(3)
        for j in range(3):
            dg[j + 1, 0, 0] = -2.0 * (E @ x)[j]
            a = (2.0 / 3.0) * (np.cross(I3[j], M @ x)
                               + np.cross(x, M @ I3[j]))
            dg[j + 1, 0, 1:] = dg[j + 1, 1:, 0] = a
        return g, dg

    def metric_full(self, t, X):
        g, dg = self.metric_g_dg(t, X)
        ddg = np.zeros((4, 4, 4, 4))
        for j in range(3):
            for k in range(3):
                ddg[j + 1, k + 1, 0, 0] = -2.0 * self.E[j, k]
        # A_i = (2/3) eps_ilm M_mn x_l x_n is quadratic in x:
        # d_a d_b A_i = (2/3) sum_m (eps_iam M_mb + eps_ibm M_ma)
        for a in range(3):
            for b in range(3):
                for i in range(3):
                    v = (2.0 / 3.0) * sum(
                        EPS[i, a, m] * self.M[m, b]
                        + EPS[i, b, m] * self.M[m, a] for m in range(3))
                    ddg[a + 1, b + 1, 0, i + 1] = v
                    ddg[a + 1, b + 1, i + 1, 0] = v
        return g, dg, ddg


class SyntheticStraightPath:
    """Gate-2583 straight excursion: t = D s,
    x_pm = +/- (beta D/pi) sin^2(pi s) e_axis."""

    def __init__(self, beta, sign, D=0.06, axis=1):
        self.beta = beta; self.sign = sign; self.D = D
        self.axis = axis

    def t_of_s(self, s):
        return self.D * s

    def dtds(self, s):
        return self.D

    def X_of_s(self, s):
        x = np.zeros(3)
        x[self.axis] = self.sign * (self.beta * self.D / np.pi) \
            * np.sin(np.pi * s) ** 2
        return x

    def kin(self, s):
        D = self.D
        amp = self.sign * self.beta * self.D / np.pi
        x1 = np.zeros(3); x2 = np.zeros(3)
        x1[self.axis] = amp * np.pi * np.sin(2 * np.pi * s)
        x2[self.axis] = amp * 2 * np.pi ** 2 * np.cos(2 * np.pi * s)
        return D * s, self.X_of_s(s), x1 / D, x2 / D ** 2


class SyntheticPath:
    """Gate-2581 path: t = D s, x = r(sin th, sg (1-cos th), 0),
    r = beta D/(3 pi), th = 2 pi (3 s^2 - 2 s^3)."""

    def __init__(self, beta, sign, D=0.12):
        self.beta = beta; self.sign = sign; self.D = D
        self.r = beta * D / (3 * np.pi)

    def t_of_s(self, s):
        return self.D * s

    def dtds(self, s):
        return self.D

    def X_of_s(self, s):
        th = 2 * np.pi * (3 * s * s - 2 * s ** 3)
        return self.r * np.array([np.sin(th),
                                  self.sign * (1 - np.cos(th)), 0.0])

    def kin(self, s):
        D = self.D
        th = 2 * np.pi * (3 * s * s - 2 * s ** 3)
        dth = 12 * np.pi * s * (1 - s)
        ddth = 12 * np.pi * (1 - 2 * s)
        e = np.array([np.cos(th), self.sign * np.sin(th), 0.0])
        ep = np.array([-np.sin(th), self.sign * np.cos(th), 0.0])
        x1 = self.r * dth * e
        x2 = self.r * (ddth * e + dth ** 2 * ep)
        return D * s, self.X_of_s(s), x1 / D, x2 / D ** 2
