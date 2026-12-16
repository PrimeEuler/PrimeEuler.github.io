#!/usr/bin/env python3
"""Gate 2534/2535 evaluator: independent full curvature of the frozen
v15.1347 K4 metric (archived source bc093a84, runner pipeline v15.2405).

Method (additive; frozen sources untouched):
- Drive runner_core.run() with an on_step collector that evaluates the
  reconstructed Fourier fields (phi, psi, Bv, h[0]) and homogeneous
  (hom_u, sh[0]) AT FIXED TEST POINTS ONLY, with analytic spatial
  derivative multipliers (i q_a, -q_a q_b). Point sampling at every RK
  step -> tiny memory; no full-grid spline history (avoids the
  v15.2403 N48/nt25 OOM mode).
- Assemble the physical metric time series g(t_j) at each point, then
  time derivatives by Fornberg finite differences on the uniform t
  grid (route A) and by CubicSpline differentiation (route B,
  independent implementation) -- cross-checked.
- Riemann per handoff convention (signature -+++):
  R^rho_{sig mu nu} = d_mu Gamma^rho_{nu sig} - d_nu Gamma^rho_{mu sig}
    + Gamma^rho_{mu lam} Gamma^lam_{nu sig}
    - Gamma^rho_{nu lam} Gamma^lam_{mu sig}
  Ricci R_{sig nu} = R^rho_{sig rho nu}; Weyl by trace subtraction.
- Linearized-in-h mode: Christoffels from dh with background inverse,
  Gamma-Gamma terms dropped (isolates the O(A_EM^2) response).
- Tetrad: unit normal to t=const slices first, then spatial
  coordinate axes Gram-Schmidt orthonormalized in declared order
  x, y, z. ALL tensors (Riemann, Ricci, Weyl, source) in that frame.
Coordinates: archived (t, x); g00 lapse ~ 1 (t = background proper
time of comoving observers), a(t) = t/sqrt(3). Points are FFT-frame
X = (2pi,2pi,2pi) + delta, delta the comoving displacement from the
source center (evaluation identical to the verified v15.2403 optics).
"""
import json, os, sys
import numpy as np
from math import pi, sqrt
from scipy.interpolate import CubicSpline

SQ3 = sqrt(3.0)
CENTER = np.array([2 * pi] * 3)
POINTS = {"origin": np.zeros(3), "offcenter": np.array([.5, 0., 0.]),
          "generic": np.array([.3, .4, .2])}
# field slots: 0 phi, 1 psi, 2..4 Bv_i, 5..10 h_(00,11,22,01,02,12) spatial idx
HSLOT = [(0, 0), (1, 1), (2, 2), (0, 1), (0, 2), (1, 2)]
NF = 11

# ---------------------------------------------------------------- FD weights
def fornberg(x, x0, m):
    """FD weights W[k, j]: sum_j W[k,j] f(x_j) = f^{(k)}(x0), k=0..m.
    Solves the moment (Vandermonde) system in the shifted/scaled
    variable u = (x - x0)/h, which is well conditioned for the small
    stencils used here (width <= 9)."""
    from math import factorial
    n = len(x)
    h = max(abs(x[-1] - x[0]) / max(n - 1, 1), 1e-300)
    u = (x - x0) / h
    V = np.vander(u, n, increasing=True).T          # V[p, j] = u_j^p
    W = np.zeros((m + 1, n))
    for k in range(m + 1):
        rhs = np.zeros(n); rhs[k] = factorial(k)
        W[k] = np.linalg.solve(V, rhs) / h ** k
    return W

def fd_weights(ts, j0, width, m=2):
    """Stencil indices and weights for derivatives at ts[j0]."""
    n = len(ts)
    lo = min(max(0, j0 - width // 2), n - width)
    idx = np.arange(lo, lo + width)
    W = fornberg(ts[idx], ts[j0], m)
    return idx, W

# ---------------------------------------------------------------- collector
class PointCollector:
    """on_step callback: point samples of fields + spatial derivatives."""
    def __init__(self, grid_out):
        self.grid_out = grid_out
        self.ready = False
        self.steps = []          # per step: dict of arrays
        self.max_imag = 0.0

    def _init(self):
        g = self.grid_out
        q = g["q"]
        self.qf = [q[j].ravel() for j in range(3)]
        self.pts = {}
        for name, d in POINTS.items():
            X = CENTER + d
            phase = np.exp(1j * sum(self.qf[j] * X[j] for j in range(3)))
            self.pts[name] = phase
        self.ready = True

    def __call__(self, t, phi, psi, Bv, h0, hom_u, sh0):
        if not self.ready:
            self._init()
        fields = [phi.ravel(), psi.ravel()] + [Bv[i].ravel() for i in range(3)] \
            + [h0[a, b].ravel() for (a, b) in HSLOT]
        rec = {"t": float(t), "hom_u": float(hom_u),
               "sh": [float(v) for v in sh0], "pts": {}}
        for name, phase in self.pts.items():
            F0 = np.empty(NF); F1 = np.empty((NF, 3)); F2 = np.empty((NF, 6))
            for fi, c in enumerate(fields):
                v = np.dot(c, phase)
                F0[fi] = v.real
                self.max_imag = max(self.max_imag, abs(v.imag))
                for a in range(3):
                    w = np.dot(c * (1j * self.qf[a]), phase)
                    F1[fi, a] = w.real
                    self.max_imag = max(self.max_imag, abs(w.imag))
                for s, (a, b) in enumerate(HSLOT):
                    w = np.dot(c * (-self.qf[a] * self.qf[b]), phase)
                    F2[fi, s] = w.real
                    self.max_imag = max(self.max_imag, abs(w.imag))
            rec["pts"][name] = (F0, F1, F2)
        self.steps.append(rec)

# ------------------------------------------------------- metric series build
def build_metric_series(col):
    """Return per-point dict with ts and assembled metric arrays:
    G[j,10], GX[j,10,3], GXX[j,10,6] (spatial derivs), component order
    (00,01,02,03,11,22,33,12,13,23) with spatial axes 0..2 -> mu 1..3."""
    ts = np.array([s["t"] for s in col.steps])
    out = {}
    for name in POINTS:
        n = len(ts)
        G = np.zeros((n, 10)); GX = np.zeros((n, 10, 3)); GXX = np.zeros((n, 10, 6))
        for j, s in enumerate(col.steps):
            F0, F1, F2 = s["pts"][name]
            a = s["t"] / SQ3
            hom = s["hom_u"]; sh = np.array(s["sh"])
            phi, psi = F0[0], F0[1]
            Bv = F0[2:5]
            hh = np.zeros((3, 3))
            for sidx, (i1, i2) in enumerate(HSLOT):
                hh[i1, i2] = hh[i2, i1] = F0[5 + sidx]
            # Hij (perturbation of spatial metric / a^2): -2 psi I + h + diag(2hom+2sh)
            H = -2 * psi * np.eye(3) + hh
            for i1 in range(3):
                H[i1, i1] += 2 * hom + 2 * sh[i1]
            g = np.zeros((4, 4))
            g[0, 0] = -1 - 2 * phi
            for i1 in range(3):
                g[0, i1 + 1] = g[i1 + 1, 0] = -a * Bv[i1]
                for i2 in range(3):
                    g[i1 + 1, i2 + 1] = a * a * ((1.0 if i1 == i2 else 0.0) + H[i1, i2])
            comp = [(0, 0), (0, 1), (0, 2), (0, 3), (1, 1), (2, 2), (3, 3),
                    (1, 2), (1, 3), (2, 3)]
            for ci, (mu, nu) in enumerate(comp):
                G[j, ci] = g[mu, nu]
            # spatial derivatives
            dphi, dpsi = F1[0], F1[1]
            dBv = F1[2:5]                       # (3 fields, 3 derivs)
            dh = np.zeros((3, 3, 3))            # dh[i1,i2, deriv]
            for sidx, (i1, i2) in enumerate(HSLOT):
                dh[i1, i2] = dh[i2, i1] = F1[5 + sidx]
            ddphi, ddpsi = F2[0], F2[1]
            ddBv = F2[2:5]
            ddh = np.zeros((3, 3, 6))
            for sidx, (i1, i2) in enumerate(HSLOT):
                ddh[i1, i2] = ddh[i2, i1] = F2[5 + sidx]
            for ci, (mu, nu) in enumerate(comp):
                for a1 in range(3):
                    if mu == 0 and nu == 0:
                        GX[j, ci, a1] = -2 * dphi[a1]
                    elif mu == 0:
                        GX[j, ci, a1] = -a * dBv[nu - 1, a1]
                    else:
                        dH = -2 * dpsi[a1] * (1.0 if mu == nu else 0.0) + dh[mu - 1, nu - 1, a1]
                        GX[j, ci, a1] = a * a * dH
                for sidx, (a1, b1) in enumerate(HSLOT):
                    if mu == 0 and nu == 0:
                        GXX[j, ci, sidx] = -2 * ddphi[sidx]
                    elif mu == 0:
                        GXX[j, ci, sidx] = -a * ddBv[nu - 1, sidx]
                    else:
                        ddH = -2 * ddpsi[sidx] * (1.0 if mu == nu else 0.0) + ddh[mu - 1, nu - 1, sidx]
                        GXX[j, ci, sidx] = a * a * ddH
        out[name] = dict(ts=ts, G=G, GX=GX, GXX=GXX)
    return out

COMP = [(0, 0), (0, 1), (0, 2), (0, 3), (1, 1), (2, 2), (3, 3),
        (1, 2), (1, 3), (2, 3)]

def metric_at(series, j0, route="A", width=7):
    """Assemble g, dg[alpha,mu,nu], ddg[alpha,beta,mu,nu] at step j0.
    alpha=0 is t. Route A: Fornberg FD in t. Route B: CubicSpline in t."""
    ts, G, GX, GXX = series["ts"], series["G"], series["GX"], series["GXX"]
    n = len(ts)
    w = min(width, n if n % 2 == 1 else n - 1)
    idx, W = fd_weights(ts, j0, w, m=2)
    g = np.zeros((4, 4)); dg = np.zeros((4, 4, 4)); ddg = np.zeros((4, 4, 4, 4))
    for ci, (mu, nu) in enumerate(COMP):
        g[mu, nu] = g[nu, mu] = G[j0, ci]
        if route == "A":
            d1 = W[1] @ G[idx, ci]
            d2 = W[2] @ G[idx, ci]
            d1x = np.array([W[1] @ GX[idx, ci, a1] for a1 in range(3)])
        else:
            spl = CubicSpline(ts, G[:, ci])
            d1 = float(spl(ts[j0], 1)); d2 = float(spl(ts[j0], 2))
            d1x = np.array([float(CubicSpline(ts, GX[:, ci, a1])(ts[j0], 1))
                            for a1 in range(3)])
        dg[0, mu, nu] = dg[0, nu, mu] = d1
        ddg[0, 0, mu, nu] = ddg[0, 0, nu, mu] = d2
        for a1 in range(3):
            dg[a1 + 1, mu, nu] = dg[a1 + 1, nu, mu] = GX[j0, ci, a1]
            ddg[0, a1 + 1, mu, nu] = ddg[a1 + 1, 0, mu, nu] = d1x[a1]
            ddg[0, a1 + 1, nu, mu] = ddg[a1 + 1, 0, nu, mu] = d1x[a1]
        for sidx, (a1, b1) in enumerate(HSLOT):
            v = GXX[j0, ci, sidx]
            ddg[a1 + 1, b1 + 1, mu, nu] = v
            ddg[b1 + 1, a1 + 1, mu, nu] = v
            ddg[a1 + 1, b1 + 1, nu, mu] = v
            ddg[b1 + 1, a1 + 1, nu, mu] = v
    return g, dg, ddg

# ---------------------------------------------------------------- curvature
def curvature(g, dg, ddg, linearized_bg=None):
    """Full (or linearized) Riemann/Ricci/Weyl from metric + derivatives.
    dg[alpha,mu,nu] = d_alpha g_{mu nu}; ddg[alpha,beta,mu,nu]."""
    ginv = np.linalg.inv(g)
    if linearized_bg is not None:
        ginv_b, dg_b, ddg_b = linearized_bg[:3]
        GamBG = linearized_bg[3] if len(linearized_bg) > 3 else np.zeros((4, 4, 4))
        Rbg = linearized_bg[4] if len(linearized_bg) > 4 else np.zeros((4, 4, 4, 4))
        g_low = np.linalg.inv(ginv_b)
        # delta-Gamma (tensor) from dh with background inverse, then
        # R = R_bg + (background-covariant derivatives of delta-Gamma):
        # the connection terms are LINEAR in h and are required for the
        # correct linearization about a curved (FLRW) background.
        dh = dg - dg_b
        ddh = ddg - ddg_b
        Gam = np.zeros((4, 4, 4))       # Gam[rho,mu,nu] = delta Gamma
        dGam = np.zeros((4, 4, 4, 4))   # dGam[lam,rho,mu,nu] = nabla_bg delta Gamma
        for rho in range(4):
            for mu in range(4):
                for nu in range(4):
                    Gam[rho, mu, nu] = 0.5 * sum(
                        ginv_b[rho, s] * (dh[mu, nu, s] + dh[nu, mu, s] - dh[s, mu, nu])
                        for s in range(4))
                    for lam in range(4):
                        cov = 0.5 * sum(
                            ginv_b[rho, s] * (ddh[lam, mu, nu, s] + ddh[lam, nu, mu, s]
                                              - ddh[lam, s, mu, nu]) for s in range(4))
                        cov += sum(GamBG[rho, lam, tau] * Gam[tau, mu, nu]
                                   - GamBG[tau, lam, mu] * Gam[rho, tau, nu]
                                   - GamBG[tau, lam, nu] * Gam[rho, mu, tau]
                                   for tau in range(4))
                        dGam[lam, rho, mu, nu] = cov
        R = Rbg.copy()                  # R[rho,sig,mu,nu] = R^rho_{sig mu nu}
        for rho in range(4):
            for sig in range(4):
                for mu in range(4):
                    for nu in range(4):
                        R[rho, sig, mu, nu] += dGam[mu, rho, nu, sig] - dGam[nu, rho, mu, sig]
    else:
        Gam = np.zeros((4, 4, 4))
        dginv = np.zeros((4, 4, 4))     # dginv[lam,rho,sig]
        for lam in range(4):
            dginv[lam] = -ginv @ dg[lam] @ ginv
        dGam = np.zeros((4, 4, 4, 4))
        for rho in range(4):
            for mu in range(4):
                for nu in range(4):
                    Gam[rho, mu, nu] = 0.5 * sum(
                        ginv[rho, s] * (dg[mu, nu, s] + dg[nu, mu, s] - dg[s, mu, nu])
                        for s in range(4))
                    for lam in range(4):
                        dGam[lam, rho, mu, nu] = 0.5 * sum(
                            dginv[lam, rho, s] * (dg[mu, nu, s] + dg[nu, mu, s] - dg[s, mu, nu])
                            + ginv[rho, s] * (ddg[lam, mu, nu, s] + ddg[lam, nu, mu, s]
                                              - ddg[lam, s, mu, nu]) for s in range(4))
        R = np.zeros((4, 4, 4, 4))
        for rho in range(4):
            for sig in range(4):
                for mu in range(4):
                    for nu in range(4):
                        R[rho, sig, mu, nu] = (dGam[mu, rho, nu, sig] - dGam[nu, rho, mu, sig]
                            + sum(Gam[rho, mu, lam] * Gam[lam, nu, sig]
                                  - Gam[rho, nu, lam] * Gam[lam, mu, sig] for lam in range(4)))
    g_use = g if linearized_bg is None else g_low
    ginv_use = ginv if linearized_bg is None else ginv_b
    Rlow = np.einsum("rm,msnv->rsnv", g_use, R)
    Ric = np.einsum("rsrn->sn", R)                    # R_{sig nu} = R^rho_{sig rho nu}
    Rsc = float(np.einsum("mn,mn", ginv_use, Ric))
    C = np.zeros((4, 4, 4, 4))
    for a in range(4):
        for b in range(4):
            for c in range(4):
                for d in range(4):
                    C[a, b, c, d] = Rlow[a, b, c, d] - 0.5 * (
                        g_use[a, c] * Ric[b, d] - g_use[a, d] * Ric[b, c]
                        - g_use[b, c] * Ric[a, d] + g_use[b, d] * Ric[a, c]) \
                        + (Rsc / 6.0) * (g_use[a, c] * g_use[b, d] - g_use[a, d] * g_use[b, c])
    return dict(R=R, Rlow=Rlow, Ric=Ric, Rsc=Rsc, C=C, Gam=Gam)

def background_metric(t):
    """Archived background: g = -dt^2 + a^2 dx^2, a = t/sqrt(3)."""
    a = t / SQ3
    g = np.diag([-1.0, a * a, a * a, a * a])
    dg = np.zeros((4, 4, 4)); ddg = np.zeros((4, 4, 4, 4))
    adot = 1.0 / SQ3
    for i in range(1, 4):
        dg[0, i, i] = 2 * a * adot
        ddg[0, 0, i, i] = 2 * adot * adot
    ginv = np.diag([-1.0, 1 / (a * a), 1 / (a * a), 1 / (a * a)])
    return g, dg, ddg, ginv

def tetrad(g):
    """e[a] = tetrad vector components (a=0 normal, then GS x,y,z)."""
    ginv = np.linalg.inv(g)
    n = -ginv[:, 0] / sqrt(-ginv[0, 0])     # n^mu, unit timelike (n.n=-1)
    legs = [n]
    for i in range(1, 4):
        v = np.zeros(4); v[i] = 1.0
        for e in legs:
            v = v - (v @ g @ e) / (e @ g @ e) * e
        v = v / sqrt(v @ g @ v)
        legs.append(v)
    return np.array(legs)                    # e[a, mu]

def to_tetrad(T4, e):
    return np.einsum("am,bn,cp,ds,mnps->abcd", e, e, e, e, T4)

def to_tetrad2(T2, e):
    return np.einsum("am,bn,mn->ab", e, e, T2)

EPS = np.zeros((3, 3, 3))
EPS[0, 1, 2] = EPS[1, 2, 0] = EPS[2, 0, 1] = 1.0
EPS[0, 2, 1] = EPS[2, 1, 0] = EPS[1, 0, 2] = -1.0

def decompose(Rlow_t, Ric_t, C_t):
    """E^R, E, B and optical O_pm per axis from tetrad tensors."""
    ER = np.zeros((3, 3)); E = np.zeros((3, 3)); B = np.zeros((3, 3))
    for i in range(3):
        for j in range(3):
            ER[i, j] = Rlow_t[i + 1, 0, j + 1, 0]
            E[i, j] = C_t[i + 1, 0, j + 1, 0]
            B[i, j] = 0.5 * sum(EPS[j, k, l] * C_t[i + 1, 0, k + 1, l + 1]
                                for k in range(3) for l in range(3))
    opt = {}
    for k in range(3):
        a, b = (k + 1) % 3, (k + 2) % 3
        res = {}
        for sgn, nm in ((+1, "plus"), (-1, "minus")):
            l = np.zeros(4); l[0] = 1.0; l[k + 1] = sgn
            O = np.zeros((2, 2))
            for ii, A in enumerate((a, b)):
                for jj, Bb in enumerate((a, b)):
                    O[ii, jj] = sum(Rlow_t[A + 1, mu, Bb + 1, nu] * l[mu] * l[nu]
                                    for mu in range(4) for nu in range(4))
            res[nm] = O
        even = 0.5 * (res["plus"] + res["minus"])
        odd = 0.5 * (res["plus"] - res["minus"])
        Ric_ll = {}
        for sgn, nm in ((+1, "plus"), (-1, "minus")):
            l = np.zeros(4); l[0] = 1.0; l[k + 1] = sgn
            Ric_ll[nm] = float(np.einsum("mn,m,n", Ric_t, l, l))
        res.update(even=even, odd=odd, Ric_ll=Ric_ll,
                   trace_plus=float(np.trace(res["plus"])),
                   trace_minus=float(np.trace(res["minus"])))
        opt["xyz"[k]] = res
    return ER, E, B, opt

def identity_checks(R, Rlow, Ric, C, g, ginv_trace=None):
    """Algebraic identity residuals (absolute maxima). ginv_trace:
    inverse metric used for the Weyl trace (background inverse in
    linearized mode, matching the metric C was built with)."""
    chk = {}
    chk["antisym_first_pair"] = float(np.abs(Rlow + np.transpose(Rlow, (1, 0, 2, 3))).max())
    chk["antisym_second_pair"] = float(np.abs(Rlow + np.transpose(Rlow, (0, 1, 3, 2))).max())
    chk["pair_symmetry"] = float(np.abs(Rlow - np.transpose(Rlow, (2, 3, 0, 1))).max())
    # first Bianchi: R_{a[bcd]} = 0
    bia = (Rlow + np.transpose(Rlow, (0, 2, 3, 1)) + np.transpose(Rlow, (0, 3, 1, 2))) / 3.0
    # note: cyclic sum R_{abcd}+R_{acdb}+R_{adbc}
    cyc = Rlow + np.einsum("acdb->abcd", Rlow) + np.einsum("adbc->abcd", Rlow)
    chk["algebraic_bianchi"] = float(np.abs(cyc).max())
    Ric2 = np.einsum("rsrn->sn", R)
    chk["ricci_contraction_consistency"] = float(np.abs(Ric - Ric2).max())
    ginv = np.linalg.inv(g) if ginv_trace is None else ginv_trace
    chk["weyl_trace"] = float(np.abs(np.einsum("ac,abcd->bd", ginv, C)).max())
    return chk


def background_gamma(t):
    """FLRW background Christoffels (a = t/sqrt(3)) and Riemann."""
    Gam = np.zeros((4, 4, 4))
    a = t / SQ3; adot = 1.0 / SQ3
    for i in range(1, 4):
        Gam[0, i, i] = a * adot
        Gam[i, 0, i] = Gam[i, i, 0] = adot / a
    gb, dgb, ddgb, _ = background_metric(t)
    Rbg = curvature(gb, dgb, ddgb)["R"]
    return Gam, Rbg
