#!/usr/bin/env python3
"""Gate 2538 K4 solid stress: independent variation of the frozen action
F(M) = C (det M)^(1/3) [1 + eta_s J],  J = tr(M^2)/(tr M)^2 - 1/3,
M^IJ = g^{mu nu} d_mu phi^I d_nu phi^J,  phi^I = x^I + pi^I,
T_munu = -F g_munu + 2 F_,M^IJ d_mu phi^I d_nu phi^J   (C = kappa = 1,
eta_s = 3/4), signature -+++, background a(t) = t/sqrt(3), phi^I = x^I.

Parent conventions recovered from the ledger (do not re-derive signs):
- scalar (v15.1315/v15.1314): phi^I = x^I + d^I P  ->  pi_i = d_i P;
  runner p == P (mode equation identical). delta rho_s (normal frame)
  = (C/a^2)(2 Psi_N + (2/3) lap P); delta p_x - delta p_z
  = 8 eta_s C k^2 P/(9 a^2) for k along z.
- vector (v15.1318): phi^I = x^I - f^I (MINUS sign) -> pi_i = -f_i
  transverse; runner v == f. delta T^0_y,solid = (2C/3)(f_V' - B_V/a),
  delta T^y_z,solid = -4 eta_s C i k f_V/(9 a^2), for g_0y = -a B_V.
- background (v15.833/v15.2431): rho_s = C/a^2 = 3/t^2, p_s = -rho_s/3,
  T_tet,bg = diag(3,-1,-1,-1)/t^2 = G_tet,bg at kappa = C = 1.

Everything here is additive code; the exact functional T_exact is the
primary object and delta_T its analytic linearization, cross-checked
against centred epsilon-differences of T_exact and against the parent
component formulas on synthetic single modes.
"""
import numpy as np
from math import sqrt

SQ3 = sqrt(3.0)
C_SOL = 1.0
ETA_S = 0.75


def F_of_M(M, C=C_SOL, eta=ETA_S):
    D = np.linalg.det(M)
    S1 = np.trace(M)
    S2 = np.trace(M @ M)
    J = S2 / S1 ** 2 - 1.0 / 3.0
    return C * D ** (1.0 / 3.0) * (1.0 + eta * J)


def dF_dM(M, C=C_SOL, eta=ETA_S):
    """Matrix G^IJ with delta F = sum_IJ G^IJ delta M^IJ (M symmetric)."""
    D = np.linalg.det(M)
    Minv = np.linalg.inv(M)
    S1 = np.trace(M)
    S2 = np.trace(M @ M)
    J = S2 / S1 ** 2 - 1.0 / 3.0
    D13 = D ** (1.0 / 3.0)
    # d(D^(1/3)) = (1/3) D^(1/3) tr(Minv dM)
    # dJ = tr([2M/S1^2 - 2 S2 I/S1^3] dM)
    return C * D13 * ((1.0 / 3.0) * (1.0 + eta * J) * Minv
                       + eta * (2.0 * M / S1 ** 2 - 2.0 * S2 * np.eye(3) / S1 ** 3))


def T_exact(g, dphi, C=C_SOL, eta=ETA_S):
    """Exact T_munu at one event. g: (4,4) covariant; dphi[mu, I] =
    d_mu phi^I (I = 0..2 material). Returns (4,4) covariant T."""
    ginv = np.linalg.inv(g)
    M = dphi.T @ ginv @ dphi
    F = F_of_M(M, C, eta)
    G = dF_dM(M, C, eta)
    return -F * g + 2.0 * (dphi @ G @ dphi.T)


def background(t):
    """Background (g, dphi) at proper time t: a = t/sqrt3, phi^I = x^I."""
    a = t / SQ3
    g = np.diag([-1.0, a * a, a * a, a * a])
    dphi = np.zeros((4, 3))
    for i in range(3):
        dphi[i + 1, i] = 1.0
    return g, dphi


def delta_T(t, dg, ddphi, C=C_SOL, eta=ETA_S):
    """Analytic first-order delta T_munu (coordinates) at time t.
    dg: (4,4) metric perturbation; ddphi[mu, I] = d_mu pi^I perturbation
    (mu=0 row: pi-dot^I; mu=i+1 row: d_i pi^I)."""
    g, Phib = background(t)
    ginv = np.linalg.inv(g)
    Mb = Phib.T @ ginv @ Phib
    Fb = F_of_M(Mb, C, eta)
    Gb = dF_dM(Mb, C, eta)
    dginv = -ginv @ dg @ ginv
    dM = ddphi.T @ ginv @ Phib + Phib.T @ dginv @ Phib + Phib.T @ ginv @ ddphi
    dF = np.sum(Gb * dM)
    # delta of dF_dM along dM by centred difference on the matrix function
    eps = 1e-6
    dG = (dF_dM(Mb + eps * dM, C, eta) - dF_dM(Mb - eps * dM, C, eta)) / (2 * eps)
    dT = -dF * g - Fb * dg + 2.0 * (ddphi @ Gb @ Phib.T
                                    + Phib @ Gb @ ddphi.T
                                    + Phib @ dG @ Phib.T)
    return dT, dict(M_bg=Mb, F_bg=Fb, dM=dM, dF=dF)


def delta_T_eps(t, dg, ddphi, eps=1e-5, C=C_SOL, eta=ETA_S):
    """Independent route: centred epsilon-difference of T_exact along
    the perturbation direction (full amplitude), for cross-checks."""
    g, Phib = background(t)
    Tp = T_exact(g + eps * dg, Phib + eps * ddphi, C, eta)
    Tm = T_exact(g - eps * dg, Phib - eps * ddphi, C, eta)
    return (Tp - Tm) / (2 * eps)


# ------------------------------------------------------------ self-tests
def _mode_scalar(t, k, Pamp, Psi, Phi):
    """Single scalar mode k along z, amplitude Pamp (complex ok):
    pi_i = d_i P -> ddphi[i, I] = -k_i k_I Pamp (Fourier, e^{+ikx});
    Newtonian gauge dg00 = -2 Phi, dg_ij = -2 a^2 Psi delta_ij."""
    a = t / SQ3
    dg = np.zeros((4, 4), dtype=complex)
    dg[0, 0] = -2 * Phi
    for i in range(3):
        dg[i + 1, i + 1] = -2 * a * a * Psi
    ddphi = np.zeros((4, 3), dtype=complex)
    kk = np.array([0.0, 0.0, k])
    for i in range(3):
        for I in range(3):
            ddphi[i + 1, I] = -kk[i] * kk[I] * Pamp
    return dg, ddphi


def selftest():
    out = {}
    rng = np.random.default_rng(2538)
    # 1) background stress from the exact functional
    for t in (1.0, 1.04, 2.0):
        g, dphi = background(t)
        T = T_exact(g, dphi)
        a = t / SQ3
        want = np.diag([C_SOL / a ** 2, -C_SOL / 3, -C_SOL / 3, -C_SOL / 3])
        out[f"bg_coord_t{t}"] = float(np.abs(T - want).max())
        # tetrad: e0 = d_t, ei = (1/a) d_i
        Tt = np.diag([1.0, 1 / a, 1 / a, 1 / a]) @ T @ np.diag([1.0, 1 / a, 1 / a, 1 / a])
        want_t = np.diag([3.0, -1.0, -1.0, -1.0]) / t ** 2
        out[f"bg_tetrad_t{t}"] = float(np.abs(Tt - want_t).max())
    # 2) analytic delta_T vs epsilon-difference on random inputs
    worst = 0.0
    for _ in range(20):
        t = 1.0 + 0.1 * rng.random()
        dg = rng.normal(size=(4, 4)); dg = 1e-2 * (dg + dg.T) / 2
        ddphi = 1e-2 * rng.normal(size=(4, 3)) + 0j
        dgc = dg.astype(complex)
        dTa, _ = delta_T(t, dgc, ddphi)
        dTe = delta_T_eps(t, dgc, ddphi)
        worst = max(worst, float(np.abs(dTa - dTe).max()))
    out["deltaT_vs_eps_random"] = worst
    # 3) scalar parent formulas (v15.1314 rho, v15.1315 pressure split)
    t, k = 1.03, 2.0
    Pamp, Psi, Phi = 3e-4, 1e-3, -2e-3
    dg, ddphi = _mode_scalar(t, k, Pamp, Psi, Phi)
    dT, info = delta_T(t, dg, ddphi)
    a = t / SQ3
    F0 = C_SOL / a ** 2
    # normal-frame density: delta rho = delta T_00 - 2 Phi T_bg,00
    drho = (dT[0, 0] - 2 * Phi * F0).real
    drho_want = F0 * (2 * Psi - (2.0 / 3.0) * k ** 2 * Pamp)
    out["scalar_drho_vs_v151314"] = float(abs(drho - drho_want))
    # tetrad STF pressure split: delta T_xx - delta T_zz (tetrad = coord/a^2)
    dp = (dT[1, 1] - dT[3, 3]).real / a ** 2
    dp_want = 8 * ETA_S * C_SOL * k ** 2 * Pamp / (9 * a ** 2)
    out["scalar_dp_vs_v151315"] = float(abs(dp - dp_want))
    # Gravity U-formulas: trU and STF against delta T tetrad
    U = np.zeros((3, 3))
    H = np.zeros((3, 3))
    for i in range(3):
        H[i, i] = -2 * Psi
    for i in range(3):
        for j in range(3):
            U[i, j] = -H[i, j] + (ddphi[i + 1, j] + ddphi[j + 1, i]).real
    drho_U = F0 * np.trace(U) / 3
    out["scalar_drho_vs_Uformula"] = float(abs(drho - drho_U))
    USTF = U - np.trace(U) * np.eye(3) / 3
    dTstf = (dT[1:4, 1:4] / a ** 2)
    dTstf = dTstf - np.trace(dTstf) * np.eye(3) / 3
    out["scalar_STF_vs_Uformula"] = float(
        np.abs(dTstf - (4 * ETA_S * F0 / 9) * USTF).max())
    # 4) vector parent formulas (v15.1318): k along z, pol y,
    # pi_y = -f_V, g_0y = -a B_V; check MIXED delta T^0_y and T^y_z.
    fV, fVd, BV = 2e-4, 5e-4, 1e-3
    dg = np.zeros((4, 4), dtype=complex)
    dg[0, 2] = dg[2, 0] = -a * BV
    ddphi = np.zeros((4, 3), dtype=complex)
    ddphi[0, 1] = -fVd            # pi-dot_y = -f_V'
    ddphi[3, 1] = -1j * k * fV    # d_z pi_y = -i k f_V (pi_y = -f_V e^{ikz})
    dT, _ = delta_T(t, dg, ddphi)
    g, _ = background(t)
    ginv = np.linalg.inv(g)
    dg_inv = -ginv @ dg @ ginv
    Tbg = T_exact(g, background(t)[1])
    dTmix = dg_inv @ Tbg + ginv @ dT   # delta T^mu_nu to first order
    want_0y = (2 * C_SOL / 3) * (fVd - BV / a)
    out["vector_dT0y_vs_v151318"] = float(abs(dTmix[0, 2] - want_0y))
    want_yz = -4 * ETA_S * C_SOL * 1j * k * fV / (9 * a ** 2)
    out["vector_dTyz_vs_v151318"] = float(abs(dTmix[2, 3] - want_yz))
    # Gravity w formula: tetrad T_0y = (2C/(3a)) w_y, w_y = pi-dot_y + B_V/a
    T0y_tet = (dT[0, 2] / a).real  # e0 = d_t, ey = (1/a) d_y at bg order
    w_y = -fVd + BV / a
    out["vector_T0y_tet_vs_wformula"] = float(
        abs(T0y_tet - (2 * C_SOL / (3 * a)) * w_y))
    return out


if __name__ == "__main__":
    import json
    res = selftest()
    for k, v in res.items():
        print(f"{k}: {v:.3e}")
    print("SOLID SELFTEST DONE")
