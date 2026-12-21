"""Sandbox independent reconstruction driver (gate v15.2697/v15.2699).

Rebuilds the full normal-tetrad Riemann of the frozen linear K4
system from the original scalar/vector/TT potentials (cone2667
constraint system, as coded in full_riemann.py) and contracts it with
the independent background-covariant delta-Gamma route of
riemann_vec.py -- NOT Gravity's ADM/Sigma blocks (G2774) and NOT the
G2684 screened-Weyl identity.  Prints a structured report and saves
an .npz archive of center tensors.

Usage: python3 run_reconstruction.py --N 64 --mgl 16 \
         --ts 1.0,1.005,1.02,1.04,1.06,1.0655,1.0792,1.085 \
         --tag main
"""
import argparse
import sys
import time

import numpy as np
from numpy.polynomial.legendre import leggauss

sys.path.insert(0, '.')
from full_riemann import (Modes, Source, State, svt_decomp, stf_grid,
                          stf, q0_index, SQ3)
from riemann_vec import riemann_modes, channels_modes
from test_jets3 import adm_blocks

I3 = np.eye(3)


# ------------------------------------------------- light (potentials-only)
def light_run(modes, src, s, m_gl):
    """P, v, h, sh accumulation only (State.run minus the U system);
    used for s-stencil points.  Mirrors State.run's force_pot exactly."""
    st = State(modes, src, m_gl=m_gl)
    m = modes
    k2 = m.k2
    dec_cache = {}

    def dec(sd):
        key = id(sd)
        if key not in dec_cache:
            dec_cache[key] = (sd, svt_decomp(m, stf_grid(sd['T'])))
        return dec_cache[key][1]

    def force_pot(u, sd):
        dc = dec(sd)
        tn = np.einsum('i...,j...,ij...->...', m.n, m.n, sd['T'])
        FP = 9.0 * (3.0 * tn - sd['r']) / (2.0 * m.safe)
        FP[~m.active] = 0.0
        Fv = -18j * dc['tp'] / np.sqrt(m.safe)
        Fv[:, ~m.active] = 0.0
        Fh = 18.0 * dc['TT']
        return [FP, Fv, Fh]

    omegas = [np.sqrt(1 + k2), np.sqrt(1 + 1.5 * k2), np.sqrt(1 + 3 * k2)]
    (P, v, h), (Ps, vs, hs) = st._accumulate(s, force_pot, omegas)
    P[~m.active] = 0.0
    Ps[~m.active] = 0.0
    v[:, ~m.active] = 0.0
    vs[:, ~m.active] = 0.0
    z = q0_index(m)
    nodes, weights = leggauss(m_gl)
    sh = np.zeros(3, dtype=complex)
    shs = np.zeros(3, dtype=complex)
    for u, w in zip((nodes + 1) * s / 2, weights * s / 2):
        sd = src.stress(u)
        Pi = np.array([[sd['T'][i, j][z] for j in range(3)]
                       for i in range(3)])
        Pi = stf(Pi)
        d = s - u
        fac = w * np.exp(-d - 2 * u)
        g = np.sin(d)
        sh = sh + fac * g * 9.0 * np.array([Pi[i, i] for i in range(3)])
        shs = shs + fac * (np.cos(d) - g) * 9.0 * np.array(
            [Pi[i, i] for i in range(3)])
    return dict(P=P, Ps=Ps, v=v, vs=vs, h=h, hs=hs, sh=sh, shs=shs)


def potentials_light(modes, src, s, m_gl):
    stl = light_run(modes, src, s, m_gl)
    calc = State(modes, src, m_gl=m_gl)
    return calc.potentials(s, stl), stl


# ------------------------------------------------------------ per-t build
def build_t(modes, src, t, m_gl, ds=1e-3, bv_outer=8, bv_gl=8,
            stencil=True):
    """Returns dict with per-mode channels, center tensors, checks."""
    m = modes
    s = np.log(t)
    calc = State(m, src, m_gl=m_gl)
    st = calc.run(s)
    pot = calc.potentials(s, st)
    # ---- s-stencil for phi, psi, bp jets (centered, may dip below 0)
    if stencil:
        offs = np.array([-2, -1, 0, 1, 2]) * ds
        phis, psis, bps = [], [], []
        for o in offs:
            if abs(o) < 1e-12:
                phis.append(pot['phi']); psis.append(pot['psi'])
                bps.append(pot['bp'])
            else:
                pu, _ = potentials_light(m, src, s + o, m_gl)
                phis.append(pu['phi']); psis.append(pu['psi'])
                bps.append(pu['bp'])
        c1 = np.array([1.0, -8.0, 0.0, 8.0, -1.0]) / 12.0
        c2 = np.array([-1.0, 16.0, -30.0, 16.0, -1.0]) / 12.0

        def fd1(arrs):
            return sum(c * a for c, a in zip(c1, arrs)) / ds

        def fd2(arrs):
            return sum(c * a for c, a in zip(c2, arrs)) / ds ** 2
        phi_s, phi_ss = fd1(phis), fd2(phis)
        psi_s, psi_ss = fd1(psis), fd2(psis)
        bp_s = fd1(bps)
    else:
        phi_s = phi_ss = psi_s = psi_ss = bp_s = None
    # ---- Bv and its jets
    from full_riemann import bv_integral
    Bv = bv_integral(m, src, s, m_outer=bv_outer, m_gl=bv_gl) \
        if s > 0 else np.zeros_like(pot['bp'])
    Bv_s = SQ3 * pot['bp']
    Bv_ss = SQ3 * bp_s if stencil else np.zeros_like(pot['bp'])
    # ---- flatten active modes
    act = m.active
    Q = np.stack([m.q[i][act] for i in range(3)], axis=1)
    fl = lambda A: A[act]
    flv = lambda A: np.stack([A[i][act] for i in range(3)], axis=-1)
    flm = lambda A: np.moveaxis(
        np.array([[A[i, j][act] for j in range(3)] for i in range(3)]),
        -1, 0)
    phi_j = np.stack([fl(pot['phi']), fl(phi_s), fl(phi_ss)], axis=1)
    psi_j = np.stack([fl(pot['psi']), fl(psi_s), fl(psi_ss)], axis=1)
    Bv_j = np.stack([flv(Bv), flv(Bv_s), flv(Bv_ss)], axis=1)
    h_j = np.stack([flm(st['h']), flm(st['hs']), 3.0 * flm(pot['hp'])],
                   axis=1)
    sh_j = np.zeros((Q.shape[0], 3, 3), dtype=complex)
    # ---- chunked contraction (full-band Ro intermediates at N=64
    # exceed the memory cap; 32768-mode blocks keep them ~0.3 GB)
    nm = Q.shape[0]
    keys33 = ('E', 'H', 'M', 'W', 'P', 'A', 'B', 'Ricsp')
    ch = {key: np.empty((nm, 3, 3), dtype=complex) for key in keys33}
    ch['Ric00'] = np.empty(nm, dtype=complex)
    ch['Ric0i'] = np.empty((nm, 3), dtype=complex)
    ch['Rsc'] = np.empty(nm, dtype=complex)
    cen = {key: np.zeros((3, 3), dtype=complex) for key in keys33}
    cen['Ric00'] = 0.0 + 0.0j
    cen['Ric0i'] = np.zeros(3, dtype=complex)
    cen['Rsc'] = 0.0 + 0.0j
    BS = 32768
    for lo in range(0, nm, BS):
        hi = min(nm, lo + BS)
        bs = slice(lo, hi)
        Ro_b = riemann_modes(phi_j[bs], psi_j[bs], Bv_j[bs], h_j[bs],
                             sh_j[bs], Q[bs], t)
        ch_b = channels_modes(Ro_b)
        for key in keys33:
            ch[key][bs] = ch_b[key]
            cen[key] += np.sum(ch_b[key], axis=0)
        ch['Ric00'][bs] = ch_b['Ric00']
        ch['Ric0i'][bs] = ch_b['Ric0i']
        ch['Rsc'][bs] = ch_b['Rsc']
        cen['Ric00'] += np.sum(ch_b['Ric00'])
        cen['Ric0i'] += np.sum(ch_b['Ric0i'], axis=0)
        cen['Rsc'] += np.sum(ch_b['Rsc'])
    # ---- mean (q=0) shear mode
    shm = np.zeros((1, 3, 3), dtype=complex)
    for i in range(3):
        shm[0, :, i] = [st['sh'][i], st['shs'][i], 3.0 * pot['shp'][i]]
    Ro0 = riemann_modes(np.zeros((1, 3)), np.zeros((1, 3)),
                        np.zeros((1, 3, 3)), np.zeros((1, 3, 3, 3)),
                        shm, np.zeros((1, 3)), t)
    ch0 = channels_modes(Ro0)
    for key in keys33:
        cen[key] += ch0[key][0]
    cen['Ric00'] += ch0['Ric00'][0]
    cen['Ric0i'] += ch0['Ric0i'][0]
    cen['Rsc'] += ch0['Rsc'][0]
    cen['r'] = np.sum(pot['sd']['r'])
    cen['T'] = pot['sd']['T'].sum(axis=(2, 3, 4))
    cen['U'] = st['U'].sum(axis=(2, 3, 4))
    return dict(t=t, s=s, ch=ch, ch0=ch0, cen=cen, pot=pot, st=st,
                Q=Q, phi_j=phi_j, psi_j=psi_j, Bv_j=Bv_j, h_j=h_j,
                Bv_grid=Bv)


def fmt(A):
    return np.array2string(np.real(A), precision=15, separator=', ',
                           suppress_small=False, max_line_width=200)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--N', type=int, default=64)
    ap.add_argument('--mgl', type=int, default=16)
    ap.add_argument('--ts', default='1.0,1.005,1.02,1.04,1.06,1.0655,1.0792,1.085')
    ap.add_argument('--tag', default='main')
    ap.add_argument('--offcenter', action='store_true')
    args = ap.parse_args()
    modes = Modes(args.N)
    src = Source(modes)
    ts = [float(x) for x in args.ts.split(',')]
    archive = {}
    print(f"# reconstruction N={args.N} m_gl={args.mgl}")
    for t in ts:
        t0 = time.time()
        R = build_t(modes, src, t, args.mgl)
        cen = R['cen']
        print(f"\n=== t = {t}  (build {time.time()-t0:.1f}s) ===")
        for key in ('W', 'P', 'A', 'B', 'E', 'H', 'M'):
            print(f"{key}(center) =\n{fmt(cen[key])}")
        print(f"Ric00(center) = {cen['Ric00'].real:.15e}")
        print(f"Ric0i(center) = {np.real(cen['Ric0i'])}")
        print(f"Rsc(center, pert) = {cen['Rsc'].real:.15e}")
        print(f"r(center) = {cen['r'].real:.15e}")
        print(f"trE(center) = {np.trace(cen['E']).real:.15e}   "
              f"9 r/t^4 = {9*cen['r'].real/t**4:.15e}")
        W, P, A, B = cen['W'], cen['P'], cen['A'], cen['B']
        nW = np.linalg.norm(W); nP = np.linalg.norm(P)
        nA = np.linalg.norm(A); nB = np.linalg.norm(B)
        AB = np.sum(A * np.conj(B)).real
        print(f"||W||_F = {nW:.15e}  ||P||_F = {nP:.15e}")
        print(f"D cand ||P||/(2||W||) = {nP/(2*nW):.12f}")
        print(f"D cand 1-(A:B)/(||A||||B||) = {1-AB/(nA*nB):.12f}")
        print(f"D cand sqrt(1-(A:B)/||W||^2) = "
              f"{np.sqrt(max(0.0, 1-AB/nW**2)):.12f}")
        evA = np.linalg.eigvalsh(A.real); evB = np.linalg.eigvalsh(B.real)
        print(f"eig A = {evA}  eig B = {evB}")
        archive[f'W_{t}'] = W
        archive[f'P_{t}'] = P
        archive[f'A_{t}'] = A
        archive[f'B_{t}'] = B
        archive[f'E_{t}'] = cen['E']
        archive[f'H_{t}'] = cen['H']
        archive[f'r_{t}'] = cen['r']
        # ---- mode-wise identity checks (grids)
        pot, st = R['pot'], R['st']
        ch = R['ch']
        act = modes.active
        # rebuild per-mode E trace on the grid
        trE_grid = np.zeros_like(pot['phi'])
        trE_grid[act] = np.trace(ch['E'], axis1=1, axis2=2)
        rhs = 9.0 * pot['sd']['r'] / t ** 4
        scale = np.max(np.abs(rhs[act]))
        d_tr = np.max(np.abs(trE_grid[act] - rhs[act])) / scale
        phi_grid = pot['phi']
        d_tr_c = np.max(np.abs(trE_grid[act] + 6 * phi_grid[act] / t ** 2
                               - rhs[act])) / scale
        print(f"mode-wise trE vs 9r/t^4: max rel dev = {d_tr:.3e} ; "
              f"with +6phi/t^2 frame term: {d_tr_c:.3e}")
        # STF Ricci vs U/t^2 + 9 STF(T)/t^4 per mode
        Psrc = st['U'] / t ** 2 + 9.0 * stf_grid(pot['sd']['T']) / t ** 4
        Pmine = np.zeros((3, 3) + pot['phi'].shape, dtype=complex)
        for i in range(3):
            for j in range(3):
                Pmine[i, j][act] = ch['P'][:, i, j]
        zm = q0_index(modes)
        Pmean = np.zeros((3, 3), dtype=complex)
        Pmean = (st['U'][:, :, zm[0], zm[1], zm[2]] / t ** 2
                 + 9.0 * stf_grid(pot['sd']['T'])[:, :, zm[0], zm[1],
                                                    zm[2]] / t ** 4)
        dP = max(np.max(np.abs(Pmine[i, j][act] - Psrc[i, j][act]))
                 for i in range(3) for j in range(3)) / \
            max(np.max(np.abs(Psrc[i, j][act]))
                for i in range(3) for j in range(3))
        print(f"mode-wise STF Ric vs U/t^2+9S/t^4: max rel dev = {dP:.3e}")
        print(f"P(center) via source formula =\n{fmt(Psrc.sum(axis=(2, 3, 4)))}")
        print(f"P(center) mine - source formula max dev = "
              f"{np.max(np.abs(cen['P'] - Psrc.sum(axis=(2, 3, 4)))):.3e}")
        # Ric0i mode checks vs G2775
        k = modes.k
        Qpot = R['psi_j'][:, 1] + R['phi_j'][:, 0]  # psi_s + phi per mode
        Ric0i_modes = ch['Ric0i']
        n_modes = R['Q'] / np.maximum(k[act], 1e-30)[:, None]
        Ric0n = np.sum(Ric0i_modes * n_modes, axis=1)
        Ric0n_ref = 2j * SQ3 * k[act] * Qpot / t ** 2
        sc0 = np.max(np.abs(Ric0n_ref))
        print(f"mode-wise Ric0n vs 2i sqrt3 k Q/t^2: max rel dev = "
              f"{np.max(np.abs(Ric0n - Ric0n_ref))/sc0:.3e}")
        Ric0perp = Ric0i_modes - Ric0n[:, None] * n_modes
        Bvperp_ref = -(3.0 / 2.0) * (k[act] ** 2)[:, None] * \
            R['Bv_j'][:, 0, :] / t ** 2
        scp = np.max(np.abs(Bvperp_ref))
        if scp > 0:
            print(f"mode-wise Ric0perp vs -(3/2) k^2 Bv/t^2: max rel dev = "
                  f"{np.max(np.abs(Ric0perp - Bvperp_ref))/scp:.3e}")
        # sample modes vs ADM block formula, raw and frame-corrected
        rng = np.random.default_rng(2774)
        idxs = rng.choice(R['Q'].shape[0],
                          size=min(6, R['Q'].shape[0]), replace=False)
        wM = wE = wEc = wH = wHc = 0.0
        for ix in idxs:
            Ea, Ha, Ma = adm_blocks(R['phi_j'][ix], R['psi_j'][ix],
                                    R['Bv_j'][ix], R['h_j'][ix],
                                    R['Q'][ix], t)
            wM = max(wM, float(np.max(np.abs(ch['M'][ix] - Ma))))
            wE = max(wE, float(np.max(np.abs(ch['E'][ix] - Ea))))
            wEc = max(wEc, float(np.max(np.abs(
                ch['E'][ix] + 2 * R['phi_j'][ix][0] / t ** 2 * I3 - Ea))))
            wH = max(wH, float(np.max(np.abs(ch['H'][ix] - Ha))))
            wHc = max(wHc, float(np.max(np.abs(
                ch['H'][ix] + 2 * R['psi_j'][ix][0] / t ** 2 * I3
                + R['h_j'][ix][0] / (2 * t ** 2) - Ha))))
        print(f"sample modes vs ADM: raw |dE|={wE:.3e} |dH|={wH:.3e} "
              f"|dM|={wM:.3e}")
        print(f"sample modes vs ADM frame-corrected: |dE|={wEc:.3e} "
              f"|dH|={wHc:.3e}  (terms: E +2phi/t^2 I ; "
              f"H +2psi/t^2 I + h/(2t^2))")
        # Ric0perp second G2775 form: -9 Fperp/t^4 - 2 sqrt3 v_s/(3 t^2)
        #   + 2 Bv/t^2   (transverse parts)
        Fg = pot['sd']['F']
        Fn_g = np.einsum('i...,i...->...', modes.n, Fg)
        Fp_g = Fg - modes.n * Fn_g
        vsperp = np.zeros_like(Fg)
        vn = np.einsum('i...,i...->...', modes.n, st['vs'])
        vsperp = st['vs'] - modes.n * vn
        rhs_perp = np.zeros_like(Fg)
        rhs_perp[:, act] = (-9.0 * Fp_g[:, act] / t ** 4
                            - 2 * SQ3 * vsperp[:, act] / (3 * t ** 2)
                            + 2.0 * R['Bv_grid'][:, act] / t ** 2)
        Ric0p_mine = np.zeros_like(Fg)
        Ric0p_mine[:, act] = (Ric0i_modes
                              - Ric0n[:, None] * n_modes).T
        scq = np.max(np.abs(rhs_perp[:, act]))
        if scq > 0:
            print(f"mode-wise Ric0perp vs G2775 source form: max rel dev = "
                  f"{np.max(np.abs(Ric0p_mine[:, act] - rhs_perp[:, act]))/scq:.3e}")
        if args.offcenter:
            for x in [(0.01, 0, 0), (0, 0.01, 0), (0, 0, 0.01),
                      (0.01, 0.01, 0), (0.02, 0, 0), (-0.01, 0, 0)]:
                ph = np.exp(1j * (R['Q'] @ np.array(x)))
                Mx = np.sum(ch['M'] * ph[:, None, None], axis=0) \
                    + R['ch0']['M'][0]
                Ex = np.sum(ch['E'] * ph[:, None, None], axis=0) \
                    + R['ch0']['E'][0]
                print(f"x={x}: ||M||_2 = {np.linalg.norm(Mx, 2):.6e}  "
                      f"M =\n{fmt(Mx)}")
    import os
    path = f"../outputs/center_{args.tag}_N{args.N}.npz"
    if os.path.exists(path):
        prev = dict(np.load(path))
        prev.update(archive)
        archive = prev
    np.savez(path, **archive)
    print("\narchive saved:", path)


if __name__ == '__main__':
    main()
