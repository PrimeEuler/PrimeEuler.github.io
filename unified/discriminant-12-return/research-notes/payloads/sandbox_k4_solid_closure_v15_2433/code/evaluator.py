#!/usr/bin/env python3
"""Gate 2539: memory-bounded arbitrary-event metric evaluator over
disk-backed coefficient snapshots (snapshots.py).

For an event (t, X) with t strictly inside the snapshot time range
(NO extrapolation), a local stencil of 5 nodes bracketing t is loaded
from disk (only the stencil is held in memory), the Fourier
coefficients are interpolated in time by the Lagrange polynomial
through the stencil, and the metric + first/second derivatives are
evaluated at X with analytic spatial multipliers (iq, -q q) and
polynomial time derivatives (L', L''). Assembly formulas identical to
curv.build_metric_series / the frozen runner's metric reconstruction.
"""
import os, sys
import numpy as np
from math import pi, sqrt
sys.path.insert(0, os.path.dirname(__file__))
from snapshots import load_node

SQ3 = sqrt(3.0)
CENTER = np.array([2 * pi] * 3)
HSLOT = [(0, 0), (1, 1), (2, 2), (0, 1), (0, 2), (1, 2)]
MFIELDS = ("phi", "psi", "Bv", "h")


class DiskEvaluator:
    def __init__(self, snapdir, meta, width=5):
        self.dir = snapdir
        self.N = meta["N"]; self.nt = meta["nt"]
        self.width = width
        N = self.N
        L = 4 * pi
        self.q = np.array(np.meshgrid(
            *([np.fft.fftfreq(N, d=L / N) * 2 * pi] * 3), indexing="ij"))
        self.ts = np.array([float(load_node(snapdir, j)["t"])
                            for j in range(self.nt)])
        self._cache_j = None
        self._cache = None

    # ---------------------------------------------------- stencil load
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
        return self._cache

    def _lagrange(self, t, idx):
        """L_j(t), L'_j(t), L''_j(t) for the stencil nodes."""
        x = self.ts[idx]
        n = len(x)
        L = np.zeros(n); Lp = np.zeros(n); Lpp = np.zeros(n)
        for j in range(n):
            others = [m for m in range(n) if m != j]
            den = np.prod([x[j] - x[m] for m in others])
            # value
            L[j] = np.prod([t - x[m] for m in others]) / den
            # first derivative: sum over omitted factor
            s1 = 0.0
            for a in others:
                s1 += np.prod([t - x[m] for m in others if m != a]) / den
            Lp[j] = s1
            # second derivative: sum over omitted pairs
            s2 = 0.0
            for a in others:
                for b in others:
                    if b <= a:
                        continue
                    s2 += np.prod([t - x[m] for m in others
                                   if m != a and m != b]) / den
            Lpp[j] = 2.0 * s2
        return L, Lp, Lpp

    def _field_series(self, t, idx, nodes):
        """Interpolated coefficients and time derivatives for the
        metric fields at time t."""
        L, Lp, Lpp = self._lagrange(t, idx)
        out = {}
        for f in MFIELDS:
            C = [nodes[s][f] for s in range(len(idx))]
            out[f] = tuple(sum(w[s] * C[s] for s in range(len(idx)))
                           for w in (L, Lp, Lpp))
        out["hom"] = tuple(sum(w[s] * float(nodes[s]["hom_u"])
                               for s in range(len(idx)))
                           for w in (L, Lp, Lpp))
        out["sh"] = tuple(sum(w[s] * np.array(nodes[s]["sh"])
                              for s in range(len(idx)))
                          for w in (L, Lp, Lpp))
        return out

    # ------------------------------------------------------ evaluation
    def metric_g_dg(self, t, X):
        """(g, dg) only -- for geodesic integration (skips ddg dots)."""
        idx, nodes = self._stencil(t)
        FS = self._field_series(t, idx, nodes)
        q = self.q
        phase = np.exp(1j * sum(q[j] * X[j] for j in range(3)))
        qf = [q[j].ravel() for j in range(3)]
        ph = phase.ravel()

        def ev(C, mult=None):
            cc = C.ravel() if mult is None else C.ravel() * mult
            return float(np.dot(cc, ph).real)

        def fv(Ctriple):
            C0, Ct, _Ctt = Ctriple
            return (ev(C0), ev(Ct), [ev(C0, 1j * qf[i]) for i in range(3)])

        phi = fv(FS["phi"]); psi = fv(FS["psi"])
        Bv = [fv(tuple(FS["Bv"][k][i] for k in range(3))) for i in range(3)]
        hh = [[fv(tuple(FS["h"][k][i, j] for k in range(3)))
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
        """Return (g, dg, ddg) at event (t, X), X in FFT frame
        (X = CENTER + delta), curv.py layout."""
        idx, nodes = self._stencil(t)
        FS = self._field_series(t, idx, nodes)
        q = self.q
        phase = np.exp(1j * sum(q[j] * X[j] for j in range(3)))
        qf = [q[j].ravel() for j in range(3)]
        ph = phase.ravel()

        def ev(C, mult=None):
            cc = C.ravel() if mult is None else C.ravel() * mult
            return float(np.dot(cc, ph).real)

        def field_vals(Ctriple):
            C0, Ct, Ctt = Ctriple
            v = ev(C0); vt = ev(Ct); vtt = ev(Ctt)
            vx = [ev(C0, 1j * qf[i]) for i in range(3)]
            vtx = [ev(Ct, 1j * qf[i]) for i in range(3)]
            vxx = [ev(C0, -qf[i] * qf[j]) for (i, j) in HSLOT]
            return (v, vt, vtt, vx, vtx, vxx)

        phi = field_vals(FS["phi"]); psi = field_vals(FS["psi"])
        Bv = [field_vals(tuple(FS["Bv"][k][i] for k in range(3)))
              for i in range(3)]
        hh = [[field_vals(tuple(FS["h"][k][i, j] for k in range(3)))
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
