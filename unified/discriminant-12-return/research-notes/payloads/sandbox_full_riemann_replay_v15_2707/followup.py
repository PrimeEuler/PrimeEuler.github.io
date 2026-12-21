"""Follow-up analyses for the gate-2773 sandbox return:
(A) per-mode amplitude moment sums (regularity evidence);
(B) off-center M values at the G2776 envelope radii + parity;
(C) parallel frame transport along the center timelike worldline
    and along an actual background null ray, with the Jacobi
    propagator on the transported screen (verification only --
    NO finite-arm clock solve).
"""
import sys
import numpy as np

sys.path.insert(0, '.')
from full_riemann import Modes, Source, State, SQ3, bv_integral
from riemann_vec import riemann_modes, channels_modes
from run_reconstruction import build_t, potentials_light

I3 = np.eye(3)
ENV = {1e-4: 0.016801545382, 1e-6: 0.000198164310, 1e-7: 0.000021825731,
       1e-8: 0.000002333270, 2e-7: 0.000042646814}


def part_moments(N=64, m_gl=12):
    modes = Modes(N)
    src = Source(modes)
    R = build_t(modes, src, 1.06, m_gl)
    ch = R['ch']
    q = np.linalg.norm(R['Q'], axis=1)
    wq = np.linalg.norm(ch['W'], axis=(1, 2))
    mq = np.linalg.norm(ch['M'], axis=(1, 2))
    print("=== (A) moment sums at t=1.06, N=%d ===" % N)
    print("J      S0(W)        S1(W)        S15(W)       S2(W)        "
          "S2(M)")
    for J in (4, 6, 8, 10, 12, 16, 20, 24, 28, 34):
        sel = q <= J
        row = []
        for mpow in (0.0, 1.0, 1.5, 2.0):
            row.append(np.sum(q[sel] ** mpow * wq[sel]))
        row.append(np.sum(q[sel] ** 2 * mq[sel]))
        print(f"{J:3d}  " + "  ".join(f"{v:.6e}" for v in row))
    return R, modes, src


def part_envelope(R):
    ch, ch0 = R['ch'], R['ch0']
    Q = R['Q']
    print("=== (B) M at G2776 envelope radii, t=1.06 ===")
    dirs = [np.array([1.0, 0, 0]), np.array([0, 1.0, 0]),
            np.array([0, 0, 1.0]), np.array([1.0, 1, 1]) / np.sqrt(3)]
    for r, upper in ENV.items():
        worst = 0.0
        worst_im = 0.0
        for d in dirs:
            x = r * d
            ph = np.exp(1j * (Q @ x))
            Mx = np.sum(ch['M'] * ph[:, None, None], axis=0) + ch0['M'][0]
            # physical field value = real part of the band sum (the
            # imaginary part is the unpaired-Nyquist band residue,
            # ~2.3e-4 here, reported separately)
            worst = max(worst, float(np.linalg.norm(Mx.real, 2)))
            worst_im = max(worst_im, float(np.linalg.norm(Mx.imag, 2)))
        print(f"r={r:.0e}: max ||Re M||_2 over 4 dirs = {worst:.6e}   "
              f"G2776 upper = {upper:.6e}   below: {worst < upper}   "
              f"(Im residue norm = {worst_im:.3e})")
    # parity at a generic off-center point
    x = np.array([0.013, -0.007, 0.005])
    ph = np.exp(1j * (Q @ x))
    phm = np.exp(-1j * (Q @ x))
    Mx = np.sum(ch['M'] * ph[:, None, None], axis=0) + ch0['M'][0]
    Mxm = np.sum(ch['M'] * phm[:, None, None], axis=0) + ch0['M'][0]
    print(f"parity at {x}: ||Re M(x)+Re M(-x)|| = "
          f"{np.linalg.norm((Mx + Mxm).real):.3e}  (||Re M(x)|| = "
          f"{np.linalg.norm(Mx.real):.3e})")
    Mc = np.sum(ch['M'], axis=0) + ch0['M'][0]
    print(f"M(center): ||Re M|| = {np.linalg.norm(Mc.real):.3e}   "
          f"||Im M|| (band residue) = {np.linalg.norm(Mc.imag):.3e}")


# ------------------------------------------------------------- transport
def delta_gamma_modes(phi_j, psi_j, Bv_j, h_j, Q, t):
    """First half of riemann_vec.riemann_modes: returns dG (M,4,4,4)
    (delta Gamma^lam_{mu nu} per mode) -- jets need (val, s) only for
    Bv/h/phi/psi value+s-derivative parts; ss entries are ignored
    except through gij dtt, which delta-Gamma does not use... (it does
    NOT enter: NH uses D1 = (dt, iq val) only)."""
    a = t / SQ3
    Mm = Q.shape[0]
    Hv = np.zeros((Mm, 4, 4), dtype=complex)
    Ht = np.zeros((Mm, 4, 4), dtype=complex)
    Hv[:, 0, 0] = -2 * phi_j[:, 0]
    Ht[:, 0, 0] = -2 * phi_j[:, 1] / t
    Hv[:, 0, 1:] = -a * Bv_j[:, 0, :]
    Hv[:, 1:, 0] = -a * Bv_j[:, 0, :]
    Ht[:, 0, 1:] = -a * (Bv_j[:, 0, :] + Bv_j[:, 1, :]) / t
    Ht[:, 1:, 0] = Ht[:, 0, 1:]
    F = np.zeros((Mm, 3, 3, 3), dtype=complex)
    F = -2 * psi_j[:, :, None, None] * I3[None, None] + h_j
    Hv[:, 1:, 1:] = a ** 2 * F[:, 0]
    Ht[:, 1:, 1:] = a ** 2 * (2 * F[:, 0] + F[:, 1]) / t
    D1 = np.zeros((Mm, 4, 4, 4), dtype=complex)
    D1[:, :, :, 0] = Ht
    for i in range(3):
        D1[:, :, :, i + 1] = 1j * Q[:, i][:, None, None] * Hv
    ginv = np.diag([-1.0, 1 / a ** 2, 1 / a ** 2, 1 / a ** 2])
    Gam = np.zeros((4, 4, 4))
    for i in range(3):
        Gam[0, i + 1, i + 1] = a / SQ3
        Gam[i + 1, 0, i + 1] = Gam[i + 1, i + 1, 0] = 1.0 / t
    NH = D1 - np.einsum('fru,zfn->zunr', Gam, Hv) \
        - np.einsum('frn,zuf->zunr', Gam, Hv)
    dG = 0.5 * np.einsum('le,znem->zlmn', ginv, NH) \
        + 0.5 * np.einsum('le,zemn->zlmn', ginv, NH) \
        - 0.5 * np.einsum('le,zmne->zlmn', ginv, NH)
    return dG, Gam


def jets_at(modes, src, t, m_gl, ds=1e-3):
    """(val, s) jets sufficient for delta-Gamma at time t."""
    s = np.log(t)
    calc = State(modes, src, m_gl=m_gl)
    stl = None
    from run_reconstruction import light_run
    stl = light_run(modes, src, s, m_gl)
    pot = calc.potentials(s, stl)
    phis, psis = [], []
    for o in (-ds, ds):
        pu, _ = potentials_light(modes, src, s + o, m_gl)
        phis.append(pu['phi']); psis.append(pu['psi'])
    phi_s = (phis[1] - phis[0]) / (2 * ds)
    psi_s = (psis[1] - psis[0]) / (2 * ds)
    Bv = bv_integral(modes, src, s, m_outer=6, m_gl=6) if s > 0 \
        else np.zeros_like(pot['bp'])
    act = modes.active
    Q = np.stack([modes.q[i][act] for i in range(3)], axis=1)
    fl = lambda A: A[act]
    flv = lambda A: np.stack([A[i][act] for i in range(3)], axis=-1)
    flm = lambda A: np.moveaxis(
        np.array([[A[i, j][act] for j in range(3)] for i in range(3)]),
        -1, 0)
    phi_j = np.stack([fl(pot['phi']), fl(phi_s),
                      np.zeros_like(fl(pot['phi']))], axis=1)
    psi_j = np.stack([fl(pot['psi']), fl(psi_s),
                      np.zeros_like(fl(pot['psi']))], axis=1)
    Bv_j = np.stack([flv(Bv), flv(SQ3 * pot['bp']),
                     np.zeros_like(flv(Bv))], axis=1)
    h_j = np.stack([flm(stl['h']), flm(stl['hs']),
                    np.zeros_like(flm(stl['h']))], axis=1)
    return phi_j, psi_j, Bv_j, h_j, Q, pot, stl


def gamma_at(modes, src, t, x, m_gl=8):
    phi_j, psi_j, Bv_j, h_j, Q, pot, stl = jets_at(modes, src, t, m_gl)
    dG, Gam_bg = delta_gamma_modes(phi_j, psi_j, Bv_j, h_j, Q, t)
    ph = np.exp(1j * (Q @ np.asarray(x, dtype=float)))
    dGs = np.sum(dG * ph[:, None, None, None], axis=0)
    return Gam_bg + dGs, dGs, pot


def part_transport(N=48, m_gl=8):
    modes = Modes(N)
    src = Source(modes)
    print(f"=== (C) frame transport, N={N} ===")
    # --- timelike center worldline: transport the axes frame
    ts = np.linspace(1.0, 1.06, 7)
    Gams = []
    for t in ts:
        G, dG, pot = gamma_at(modes, src, t, np.zeros(3), m_gl)
        Gams.append(G)
    # propagator P' = -Gamma(., ., u) P, u = e_0 (comoving, t-param)
    def rhs(tt, P, Gfun):
        G = Gfun(tt)
        return -G[:, :, 0] @ P
    # G[:,:,0] is Gamma^a_{b 0}: dv^a/dt = -Gamma^a_{b0} v^b
    def Gfun(tt):
        return np.array([np.interp(tt, ts, [Gams[k][a, b, c]
                                            for k in range(len(ts))])
                         for a in range(4) for b in range(4)
                         for c in range(4)]).reshape(4, 4, 4)
    # RK4 with the sampled Gamma (piecewise-linear in t)
    P = np.eye(4, dtype=complex)
    nsteps = 240
    grid = np.linspace(1.0, 1.06, nsteps + 1)
    for i in range(nsteps):
        t0, t1 = grid[i], grid[i + 1]
        hstep = t1 - t0
        tm = 0.5 * (t0 + t1)
        k1 = rhs(t0, P, Gfun)
        k2 = rhs(tm, P + hstep / 2 * k1, Gfun)
        k3 = rhs(tm, P + hstep / 2 * k2, Gfun)
        k4 = rhs(t1, P + hstep * k3, Gfun)
        P = P + hstep / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
    # transported legs at t=1.06: background-metric Gram matrix
    a = 1.06 / SQ3
    Pr = np.real(P)
    gram = np.zeros((4, 4))
    eta_bg = np.diag([-1.0, a ** 2, a ** 2, a ** 2])
    gram = Pr.T @ eta_bg @ Pr
    target = np.diag([-1.0, a ** 2, a ** 2, a ** 2])
    print("timelike transport propagator (real parts):")
    print(Pr)
    print(f"bg-Gram residual vs eta_bg: "
          f"{np.max(np.abs(gram - target)):.3e}")
    rot = Pr[1:, 1:]
    asym = 0.5 * (rot - rot.T)
    print(f"spatial-block antisymmetric norm (rotation measure) = "
          f"{np.linalg.norm(asym):.3e}")
    print(f"time-leg leakage into spatial legs: "
          f"{np.max(np.abs(Pr[0, 1:])):.3e}")
    # --- null ray from (t0=1.06, x=0), direction +z
    t0 = 1.06
    L = 0.01
    npts = 9
    lams = np.linspace(0, L, npts)
    print("null ray: lambda, t, z, ||deltaGamma||, screen residuals")
    # background ray: t(lam) = sqrt(t0^2 + 2 t0 lam), z = sqrt3 ln(t/t0)
    # screen vectors transported: ds/dlam = -Gamma(s, k); k components
    # (coordinate): k^t = t0/t, k^z = sqrt3 t0 / t^2
    S = np.zeros((4, 2), dtype=complex)
    S[1, 0] = 1.0
    S[2, 1] = 1.0
    prev_lam = 0.0
    tidal0 = None
    for lam in lams[1:]:
        tt = np.sqrt(t0 ** 2 + 2 * t0 * lam)
        zz = SQ3 * np.log(tt / t0)
        G, dG, pot = gamma_at(modes, src, tt, np.array([0, 0, zz]),
                              m_gl)
        kvec = np.array([t0 / tt, 0, 0, SQ3 * t0 / tt ** 2])
        # one midpoint RK step from prev point (Gamma at midpoint)
        dl = lam - prev_lam
        Gm = G
        Mk = np.einsum('abc,c->ab', Gm, kvec)

        def f(Sv):
            return -Mk @ Sv
        k1 = f(S)
        k2 = f(S + dl / 2 * k1)
        k3 = f(S + dl / 2 * k2)
        k4 = f(S + dl * k3)
        S = S + dl / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
        prev_lam = lam
        # residuals with background metric at the event
        aa = tt / SQ3
        gbg = np.diag([-1.0, aa ** 2, aa ** 2, aa ** 2])
        gram = S.T @ gbg @ S / aa ** 2
        kk = kvec @ gbg @ kvec
        print(f"lam={lam:.4f} t={tt:.6f} z={zz:.6f} "
              f"|dG|={np.linalg.norm(dG):.3e} "
              f"screen gram-I max={np.max(np.abs(gram - np.eye(2))):.3e} "
              f"k.k={kk:.3e}")
    print("transported screen at L=0.01 (coordinate comps):")
    print(np.real(S))


if __name__ == '__main__':
    which = sys.argv[1] if len(sys.argv) > 1 else 'all'
    if which in ('all', 'moments'):
        R, modes, src = part_moments()
        part_envelope(R)
    if which in ('all', 'transport'):
        part_transport()
