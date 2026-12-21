"""Control A3: linearized Riemann about the coasting FLRW background
in cosmic (t, x) coordinates, via delta-Gamma with background
covariant derivatives (textbook first-order formula), then the
adapted orthonormal tetrad transform.  Compares against G2774 ADM
blocks and the G2667 Weyl formula on generic SVT jets."""
import numpy as np
import sys
sys.path.insert(0, '.')
from full_riemann import channels, stf, SQ3

eps = np.zeros((3, 3, 3))
for i in range(3):
    for j in range(3):
        for k in range(3):
            eps[i, j, k] = ((i - j) * (j - k) * (k - i)) / 2.0


def metric_jets(phi, psi, Bv, h, sh, t):
    """Return h[mu][nu] = (val, dt, dtt, [d_i], [dt d_i], [d_i d_j])
    for the physical metric perturbation in (t,x) coordinates.
    phi/psi: (val,s,ss); Bv/sh: (3)x(val,s,ss); h: (3,3)x(val,s,ss)."""
    a = t / SQ3
    I3 = np.eye(3)
    F = [-2 * psi[i] * I3 + h[i] + 2 * np.diag(sh[i]) for i in range(3)]
    # gij = a^2 F(s): dt = a^2 (2F+Fs)/t ; dtt = a^2 (2F+3Fs+Fss)/t^2
    gij = [(a ** 2 * F[0],
            a ** 2 * (2 * F[0] + F[1]) / t,
            a ** 2 * (2 * F[0] + 3 * F[1] + F[2]) / t ** 2)]
    H = {}
    H[(0, 0)] = (-2 * phi[0], -2 * phi[1] / t,
                 -2 * (phi[2] - phi[1]) / t ** 2)
    for i in range(3):
        # g0i = -a Bv_i ; aF: dt = a(F+Fs)/t ; dtt = a(Fs+Fss)/t^2
        H[(0, i + 1)] = H[(i + 1, 0)] = (
            -a * Bv[0][i], -a * (Bv[0][i] + Bv[1][i]) / t,
            -a * (Bv[1][i] + Bv[2][i]) / t ** 2)
    for i in range(3):
        for j in range(3):
            H[(i + 1, j + 1)] = (gij[0][0][i, j], gij[0][1][i, j],
                                 gij[0][2][i, j])
    return H


def riemann_flrw(phi, psi, Bv, h, sh, q, t):
    """Linearized Riemann (all-lowered, (t,x) coords) about coasting
    FLRW, single Fourier mode q.  Returns R[4,4,4,4] coordinate
    components and the background-axes orthonormal components."""
    a = t / SQ3
    H = metric_jets(phi, psi, Bv, h, sh, t)
    # derivative arrays: D1[mu,nu,rho] = d_rho h ; D2[mu,nu,rho,sig]
    D1 = np.zeros((4, 4, 4), dtype=complex)
    D2 = np.zeros((4, 4, 4, 4), dtype=complex)
    for (mu, nu), (v, vt, vtt) in H.items():
        D1[mu, nu, 0] = vt
        D2[mu, nu, 0, 0] = vtt
        for i in range(3):
            D1[mu, nu, i + 1] = 1j * q[i] * v
            D2[mu, nu, 0, i + 1] = 1j * q[i] * vt
            D2[mu, nu, i + 1, 0] = 1j * q[i] * vt
            for j in range(3):
                D2[mu, nu, i + 1, j + 1] = -q[i] * q[j] * v
    # background inverse metric and Christoffels (coasting FLRW)
    ginv = np.diag([-1.0, 1 / a ** 2, 1 / a ** 2, 1 / a ** 2])
    Gam = np.zeros((4, 4, 4))  # Gam[lam,mu,nu]
    for i in range(3):
        Gam[0, i + 1, i + 1] = a * (1 / SQ3)      # a * adot
        Gam[i + 1, 0, i + 1] = Gam[i + 1, i + 1, 0] = 1.0 / t
    Hval = np.zeros((4, 4), dtype=complex)
    for (mu, nu), (v, vt, vtt) in H.items():
        Hval[mu, nu] = v
    # background-covariant derivative of h: NH[mu,nu,rho]
    NH = np.zeros((4, 4, 4), dtype=complex)
    for mu in range(4):
        for nu in range(4):
            for rho in range(4):
                val = D1[mu, nu, rho]
                for f in range(4):
                    val -= Gam[f, rho, mu] * Hval[f, nu] \
                        + Gam[f, rho, nu] * Hval[mu, f]
                NH[mu, nu, rho] = val
    # delta Gamma from covariant derivatives (includes delta g^-1 terms)
    dG = np.zeros((4, 4, 4), dtype=complex)
    for lam in range(4):
        for mu in range(4):
            for nu in range(4):
                s = 0.0
                for e in range(4):
                    s += ginv[lam, e] * (NH[nu, e, mu] + NH[mu, e, nu]
                                         - NH[mu, nu, e])
                dG[lam, mu, nu] = 0.5 * s
    # partial_t of NH: NHt[mu,nu,rho] = d_t NH (uses D1t and vt arrays)
    D1t = np.zeros((4, 4, 4), dtype=complex)
    Hvt = np.zeros((4, 4), dtype=complex)
    for (mu, nu), (v, vt, vtt) in H.items():
        Hvt[mu, nu] = vt
        D1t[mu, nu, 0] = vtt
        for i in range(3):
            D1t[mu, nu, i + 1] = 1j * q[i] * vt
    NHt = np.zeros((4, 4, 4), dtype=complex)
    for mu in range(4):
        for nu in range(4):
            for rho in range(4):
                val = D1t[mu, nu, rho]
                for f in range(4):
                    val -= Gam[f, rho, mu] * Hvt[f, nu] \
                        + Gam[f, rho, nu] * Hvt[mu, f]
                NHt[mu, nu, rho] = val
    # DD[lam,mu,nu,rho] = partial_rho dG (partial, not covariant)
    DD = np.zeros((4, 4, 4, 4), dtype=complex)
    for lam in range(4):
        for mu in range(4):
            for nu in range(4):
                s = 0.0
                for e in range(4):
                    s += ginv[lam, e] * (NHt[nu, e, mu] + NHt[mu, e, nu]
                                         - NHt[mu, nu, e])
                DD[lam, mu, nu, 0] = 0.5 * s
                for i in range(3):
                    DD[lam, mu, nu, i + 1] = 1j * q[i] * dG[lam, mu, nu]
    # delta R^a_{bcd} = nabla_c dG^a_{bd} - nabla_d dG^a_{bc}
    dR = np.zeros((4, 4, 4, 4), dtype=complex)
    for aa in range(4):
        for bb in range(4):
            for cc in range(4):
                for dd in range(4):
                    val = DD[aa, bb, dd, cc] - DD[aa, bb, cc, dd]
                    for e in range(4):
                        val += Gam[aa, cc, e] * dG[e, bb, dd] \
                            - Gam[aa, dd, e] * dG[e, bb, cc] \
                            - Gam[e, cc, bb] * dG[aa, e, dd] \
                            + Gam[e, dd, bb] * dG[aa, e, cc] \
                            - Gam[e, cc, dd] * dG[aa, bb, e] \
                            + Gam[e, dd, cc] * dG[aa, bb, e]
                    dR[aa, bb, cc, dd] = val
    # lower first index: R_abcd = g_bg[a,a] * dR^a_{bcd}
    gdiag = np.array([-1.0, a ** 2, a ** 2, a ** 2])
    R = dR * gdiag[:, None, None, None]
    # background-axes orthonormal: spatial legs /a
    Ro = np.zeros_like(R)
    for aa in range(4):
        for bb in range(4):
            for cc in range(4):
                for dd in range(4):
                    nsp = sum(1 for z in (aa, bb, cc, dd) if z > 0)
                    Ro[aa, bb, cc, dd] = R[aa, bb, cc, dd] / a ** nsp
    return R, Ro


def adm_blocks(phi, psi, Bv, h, q, t):
    I3 = np.eye(3)
    k2 = q @ q
    Q = psi[1] + phi[0]
    Qs = psi[2] + phi[1]
    D = lambda v: 1j * (np.outer(q, v) + np.outer(v, q))
    sig = -Q * I3 + h[1] / 2 + SQ3 * D(Bv[0]) / 2
    sigs = -Qs * I3 + h[2] / 2 + SQ3 * D(Bv[1]) / 2
    E = (-sigs - sig - phi[0] * I3 - 3 * np.outer(q, q) * phi[0]) / t ** 2
    H = (np.trace(sig) * I3 - sig
         + 3 * ((np.outer(q, q) - k2 * I3) * psi[0] - k2 * h[0] / 2)) / t ** 2
    M = -SQ3 / t ** 2 * np.einsum('jkl,k,il->ij', eps, 1j * q, sig)
    return E, H, M


def main():
    rng = np.random.default_rng(27742)
    errW = errE = 0.0
    dH = dM = 0.0
    for trial in range(40):
        t = float(rng.uniform(1.0, 1.3))
        q = rng.normal(size=3)
        k2 = q @ q
        n = q / np.sqrt(k2)
        P = np.eye(3) - np.outer(n, n)
        mk = lambda: rng.normal(size=3) + 1j * rng.normal(size=3)
        phi = mk(); psi = mk()
        Bv = np.array([P @ mk() for _ in range(3)])
        hh = []
        for _ in range(3):
            A = rng.normal(size=(3, 3)) + 1j * rng.normal(size=(3, 3))
            A = P @ (A + A.T) / 2 @ P
            A = A - P * np.trace(A) / 2
            hh.append(A)
        h = np.array(hh)
        sh = np.zeros((3, 3), dtype=complex)
        R, Ro = riemann_flrw(phi, psi, Bv, h, sh, q, t)
        ch = channels(Ro)
        Bp = Bv[1] / SQ3
        hxx = h[2] / 3.0
        W_ref = (3.0 / (2 * t ** 2)) * stf(
            -np.outer(q, q) * (phi[0] + psi[0]) - hxx / 2 + k2 * h[0] / 2
            - 1j * (np.outer(q, Bp) + np.outer(Bp, q)) / 2)
        errW = max(errW, np.max(np.abs(ch['W'] - W_ref)))
        E_ref, H_ref, M_ref = adm_blocks(phi, psi, Bv, h, q, t)
        errE = max(errE, np.max(np.abs(ch['E'] - E_ref)))
        dH = max(dH, np.max(np.abs(ch['H'] - H_ref)))
        dM = max(dM, np.max(np.abs(ch['M'] - M_ref)))
    print("40 generic SVT jets, FLRW-linearized contraction:")
    print(f"  max |W_mine - W_G2667| = {errW:.3e}")
    print(f"  max |E_mine - E_G2774| = {errE:.3e}")
    print(f"  max |H_mine - H_G2774| = {dH:.3e}")
    print(f"  max |M_mine - M_G2774| = {dM:.3e}")


if __name__ == '__main__':
    main()
