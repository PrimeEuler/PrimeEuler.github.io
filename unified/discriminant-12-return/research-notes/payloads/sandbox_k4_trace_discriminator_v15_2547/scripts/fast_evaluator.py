#!/usr/bin/env python3
"""FastEvaluator: mathematically identical re-implementation of the
archived DiskEvaluator (evaluator.py). Same stencil (width 5) and the
SAME Lagrange interpolant: per stencil, the interpolant's shifted-
monomial coefficients are precomputed once (Lagrange basis expanded
about the stencil center), so per-call time interpolation is Horner
evaluation of that identical polynomial; the Fourier multipliers use
one stacked matvec per field component. Assembly formulas copied from
evaluator.py. Differences vs the original are floating-point
summation/evaluation order only; validated against DiskEvaluator in
validate() below (see outputs/fast_eval_validation).
"""
import os
import sys

import numpy as np
from math import pi, sqrt

sys.path.insert(0, "/home/hatch/workspace/d12/lane_b/sandbox/runs/"
                   "2026-12-12-v152436-radar-convergence/work")
from evaluator import DiskEvaluator  # noqa: E402

_NODE_KEYS = ("phi", "psi", "Bv", "h", "hom_u", "sh")


def load_node_light(snapdir, j):
    """Same node data as snapshots.load_node but reads only the keys
    the evaluator uses (the archived loader materializes all 22
    arrays incl. P/Pdot/f/fdot, which no evaluator consumer reads)."""
    z = np.load(os.path.join(snapdir, f"node_{j:04d}.npz"))
    out = {k: z[k] for k in _NODE_KEYS}
    out["t"] = float(z["t"])
    return out


def load_node(snapdir, j):   # local alias used below
    return load_node_light(snapdir, j)

SQ3 = sqrt(3.0)
CENTER = np.array([2 * pi] * 3)
HSLOT = [(0, 0), (1, 1), (2, 2), (0, 1), (0, 2), (1, 2)]
MFIELDS = ("phi", "psi", "Bv", "h")


class FastEvaluator:
    def __init__(self, snapdir, meta, width=5):
        self.dir = snapdir
        self.N = meta["N"]; self.nt = meta["nt"]
        self.width = width
        N = self.N
        L = 4 * pi
        self.q = np.array(np.meshgrid(
            *([np.fft.fftfreq(N, d=L / N) * 2 * pi] * 3), indexing="ij"))
        self.ts = np.array([
            float(np.load(os.path.join(snapdir, f"node_{j:04d}.npz"))["t"])
            for j in range(self.nt)])
        self._cache_j = None
        self._cache = None
        qf = [self.q[j].ravel() for j in range(3)]
        self.QF = np.array(qf)                                # (3, N^3)
        self.QIJ = np.array([qf[i] * qf[j] for (i, j) in HSLOT])  # (6, N^3)
        self.MR = np.vstack([np.ones(N ** 3), self.QIJ])      # (7, N^3)
        self._poly = None

    def _stencil(self, t):
        ts = self.ts
        if t < ts[0] or t > ts[-1]:
            raise ValueError(f"t={t} outside [{ts[0]}, {ts[-1]}]: "
                             "extrapolation refused")
        w = self.width
        j = int(np.searchsorted(ts, t))
        lo = min(max(0, j - w // 2), self.nt - w)
        idx = list(range(lo, lo + w))
        if self._cache_j != idx:
            nodes = [load_node(self.dir, jj) for jj in idx]
            self._cache = (idx, nodes)
            self._cache_j = idx
            self._poly = self._make_poly(idx, nodes)
        return self._cache

    def _make_poly(self, idx, nodes):
        """Per-stencil shifted-monomial coefficients of the SAME
        Lagrange interpolant the archived evaluator uses: for node
        times x_j and center tc, L_j(t) = sum_p CJ[j,p] (t-tc)^p.
        P[f][p] = sum_j CJ[j,p] * C_j (field coefficient arrays);
        likewise hom (scalars) and sh (3-vectors). Computed once per
        stencil; per-call evaluation is Horner in u = t - tc."""
        from numpy.polynomial import polynomial as Pn
        x = self.ts[idx]
        n = len(x)
        tc = float(np.mean(x))
        CJ = np.zeros((n, n))
        for j in range(n):
            others = [x[m] - tc for m in range(n) if m != j]
            den = np.prod([x[j] - x[m] for m in range(n) if m != j])
            CJ[j] = Pn.polyfromroots(others) / den
        P = {}
        for f in MFIELDS:
            C = np.stack([nodes[s][f] for s in range(n)])
            P[f] = np.tensordot(CJ.T, C, axes=(1, 0))   # (n, fieldshape)
        homv = np.array([float(nodes[s]["hom_u"]) for s in range(n)])
        P["hom"] = CJ.T @ homv
        shv = np.stack([np.array(nodes[s]["sh"], float) for s in range(n)])
        P["sh"] = CJ.T @ shv
        return tc, P

    def _field_series(self, t, idx, nodes):
        tc, P = self._poly
        u = t - tc
        out = {}
        for f in MFIELDS:
            Pf = P[f]
            n = Pf.shape[0]
            C0 = Pf[n - 1].copy()
            for p in range(n - 2, -1, -1):
                C0 = C0 * u + Pf[p]
            Ct = (n - 1) * Pf[n - 1]
            for p in range(n - 2, 0, -1):
                Ct = Ct * u + p * Pf[p]
            Ctt = (n - 1) * (n - 2) * Pf[n - 1]
            for p in range(n - 2, 1, -1):
                Ctt = Ctt * u + p * (p - 1) * Pf[p]
            out[f] = (C0, Ct, Ctt)
        Ph = P["hom"]; Ps = P["sh"]
        n = len(Ph)
        h0 = Ph[n - 1]; h1 = (n - 1) * Ph[n - 1]
        h2 = (n - 1) * (n - 2) * Ph[n - 1]
        s0 = Ps[n - 1].copy(); s1 = (n - 1) * Ps[n - 1]
        s2 = (n - 1) * (n - 2) * Ps[n - 1]
        for p in range(n - 2, -1, -1):
            h0 = h0 * u + Ph[p]
            s0 = s0 * u + Ps[p]
            if p >= 1:
                h1 = h1 * u + p * Ph[p]
                s1 = s1 * u + p * Ps[p]
            if p >= 2:
                h2 = h2 * u + p * (p - 1) * Ph[p]
                s2 = s2 * u + p * (p - 1) * Ps[p]
        out["hom"] = (float(h0), float(h1), float(h2))
        out["sh"] = (s0, s1, s2)
        return out

    def _fv(self, C0, Ct, ph):
        """(value, t-deriv, [spatial derivs]) for one field component."""
        z0 = C0.ravel() * ph
        zt = Ct.ravel() * ph
        return (float(z0.real.sum()), float(zt.real.sum()),
                [float(-v) for v in self.QF @ z0.imag])

    def _field_vals(self, C0, Ct, Ctt, ph):
        z0 = C0.ravel() * ph
        zt = Ct.ravel() * ph
        ztt = Ctt.ravel() * ph
        r0 = self.MR @ z0.real
        return (float(r0[0]), float(zt.real.sum()), float(ztt.real.sum()),
                [float(-v) for v in self.QF @ z0.imag],
                [float(-v) for v in self.QF @ zt.imag],
                [float(-r0[1 + s]) for s in range(6)])

    def _phase(self, X):
        phase = np.exp(1j * sum(self.q[j] * X[j] for j in range(3)))
        return phase.ravel()

    def metric_g_dg(self, t, X):
        idx, nodes = self._stencil(t)
        FS = self._field_series(t, idx, nodes)
        ph = self._phase(X)
        phi = self._fv(FS["phi"][0], FS["phi"][1], ph)
        psi = self._fv(FS["psi"][0], FS["psi"][1], ph)
        Bv = [self._fv(FS["Bv"][0][i], FS["Bv"][1][i], ph) for i in range(3)]
        hh = [[self._fv(FS["h"][0][i, j], FS["h"][1][i, j], ph)
               for j in range(3)] for i in range(3)]
        hom = FS["hom"]; sh = FS["sh"]
        a = t / SQ3; ad = 1.0 / SQ3

        def Hv(i, j, part):
            if part < 2:
                v = hh[i][j][part] - (2 * psi[part] if i == j else 0.0)
                if i == j:
                    v = v + 2 * hom[part] + 2 * sh[part][i]
                return v
            return [hh[i][j][2][m] - (2 * psi[2][m] if i == j else 0.0)
                    for m in range(3)]

        g = np.zeros((4, 4)); dg = np.zeros((4, 4, 4))
        g[0, 0] = -1 - 2 * phi[0]
        dg[0, 0, 0] = -2 * phi[1]
        for m in range(3):
            dg[m + 1, 0, 0] = -2 * phi[2][m]
        for i in range(3):
            f = Bv[i]
            g[0, i + 1] = g[i + 1, 0] = -a * f[0]
            dg[0, 0, i + 1] = dg[0, i + 1, 0] = -(ad * f[0] + a * f[1])
            for m in range(3):
                dg[m + 1, 0, i + 1] = dg[m + 1, i + 1, 0] = -a * f[2][m]
        for i in range(3):
            for j in range(3):
                d = 1.0 if i == j else 0.0
                H0, H1, Hx = Hv(i, j, 0), Hv(i, j, 1), Hv(i, j, 2)
                g[i + 1, j + 1] = a * a * (d + H0)
                dg[0, i + 1, j + 1] = 2 * a * ad * (d + H0) + a * a * H1
                for m in range(3):
                    dg[m + 1, i + 1, j + 1] = a * a * Hx[m]
        return g, dg

    def metric(self, t, X):
        idx, nodes = self._stencil(t)
        FS = self._field_series(t, idx, nodes)
        ph = self._phase(X)

        def fv3(triple):
            return self._field_vals(triple[0], triple[1], triple[2], ph)

        phi = fv3(FS["phi"]); psi = fv3(FS["psi"])
        Bv = [fv3(tuple(FS["Bv"][k][i] for k in range(3))) for i in range(3)]
        hh = [[fv3(tuple(FS["h"][k][i, j] for k in range(3)))
               for j in range(3)] for i in range(3)]
        hom = FS["hom"]; sh = FS["sh"]
        a = t / SQ3; ad = 1.0 / SQ3

        def H(i, j, part):
            if part < 3:
                v = hh[i][j][part] - (2 * psi[part] if i == j else 0.0)
                if i == j:
                    v = v + 2 * hom[part] + 2 * sh[part][i]
                return v
            if part == 3:
                return [hh[i][j][3][m] - (2 * psi[3][m] if i == j else 0.0)
                        for m in range(3)]
            if part == 4:
                return [hh[i][j][4][m] - (2 * psi[4][m] if i == j else 0.0)
                        for m in range(3)]
            return [hh[i][j][5][m] - (2 * psi[5][m] if i == j else 0.0)
                    for m in range(6)]

        def comp(mu, nu):
            if mu == 0 and nu == 0:
                return (-1 - 2 * phi[0], -2 * phi[1], -2 * phi[2],
                        [-2 * x for x in phi[3]], [-2 * x for x in phi[4]],
                        [-2 * x for x in phi[5]])
            if mu == 0 or nu == 0:
                f = Bv[(nu if mu == 0 else mu) - 1]
                return (-a * f[0], -(ad * f[0] + a * f[1]),
                        -(2 * ad * f[1] + a * f[2]),
                        [-a * x for x in f[3]],
                        [-(ad * f[3][m] + a * f[4][m]) for m in range(3)],
                        [-a * x for x in f[5]])
            i, j = mu - 1, nu - 1
            d = 1.0 if i == j else 0.0
            H0, H1, H2 = H(i, j, 0), H(i, j, 1), H(i, j, 2)
            Hx, Htx, Hxx = H(i, j, 3), H(i, j, 4), H(i, j, 5)
            return (a * a * (d + H0),
                    2 * a * ad * (d + H0) + a * a * H1,
                    2 * ad * ad * (d + H0) + 4 * a * ad * H1 + a * a * H2,
                    [a * a * x for x in Hx],
                    [2 * a * ad * Hx[m] + a * a * Htx[m] for m in range(3)],
                    [a * a * x for x in Hxx])

        g = np.zeros((4, 4)); dg = np.zeros((4, 4, 4))
        ddg = np.zeros((4, 4, 4, 4))
        for mu in range(4):
            for nu in range(4):
                v, vt, vtt, vx, vtx, vxx = comp(mu, nu)
                g[mu, nu] = v
                dg[0, mu, nu] = vt
                ddg[0, 0, mu, nu] = vtt
                for m in range(3):
                    dg[m + 1, mu, nu] = vx[m]
                    ddg[0, m + 1, mu, nu] = vtx[m]
                    ddg[m + 1, 0, mu, nu] = vtx[m]
                for si, (i1, j1) in enumerate(HSLOT):
                    ddg[i1 + 1, j1 + 1, mu, nu] = vxx[si]
                    ddg[j1 + 1, i1 + 1, mu, nu] = vxx[si]
        return g, dg, ddg


def validate(snapdir, meta, npts=12, seed=2638):
    """Compare FastEvaluator vs archived DiskEvaluator on random events."""
    import time
    rng = np.random.default_rng(seed)
    slow = DiskEvaluator(snapdir, meta, width=5)
    fast = FastEvaluator(snapdir, meta, width=5)
    res = {"snapdir": snapdir, "npts": npts, "max_dg_gdg": 0.0,
           "max_ddg_gdg": 0.0, "max_dg_full": 0.0, "max_ddg_full": 0.0,
           "max_dddg_full": 0.0}
    ts = slow.ts
    t_lo, t_hi = ts[2], ts[-3]
    for _ in range(npts):
        t = float(rng.uniform(t_lo, t_hi))
        X = CENTER + rng.uniform(-0.4, 0.4, size=3)
        g1, d1 = slow.metric_g_dg(t, X)
        g2, d2 = fast.metric_g_dg(t, X)
        res["max_dg_gdg"] = max(res["max_dg_gdg"],
                                float(np.max(np.abs(g1 - g2))))
        res["max_ddg_gdg"] = max(res["max_ddg_gdg"],
                                 float(np.max(np.abs(d1 - d2))))
        G1, D1, DD1 = slow.metric(t, X)
        G2, D2, DD2 = fast.metric(t, X)
        res["max_dg_full"] = max(res["max_dg_full"],
                                 float(np.max(np.abs(G1 - G2))))
        res["max_ddg_full"] = max(res["max_ddg_full"],
                                  float(np.max(np.abs(D1 - D2))))
        res["max_dddg_full"] = max(res["max_dddg_full"],
                                   float(np.max(np.abs(DD1 - DD2))))
    # timing
    t = float(0.5 * (t_lo + t_hi)); X = CENTER.copy()
    t0 = time.time(); slow.metric(t, X); res["slow_metric_s"] = time.time() - t0
    t0 = time.time(); fast.metric(t, X); res["fast_metric_s"] = time.time() - t0
    t0 = time.time(); slow.metric_g_dg(t, X); res["slow_gdg_s"] = time.time() - t0
    t0 = time.time(); fast.metric_g_dg(t, X); res["fast_gdg_s"] = time.time() - t0
    return res
