#!/usr/bin/env python3
"""Grid evaluator over disk snapshots: assembled metric + derivatives
on the full N^3 grid at a node, batched full curvature, and the
epsilon-linearized Einstein tensor on the grid. Spatial derivatives
by Fourier multipliers on the snapshot coefficients; time derivatives
by Fornberg differences over a node stencil of the coefficients
(differentiate-then-IFFT). Conventions identical to curv.py / the
verified v15.2403 optics evaluation.
Array layouts: g [...,m,n]; dg [...,a,m,n]; ddg [...,a,b,m,n]."""
import os, sys
import numpy as np
from math import pi, sqrt
sys.path.insert(0, os.path.dirname(__file__))
from curv import fd_weights
from snapshots import load_node

SQ3 = sqrt(3.0)


def ifft_grid(coeff):
    N = coeff.shape[-1]
    return np.fft.ifftn(N ** 3 * coeff, axes=(-3, -2, -1)).real


class GridSnap:
    def __init__(self, snapdir, meta):
        self.dir = snapdir
        self.N = meta["N"]; self.nt = meta["nt"]
        N = self.N
        L = 4 * pi
        self.q = np.array(np.meshgrid(
            *([np.fft.fftfreq(N, d=L / N) * 2 * pi] * 3), indexing="ij"))
        self._ts = None

    def times(self):
        if self._ts is None:
            self._ts = np.array([float(load_node(self.dir, j)["t"])
                                 for j in range(self.nt)])
        return self._ts

    def stencil(self, j0, width=7):
        """field -> (C0, Ct, Ctt) coefficient arrays at node j0."""
        ts = self.times(); n = self.nt
        w = min(width, n if n % 2 == 1 else n - 1)
        lo = min(max(0, j0 - w // 2), n - w)
        idx = list(range(lo, lo + w))
        _, W = fd_weights(ts, j0, w, m=2)
        nodes = [load_node(self.dir, j) for j in idx]
        jc = idx.index(j0)
        out = {}
        for f in ("phi", "psi", "Bv", "h", "P", "Pdot", "f", "fdot"):
            trip = (nodes[jc][f],
                    sum(W[1][s] * nodes[s][f] for s in range(len(idx))),
                    sum(W[2][s] * nodes[s][f] for s in range(len(idx))))
            if f == "Bv":
                out[f] = [(trip[0][i], trip[1][i], trip[2][i])
                          for i in range(3)]
            elif f == "h":
                out[f] = [[(trip[0][i, j], trip[1][i, j], trip[2][i, j])
                           for j in range(3)] for i in range(3)]
            else:
                out[f] = trip
        out["hom"] = tuple(
            float(sum(W[k][s] * float(nodes[s]["hom_u"])
                      for s in range(len(idx)))) if k else
            float(nodes[jc]["hom_u"]) for k in range(3))
        out["sh"] = tuple(
            sum(W[k][s] * np.array(nodes[s]["sh"]) for s in range(len(idx)))
            if k else np.array(nodes[jc]["sh"]) for k in range(3))
        out["t"] = float(ts[j0])
        return out

    def _F(self, C):
        """Coefficient triple -> derivative tuple of grid arrays:
        (v, vt, vtt, vx[3], vtx[3], vxx[6] with (i,j) in HSLOT order)."""
        C0, Ct, Ctt = C
        q = self.q
        v = ifft_grid(C0); vt = ifft_grid(Ct); vtt = ifft_grid(Ctt)
        vx = [ifft_grid(1j * q[i] * C0) for i in range(3)]
        vtx = [ifft_grid(1j * q[i] * Ct) for i in range(3)]
        pairs = [(0, 0), (1, 1), (2, 2), (0, 1), (0, 2), (1, 2)]
        vxx = [ifft_grid(-q[i] * q[j] * C0) for (i, j) in pairs]
        return (v, vt, vtt, vx, vtx, vxx)

    def metric_grids(self, j0, scale=1.0, width=7):
        sc = self.stencil(j0, width)
        t = sc["t"]; a = t / SQ3; ad = 1.0 / SQ3
        N = self.N; shp = (N, N, N)
        phi = self._F(sc["phi"]); psi = self._F(sc["psi"])
        Bv = [self._F(sc["Bv"][i]) for i in range(3)]
        hh = [[self._F(sc["h"][i][j]) for j in range(3)] for i in range(3)]
        hom = sc["hom"]; sh = sc["sh"]
        s = scale
        Z = np.zeros(shp)

        def H(i, j, part):
            """H_ij derivative tuple element: part in
            0 v, 1 vt, 2 vtt, 3 vx, 4 vtx, 5 vxx."""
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
                return (-1 - 2 * s * phi[0], -2 * s * phi[1], -2 * s * phi[2],
                        [-2 * s * x for x in phi[3]],
                        [-2 * s * x for x in phi[4]],
                        [-2 * s * x for x in phi[5]])
            if mu == 0 or nu == 0:
                f = Bv[(nu if mu == 0 else mu) - 1]
                return (-a * s * f[0],
                        -s * (ad * f[0] + a * f[1]),
                        -s * (2 * ad * f[1] + a * f[2]),
                        [-a * s * x for x in f[3]],
                        [-s * (ad * f[3][m] + a * f[4][m]) for m in range(3)],
                        [-a * s * x for x in f[5]])
            i, j = mu - 1, nu - 1
            d = 1.0 if i == j else 0.0
            H0, H1, H2 = H(i, j, 0), H(i, j, 1), H(i, j, 2)
            Hx, Htx, Hxx = H(i, j, 3), H(i, j, 4), H(i, j, 5)
            return (a * a * (d + s * H0),
                    2 * a * ad * (d + s * H0) + a * a * s * H1,
                    2 * ad * ad * (d + s * H0) + 4 * a * ad * s * H1
                    + a * a * s * H2,
                    [a * a * s * x for x in Hx],
                    [2 * a * ad * s * Hx[m] + a * a * s * Htx[m]
                     for m in range(3)],
                    [a * a * s * x for x in Hxx])

        g = np.zeros(shp + (4, 4)); dg = np.zeros(shp + (4, 4, 4))
        ddg = np.zeros(shp + (4, 4, 4, 4))
        pairs = [(0, 0), (1, 1), (2, 2), (0, 1), (0, 2), (1, 2)]
        for mu in range(4):
            for nu in range(4):
                v, vt, vtt, vx, vtx, vxx = comp(mu, nu)
                g[..., mu, nu] = v
                dg[..., 0, mu, nu] = vt
                ddg[..., 0, 0, mu, nu] = vtt
                for m in range(3):
                    dg[..., m + 1, mu, nu] = vx[m]
                    ddg[..., 0, m + 1, mu, nu] = vtx[m]
                    ddg[..., m + 1, 0, mu, nu] = vtx[m]
                for si, (i1, j1) in enumerate(pairs):
                    ddg[..., i1 + 1, j1 + 1, mu, nu] = vxx[si]
                    ddg[..., j1 + 1, i1 + 1, mu, nu] = vxx[si]
        return dict(g=g, dg=dg, ddg=ddg, t=t)

    def pi_grids(self, j0):
        nd = load_node(self.dir, j0)
        q = self.q
        ddphi = np.zeros((self.N,) * 3 + (4, 3))
        P, Pd, f, fd = nd["P"], nd["Pdot"], nd["f"], nd["fdot"]
        for I in range(3):
            ddphi[..., 0, I] = ifft_grid(1j * q[I] * Pd) - ifft_grid(fd[I])
            for i in range(3):
                ddphi[..., i + 1, I] = ifft_grid(-q[i] * q[I] * P) \
                    - ifft_grid(1j * q[i] * f[I])
        return ddphi


def curvature_grid(g, dg, ddg):
    """Batched full curvature; same formulas as curv.curvature."""
    ginv = np.linalg.inv(g)
    dginv = -np.einsum("...rm,...lmn,...ns->...lrs", ginv, dg, ginv)
    # term[...,s,m,n] = dg[m,n,s] + dg[n,m,s] - dg[s,m,n]
    nd = len(g.shape) - 2
    tax = list(range(nd))
    # term[...,s,m,n] = dg[m,n,s] + dg[n,m,s] - dg[s,m,n]  (dg[a,m,n])
    B1 = np.transpose(dg, tax + [nd + 2, nd + 0, nd + 1])
    B2 = np.transpose(dg, tax + [nd + 2, nd + 1, nd + 0])
    term = B1 + B2 - dg
    Gam = 0.5 * np.einsum("...rs,...smn->...rmn", ginv, term)
    # dterm[...,l,s,m,n] = ddg[l,m,n,s] + ddg[l,n,m,s] - ddg[l,s,m,n]
    T1 = np.transpose(ddg, tax + [nd + 0, nd + 3, nd + 1, nd + 2])
    T2 = np.transpose(ddg, tax + [nd + 0, nd + 3, nd + 2, nd + 1])
    dterm = T1 + T2 - ddg
    dGam = 0.5 * (np.einsum("...lrs,...smn->...lrmn", dginv, term)
                  + np.einsum("...rs,...lsmn->...lrmn", ginv, dterm))
    R1 = np.transpose(dGam, tax + [nd + 1, nd + 3, nd + 0, nd + 2])
    R2 = np.transpose(dGam, tax + [nd + 1, nd + 3, nd + 2, nd + 0])
    R = R1 - R2 + np.einsum("...rml,...lns->...rsmn", Gam, Gam) \
        - np.einsum("...rnl,...lms->...rsmn", Gam, Gam)
    Rlow = np.einsum("...rx,...xsmn->...rsmn", g, R)
    Ric = np.einsum("...rsrn->...sn", R)
    Rsc = np.einsum("...mn,...mn", ginv, Ric)
    return dict(R=R, Rlow=Rlow, Ric=Ric, Rsc=Rsc)


def einstein_grid(mg):
    c = curvature_grid(mg["g"], mg["dg"], mg["ddg"])
    return c["Ric"] - 0.5 * c["Rsc"][..., None, None] * mg["g"]


def delta_G_grid(gs, j0, eps=1e-3, width=7):
    Gp = einstein_grid(gs.metric_grids(j0, scale=eps, width=width))
    Gm = einstein_grid(gs.metric_grids(j0, scale=-eps, width=width))
    return (Gp - Gm) / (2 * eps)
