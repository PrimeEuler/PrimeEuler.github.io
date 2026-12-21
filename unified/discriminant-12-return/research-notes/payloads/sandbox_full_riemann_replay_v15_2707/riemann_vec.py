"""Vectorized linearized Riemann about the coasting FLRW background.

Independent contraction route (sandbox): the metric perturbation is
assembled mode-by-mode in cosmic (t, x) coordinates from the scalar /
vector / TT potentials, delta-Gamma is formed with BACKGROUND
covariant derivatives (which supplies the delta g^-1 and Gamma x h
terms), delta R = nabla deltaGamma - nabla deltaGamma with background
connections, and components are read in the background-axes
orthonormal frame (time leg x1, spatial legs 1/a) -- the frozen
normal-frame convention of the handoff.  No use is made of Gravity's
ADM/Sigma block formulas or of the G2684 screened-Weyl identity.

Jet convention: every potential is supplied as (value, d/ds, d^2/ds^2)
at the evaluation time, per Fourier mode q (field = sum c_q e^{i q.x}).
"""
import numpy as np

SQ3 = np.sqrt(3.0)


def riemann_modes(phi, psi, Bv, h, sh, Q, t):
    """phi, psi: (M,3); Bv: (M,3,3) [jet, i]; h: (M,3,3,3) [jet,i,j];
    sh: (M,3,3) [jet rows are (val,s,ss) packed as sh[:, :, :] with
    sh[m, a, i] = a-th s-jet of the i-th diagonal entry]; Q: (M,3).
    Returns Ro: (M,4,4,4,4) complex, background-axes orthonormal
    components of the linearized Riemann (perturbation only)."""
    M = Q.shape[0]
    a = t / SQ3
    I3 = np.eye(3)
    # ---- metric perturbation jets in (t,x): H[mu,nu] = (val, dt, dtt)
    Hv = np.zeros((M, 4, 4), dtype=complex)
    Ht = np.zeros((M, 4, 4), dtype=complex)
    Htt = np.zeros((M, 4, 4), dtype=complex)
    Hv[:, 0, 0] = -2 * phi[:, 0]
    Ht[:, 0, 0] = -2 * phi[:, 1] / t
    Htt[:, 0, 0] = -2 * (phi[:, 2] - phi[:, 1]) / t ** 2
    # g0i = -a Bv_i ; aF jets: dt = a(F+Fs)/t, dtt = a(Fs+Fss)/t^2
    Hv[:, 0, 1:] = -a * Bv[:, 0, :]
    Hv[:, 1:, 0] = -a * Bv[:, 0, :]
    Ht[:, 0, 1:] = -a * (Bv[:, 0, :] + Bv[:, 1, :]) / t
    Ht[:, 1:, 0] = Ht[:, 0, 1:]
    Htt[:, 0, 1:] = -a * (Bv[:, 1, :] + Bv[:, 2, :]) / t ** 2
    Htt[:, 1:, 0] = Htt[:, 0, 1:]
    # gij = a^2 F(s), F = -2 psi I + h + 2 diag(sh)
    F = np.zeros((M, 3, 3, 3), dtype=complex)  # [jet, i, j]
    shF = np.zeros((M, 3, 3, 3), dtype=complex)
    for i in range(3):
        shF[:, :, i, i] = 2 * sh[:, :, i]
    F = -2 * psi[:, :, None, None] * I3[None, None] + h + shF
    Gij_v = a ** 2 * F[:, 0]
    Gij_t = a ** 2 * (2 * F[:, 0] + F[:, 1]) / t
    Gij_tt = a ** 2 * (2 * F[:, 0] + 3 * F[:, 1] + F[:, 2]) / t ** 2
    Hv[:, 1:, 1:] = Gij_v
    Ht[:, 1:, 1:] = Gij_t
    Htt[:, 1:, 1:] = Gij_tt
    # ---- derivative arrays D1[mu,nu,rho] = d_rho h ; D1t = d_t D1
    D1 = np.zeros((M, 4, 4, 4), dtype=complex)
    D1t = np.zeros((M, 4, 4, 4), dtype=complex)
    D1[:, :, :, 0] = Ht
    D1t[:, :, :, 0] = Htt
    for i in range(3):
        D1[:, :, :, i + 1] = 1j * Q[:, i][:, None, None] * Hv
        D1t[:, :, :, i + 1] = 1j * Q[:, i][:, None, None] * Ht
    # ---- background connections
    ginv = np.diag([-1.0, 1 / a ** 2, 1 / a ** 2, 1 / a ** 2])
    Gam = np.zeros((4, 4, 4))
    for i in range(3):
        Gam[0, i + 1, i + 1] = a / SQ3
        Gam[i + 1, 0, i + 1] = Gam[i + 1, i + 1, 0] = 1.0 / t
    # ---- NH[mu,nu,rho] = nabla_rho h_{mu nu} (background covariant)
    NH = D1 - np.einsum('fru,zfn->zunr', Gam, Hv) \
        - np.einsum('frn,zuf->zunr', Gam, Hv)
    NHt = D1t - np.einsum('fru,zfn->zunr', Gam, Ht) \
        - np.einsum('frn,zuf->zunr', Gam, Ht)
    # ---- delta Gamma^lam_{mu nu}
    dG = 0.5 * np.einsum('le,znem->zlmn', ginv, NH) \
        + 0.5 * np.einsum('le,zemn->zlmn', ginv, NH) \
        - 0.5 * np.einsum('le,zmne->zlmn', ginv, NH)
    # ---- DD[lam,mu,nu,rho] = partial_rho dG
    DD = np.zeros((M, 4, 4, 4, 4), dtype=complex)
    DDt = 0.5 * np.einsum('le,znem->zlmn', ginv, NHt) \
        + 0.5 * np.einsum('le,zemn->zlmn', ginv, NHt) \
        - 0.5 * np.einsum('le,zmne->zlmn', ginv, NHt)
    DD[:, :, :, :, 0] = DDt
    for i in range(3):
        DD[:, :, :, :, i + 1] = 1j * Q[:, i][:, None, None, None] * dG
    # ---- delta R^a_{bcd} = nabla_c dG^a_{bd} - nabla_d dG^a_{bc}
    dR = DD.transpose(0, 1, 2, 4, 3) - DD  # [m,a,b,d,c]-[m,a,b,c,d] -> need care
    # DD[m,lam,mu,nu,rho]; nabla_c dG^a_{bd} = DD[...,a,b,d,c] + Gam terms
    DDc = DD.transpose(0, 1, 2, 4, 3)  # DDc[m,a,b,c,d] = DD[m,a,b,d,c]
    dR = DDc - DD
    # + Gam^a_{ce} dG^e_{bd} - Gam^a_{de} dG^e_{bc}
    dR = dR + np.einsum('ace,zebd->zabcd', Gam, dG) \
        - np.einsum('ade,zebc->zabcd', Gam, dG)
    # - Gam^e_{cb} dG^a_{ed} + Gam^e_{db} dG^a_{ec}
    dR = dR - np.einsum('ecb,zaed->zabcd', Gam, dG) \
        + np.einsum('edb,zaec->zabcd', Gam, dG)
    # - Gam^e_{cd} dG^a_{be} + Gam^e_{dc} dG^a_{be}
    dR = dR - np.einsum('ecd,zabe->zabcd', Gam, dG) \
        + np.einsum('edc,zabe->zabcd', Gam, dG)
    # ---- lower first index with background metric, orthonormal scale
    gdiag = np.array([-1.0, a ** 2, a ** 2, a ** 2])
    R = dR * gdiag[None, :, None, None, None]
    scale = np.ones((4, 4, 4, 4))
    for aa in range(4):
        for bb in range(4):
            for cc in range(4):
                for dd in range(4):
                    nsp = sum(1 for z in (aa, bb, cc, dd) if z > 0)
                    scale[aa, bb, cc, dd] = a ** (-nsp)
    return R * scale[None]


def channels_modes(Ro):
    """Ro: (M,4,4,4,4) orthonormal Riemann modes.
    Returns dict of (M,3,3) channel arrays + (M,) / (M,3) vectors."""
    M = Ro.shape[0]
    E = Ro[:, 0, 1:, 0, 1:]
    Rs = Ro[:, 1:, 1:, 1:, 1:]
    eps = np.zeros((3, 3, 3))
    for i in range(3):
        for j in range(3):
            for k in range(3):
                eps[i, j, k] = ((i - j) * (j - k) * (k - i)) / 2.0
    H = 0.25 * np.einsum('iab,jcd,zabcd->zij', eps, eps, Rs)
    # M_ij = -(1/2) eps_iab R_ab0j   (a,b spatial; last index spatial j)
    Mx = -0.5 * np.einsum('iab,zabj->zij', eps, Ro[:, 1:, 1:, 0, 1:])
    eta = np.array([-1.0, 1.0, 1.0, 1.0])
    Ric = np.zeros((M, 4, 4), dtype=complex)
    for aa in range(4):
        Ric += eta[aa] * Ro[:, aa, :, aa, :]
    Rsc = sum(eta[mu] * Ric[:, mu, mu] for mu in range(4))
    Ricsp = Ric[:, 1:, 1:]
    Ric00 = Ric[:, 0, 0]
    Ric0i = Ric[:, 0, 1:]
    I3 = np.eye(3)
    trH = np.trace(H, axis1=1, axis2=2)
    Ricsp_from_blocks = -E + trH[:, None, None] * I3[None] - H
    WP = E + 0.5 * Ricsp
    W = WP - (np.trace(WP, axis1=1, axis2=2) / 3.0)[:, None, None] * I3[None]
    P = Ricsp - (np.trace(Ricsp, axis1=1, axis2=2) / 3.0)[:, None, None] \
        * I3[None]
    A = W + 0.5 * P
    B = W - 0.5 * P
    return dict(E=E, H=H, M=Mx, Ric=Ric, Ricsp=Ricsp, Ric00=Ric00,
                Ric0i=Ric0i, Rsc=Rsc, W=W, P=P,
                Ricsp_from_blocks=Ricsp_from_blocks, A=A, B=B)
