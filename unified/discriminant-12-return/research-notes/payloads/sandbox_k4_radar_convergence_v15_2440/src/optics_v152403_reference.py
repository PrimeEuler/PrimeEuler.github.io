#!/usr/bin/env python3
"""Sandbox replay runner for Gravity v15.2400 Gate 2522 (v15.1347 optical replay).

Drives runner_core.run() with an on_step callback that, at EVERY time step,
receives the reconstructed Fourier (phi, psi, Bv, h[0]) and homogeneous
(hom_u, sh[0]) and evaluates the Gate 2520 optical quantities on the three
axial rays x_fft = (2pi,2pi,2pi) + chi*e_k, chi = sqrt(3)*ln(t), t_i = 1.

Field evaluation: sum_q coeff * exp(i q.x); derivative multiplier i q_j.
h_ll = -2 phi - 2 Bv_k + h_kk ; h_al = -Bv_a + h_ak  (h_kk = -2 psi + h[0]_kk
+ homogeneous 2 hom_u + 2 sh[0]_k on the diagonal).
A = (h_aa - h_bb)/2 ; G = d_a h_al - d_b h_bl ; H = (d_a^2 - d_b^2) h_ll / 2.
q by-parts (Gate 2520) and q direct (spline derivatives of along-ray A, G),
off-diagonal shear via R_albl, Z via derivative-free formula and via a direct
finite-difference d_eta h_ll integration on the (t, x) ray grid.
"""
import json, os, sys
import numpy as np
from scipy.interpolate import CubicSpline
import runner_core

SQ3 = np.sqrt(3.0)
CENTER = np.array([2 * np.pi] * 3)

def trapz(y, x):
    return float(np.sum((y[1:] + y[:-1]) * 0.5 * np.diff(x)))

def cumtrapz(y, x):
    out = np.zeros_like(y, dtype=float)
    out[1:] = np.cumsum((y[1:] + y[:-1]) * 0.5 * np.diff(x))
    return out

class Collector:
    def __init__(self, nt, tf, grid_out):
        self.nt, self.tf, self.grid_out = nt, tf, grid_out
        self.ts = np.linspace(1.0, tf, nt)
        self.chi = SQ3 * np.log(self.ts)
        self.ready = False
        self.series = {k: [] for k in range(3)}   # per-axis list of per-step dicts
        self.fd = {k: [] for k in range(3)}       # per-axis list of h_ll rows (len nt)
        self.max_imag = 0.0

    def _init_grid(self):
        g = self.grid_out
        q = g["q"]; self.N = g["N"]
        self.qf = [q[j].ravel() for j in range(3)]
        qc = sum(self.qf[j] for j in range(3)) * (2 * np.pi)  # q . center
        self.base = np.exp(1j * qc)
        self.Mmat = {}
        for k in range(3):
            ph = self.base[None, :] * np.exp(1j * np.outer(self.chi, self.qf[k]))
            self.Mmat[k] = ph  # (nt, M) phases for h_ll along ray k at all chi_i
        self.ready = True

    def __call__(self, t, phi, psi, Bv, h0, hom_u, sh0):
        if not self.ready:
            self._init_grid()
        j = len(self.series[0])
        chi_j = self.chi[j]
        assert abs(t - self.ts[j]) < 1e-12
        PHI, PSI = phi.ravel(), psi.ravel()
        BV = [Bv[i].ravel() for i in range(3)]
        HH = [[h0[a, b].ravel() for b in range(3)] for a in range(3)]
        for k in range(3):
            a, b = (k + 1) % 3, (k + 2) % 3
            qa, qb, qk = self.qf[a], self.qf[b], self.qf[k]
            phase = self.base * np.exp(1j * self.qf[k] * chi_j)
            ev = lambda c: np.dot(c, phase)
            hll_c = -2 * PHI - 2 * BV[k] - 2 * PSI + HH[k][k]
            CAL = -BV[a] + HH[a][k]
            CBL = -BV[b] + HH[b][k]
            phi_v, psi_v = ev(PHI), ev(PSI)
            hh = [[ev(HH[i][m]) for m in range(3)] for i in range(3)]
            bv_v = [ev(BV[i]) for i in range(3)]
            hll_v = ev(hll_c)
            G_v = ev(1j * qa * CAL) - ev(1j * qb * CBL)
            H_v = 0.5 * ev((qb * qb - qa * qa) * hll_c)
            dk_v = ev(1j * qk * hll_c)
            S_v = ev(1j * qb * CAL) + ev(1j * qa * CBL)
            U_v = ev(-qa * qb * hll_c)
            for v in (phi_v, psi_v, hll_v, G_v, H_v, dk_v, S_v, U_v,
                      hh[0][0], hh[1][1], hh[2][2], hh[a][b], bv_v[0]):
                self.max_imag = max(self.max_imag, abs(v.imag))
            A_v = 0.5 * (hh[a][a] - hh[b][b]) + (sh0[a] - sh0[b])
            hll_full = hll_v + 2 * hom_u + 2 * sh0[k]
            row = self.Mmat[k] @ hll_c + (2 * hom_u + 2 * sh0[k])
            self.max_imag = max(self.max_imag, float(np.abs(row.imag).max()))
            self.fd[k].append(row.real.copy())
            self.series[k].append(dict(
                phi=phi_v.real, A=A_v.real, G=G_v.real, H=H_v.real,
                dk=dk_v.real, hll=hll_full.real, S=S_v.real,
                hab=hh[a][b].real, U=U_v.real, hom_u=float(hom_u),
                sh=[float(x) for x in sh0]))

    def results(self):
        chi, L = self.chi, float(self.chi[-1])
        w = chi * (L - chi)
        xd = np.linspace(0, L, 4001)
        wd = xd * (L - xd)
        axes = {}
        Zby, Zhom = {}, {}
        for k in range(3):
            s = self.series[k]
            get = lambda key: np.array([d[key] for d in s], dtype=float)
            phi, A, G, H = get("phi"), get("A"), get("G"), get("H")
            dk, hll = get("dk"), get("hll")
            S, hab, U = get("S"), get("hab"), get("U")
            hom = get("hom_u"); sh = np.array([d["sh"] for d in s])
            a, b = (k + 1) % 3, (k + 2) % 3
            contrib_A = (A[-1] + A[0]) / 2 - trapz(A, chi) / L
            contrib_G = trapz((L - 2 * chi) * G, chi) / (2 * L)
            contrib_H = trapz(w * H, chi) / (2 * L)
            q_by = contrib_A + contrib_G + contrib_H
            As, Gs, Hs = CubicSpline(chi, A), CubicSpline(chi, G), CubicSpline(chi, H)
            q_dir = -trapz(wd * (Gs(xd, 1) - As(xd, 2) - Hs(xd)), xd) / (2 * L)
            Ss, Ts, Us = CubicSpline(chi, S), CubicSpline(chi, hab), CubicSpline(chi, U)
            R_off = 0.5 * (Ss(xd, 1) - Ts(xd, 2) - Us(xd))
            q_off = -trapz(wd * R_off, xd) / L
            Z_by = phi - phi[0] + (hll - hll[0] - cumtrapz(dk, chi)) / 2
            HLL = np.array(self.fd[k])  # HLL[j, i] = h_ll(t_j, x_i)
            deta = np.zeros(self.nt)
            deta[0] = (HLL[1, 0] - HLL[0, 0]) / (chi[1] - chi[0])
            deta[-1] = (HLL[-1, -1] - HLL[-2, -1]) / (chi[-1] - chi[-2])
            for i in range(1, self.nt - 1):
                deta[i] = (HLL[i + 1, i] - HLL[i - 1, i]) / (chi[i + 1] - chi[i - 1])
            Z_dir = phi - phi[0] + 0.5 * cumtrapz(deta, chi)
            Z_hom = (hom + sh[:, k]) - (hom[0] + sh[0, k])
            A_hom = sh[:, a] - sh[:, b]
            q_hom = (A_hom[-1] + A_hom[0]) / 2 - trapz(A_hom, chi) / L
            Zby[k], Zhom[k] = Z_by, Z_hom
            axes[k] = dict(contrib_A=contrib_A, contrib_G=contrib_G,
                           contrib_H=contrib_H, q_byparts=q_by, q_direct=q_dir,
                           q_direct_minus_byparts=q_dir - q_by,
                           q_offdiag=q_off, Z_byparts_final=float(Z_by[-1]),
                           Z_direct_final=float(Z_dir[-1]),
                           Z_direct_minus_byparts=float(Z_dir[-1] - Z_by[-1]),
                           Z_hom_final=float(Z_hom[-1]), q_hom=q_hom,
                           max_abs_hll=float(np.abs(hll).max()),
                           max_abs_phi=float(np.abs(phi).max()))
        for k in range(3):
            a, b = (k + 1) % 3, (k + 2) % 3
            dZ = Zby[a] - Zby[b]
            q_pred = dZ[-1] / 2 - trapz(dZ, chi) / L
            dZh = Zhom[a] - Zhom[b]
            q_pred_h = dZh[-1] / 2 - trapz(dZh, chi) / L
            axes[k].update(q_pred_crossaxis=q_pred,
                           resid_full=axes[k]["q_byparts"] - q_pred,
                           q_pred_hom=q_pred_h,
                           resid_hom=axes[k]["q_hom"] - q_pred_h)
        return axes

def run_one(tag, N, nt, amplitude, tf=1.08):
    out_path = f"outputs/optics_{tag}.json"
    if os.path.exists(out_path):
        d = json.load(open(out_path))
        if d["N"] == N and d["nt"] == nt and d["amplitude"] == amplitude:
            print(f"[{tag}] checkpoint hit, skipping"); return d
    grid_out = {}
    col = Collector(nt, tf, grid_out)
    row = runner_core.run(N, nt=nt, tf=tf, amplitude=amplitude,
                          on_step=col, grid_out=grid_out)
    axes = col.results()
    d = dict(tag=tag, N=N, nt=nt, tf=tf, amplitude=amplitude,
             parent_row={k: (float(v) if isinstance(v, float) else v)
                         for k, v in row.items()},
             max_imag_during_eval=col.max_imag,
             L_ray=float(col.chi[-1]),
             axes={("xyz"[k]): axes[k] for k in range(3)})
    with open(out_path, "w") as f:
        json.dump(d, f, indent=1)
    print(f"[{tag}] wrote {out_path}")
    return d

if __name__ == "__main__":
    jobs = [("n12", 12, 25, 0.1), ("n16", 16, 25, 0.1),
            ("n24", 24, 25, 0.1), ("n32", 32, 25, 0.1),
            ("nt17", 24, 17, 0.1), ("nt49", 24, 49, 0.1),
            ("amp05", 24, 25, 0.05)]
    only = sys.argv[1:] or None
    for tag, N, nt, amp in jobs:
        if only and tag not in only:
            continue
        run_one(tag, N, nt, amp)
    print("OPTICS DONE")
