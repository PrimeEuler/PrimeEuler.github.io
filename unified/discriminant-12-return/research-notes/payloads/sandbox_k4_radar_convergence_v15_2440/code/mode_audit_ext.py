# Extended shell bins (to k=14) for the N32 audit; otherwise identical
# to mode_audit.py (gate-2538 code).
#!/usr/bin/env python3
"""Gate 2538 mode audit: full-grid delta G - kappa (delta T_solid +
T_Maxwell) from disk snapshots; FFT of the residual field; per-shell
and longitudinal/transverse decomposition of the 0i sector.
Purpose: distinguish source mismatch from differentiation/truncation
in the evolved-slice momentum residual found by the point evaluator."""
import json, os, sys
import numpy as np
sys.path.insert(0, ".")
sys.path.insert(0, "../src")
from grid_eval import GridSnap, delta_G_grid, ifft_grid, SQ3
from snapshots import write_snapshots, load_node
from maxwell import MaxwellSource
import solid


def dF_dM_batch(M, C=1.0, eta=0.75):
    D = np.linalg.det(M)
    Minv = np.linalg.inv(M)
    S1 = np.trace(M, axis1=-2, axis2=-1)
    S2 = np.trace(M @ M, axis1=-2, axis2=-1)
    J = S2 / S1 ** 2 - 1.0 / 3.0
    D13 = D ** (1.0 / 3.0)
    return (C * D13)[..., None, None] * (
        (1.0 / 3.0) * (1.0 + eta * J)[..., None, None] * Minv
        + eta * (2.0 * M / (S1 ** 2)[..., None, None]
                 - 2.0 * S2[..., None, None] * np.eye(3) / (S1 ** 3)[..., None, None]))


def delta_T_grid(t, dg, ddphi):
    """Batched solid.delta_T (analytic linearization), grid arrays."""
    g, Phib = solid.background(t)
    ginv = np.linalg.inv(g)
    Mb = Phib.T @ ginv @ Phib
    Fb = float(solid.F_of_M(Mb))
    Gb = solid.dF_dM(Mb)
    dginv = -np.einsum("rm,...mn,ns->...rs", ginv, dg, ginv)
    dM = (ddphi[..., 1:, :] + np.swapaxes(ddphi[..., 1:, :], -1, -2)) \
        * ginv[1, 1] + dginv[..., 1:, 1:]
    dF = np.sum(Gb * dM, axis=(-2, -1))
    eps = 1e-6
    dG = (dF_dM_batch(Mb + eps * dM) - dF_dM_batch(Mb - eps * dM)) / (2 * eps)
    K1 = Gb @ Phib.T                       # (3,4) constant
    A = np.einsum("...mi,ij->...mj", ddphi, K1)
    dT = -dF[..., None, None] * g - Fb * dg \
        + 2.0 * (A + np.swapaxes(A, -1, -2)
                 + np.einsum("mi,...ij,nj->...mn", Phib, dG, Phib))
    return dT


def maxwell_grid(ms, tt):
    src = ms.source(tt)
    Trec = ms.reconstruct_T(src)
    Tc = ifft_grid(Trec)
    rho = ifft_grid(src["r"]) + src["R"]
    F = ifft_grid(src["Fh"])
    a = tt / SQ3
    shp = rho.shape
    S = np.zeros(shp + (4, 4))
    S[..., 0, 0] = rho
    for i in range(3):
        S[..., 0, i + 1] = S[..., i + 1, 0] = -F[i]
        for j in range(3):
            S[..., i + 1, j + 1] = Tc[i, j]
    Sp = S.copy()
    Sp[..., 0, 0] = S[..., 0, 0] / a ** 2
    Sp[..., 0, 1:] = S[..., 0, 1:] / a
    Sp[..., 1:, 0] = S[..., 1:, 0] / a
    return Sp / a ** 2


def audit(tag, snapdir, N, nt, amp, targets=(1.0, 1.06)):
    meta = json.load(open(os.path.join(snapdir, "meta.json")))
    gs = GridSnap(snapdir, meta)
    ts = gs.times()
    ms = MaxwellSource(N, amp)
    out = dict(tag=tag, N=N, nt=nt, amplitude=amp,
               parent_row=meta["parent_row"], events={})
    for tt in targets:
        j0 = int(np.argmin(np.abs(ts - tt)))
        assert abs(ts[j0] - tt) < 1e-12
        mg = gs.metric_grids(j0, scale=1.0)
        gb, _ = solid.background(tt)
        dG = delta_G_grid(gs, j0)
        ddphi = gs.pi_grids(j0)
        dTs = delta_T_grid(tt, mg["g"] - gb, ddphi)
        TMx = maxwell_grid(ms, tt)
        resid = dG - (dTs + TMx)
        # FFT analysis (runner normalization: coeff = fftn/N^3)
        q = gs.q
        k2 = np.sum(q * q, axis=0)
        k = np.sqrt(k2)
        ev = {}
        for (mu, nu) in [(0, 0), (0, 1), (0, 2), (0, 3), (1, 1), (2, 2),
                         (3, 3), (1, 2)]:
            Rc = np.fft.fftn(resid[..., mu, nu]) / N ** 3
            ev[f"R{mu}{nu}_max_grid"] = float(np.abs(resid[..., mu, nu]).max())
            ev[f"R{mu}{nu}_rms_grid"] = float(np.sqrt(
                np.mean(resid[..., mu, nu] ** 2)))
            ev[f"R{mu}{nu}_max_mode"] = float(np.abs(Rc).max())
        # 0i sector decomposition, summed over i
        long_pow = np.zeros_like(k2); trans_pow = np.zeros_like(k2)
        tot_pow = np.zeros_like(k2)
        for i in range(3):
            Rc = np.fft.fftn(resid[..., 0, i + 1]) / N ** 3
            tot_pow += np.abs(Rc) ** 2
        # vector decomposition needs the vector of components per mode
        Rvec = np.stack([np.fft.fftn(resid[..., 0, i + 1]) / N ** 3
                         for i in range(3)])
        n = np.zeros_like(q)
        np.divide(q, k, out=n, where=k > 0)
        ndotR = np.einsum("i...,i...->...", n, Rvec)
        long_vec = n * ndotR
        trans_vec = Rvec - long_vec
        lp = np.sum(np.abs(long_vec) ** 2, axis=0)
        tp = np.sum(np.abs(trans_vec) ** 2, axis=0)
        ev["mom_long_power"] = float(lp.sum())
        ev["mom_trans_power"] = float(tp.sum())
        ev["mom_total_power"] = float(tot_pow.sum())
        # shell profile of total 0i power
        shells = {}
        for lo, hi in [(0, 1.01), (1.01, 2.01), (2.01, 3.01), (3.01, 4.01),
                       (4.01, 5.01), (5.01, 6.01), (6.01, 9.01),
                       (9.01, 11.01), (11.01, 14.01)]:
            m = (k >= lo) & (k < hi)
            if m.any():
                shells[f"k{lo}-{hi}"] = dict(
                    long=float(lp[m].sum()), trans=float(tp[m].sum()),
                    nmodes=int(m.sum()))
        ev["mom_shells"] = shells
        # where is the largest 0i mode?
        pow0i = lp + tp
        jmax = np.unravel_index(np.argmax(pow0i), pow0i.shape)
        ev["mom_argmax_mode"] = dict(index=[int(x) for x in jmax],
                                     q=[float(q[i][jmax]) for i in range(3)],
                                     k=float(k[jmax]),
                                     power=float(pow0i[jmax]))
        out["events"][str(tt)] = ev
        print(f"[{tag}] t={tt} audit done")
    path = f"../outputs/g2538_modeaudit_{tag}.json"
    with open(path, "w") as f:
        json.dump(out, f, indent=1)
    print(f"[{tag}] wrote {path}")
    return out


if __name__ == "__main__":
    snapdir = "../outputs/snaps_n24"
    write_snapshots(24, 25, 0.1, snapdir)
    audit("n24", snapdir, 24, 25, 0.1)
    print("MODE AUDIT DONE")
