#!/usr/bin/env python3
"""Gate 2578 (v15.2493) Fermi-Walker transport machinery.

Prescribed mirrored closed worldlines of gate 2575 in comoving
coordinates, transported in a general metric supplied by a provider
with metric_g_dg(t, X) -> (g, dg), dg[lam,mu,nu] = d_lam g_{mu,nu}.

Routes:
 (A) coordinate route: full FW equation for the 4x3 spatial frame,
     dS/dtau = [-Gamma(U) + U x (A^T g) - A x (U^T g)] S,
     A = DU/dtau the exact 4-acceleration of the prescribed worldline.
     Initial/final frames identified through the canonical boost of
     the slice-normal tetrad at the common endpoint events.
 (B) decomposition route: canonical boost-frame equation in the
     slice-normal tetrad (spatial legs = positive symmetric square
     root of the spatial metric),
     Omega = -[B^-1 dB/ds + B^-1 C_s B]_sp,  dW/ds = Omega W.
 (C) matched flat Thomas comparator: flat FW transport driven by the
     actual peculiar-velocity history v(s) measured in route (B).
"""
import numpy as np
from scipy.integrate import solve_ivp
from scipy.linalg import logm

SQ3 = np.sqrt(3.0)
ETA = np.diag([-1.0, 1.0, 1.0, 1.0])
CENTER = np.array([2 * np.pi] * 3)


# ---------------------------------------------------------------- paths
class Path:
    """Gate 2575 mirrored loop: theta=2pi(3s^2-2s^3),
    offset = r sin(theta) a1 + sign * r (1-cos(theta)) a2,
    s = ln(t/ti)/ln(tf/ti) (chi = sqrt3 ln t for coasting)."""

    def __init__(self, beta, sign, ti=1.02, tf=1.06, base=None,
                 axes=(0, 1)):
        self.beta = beta; self.sign = sign
        self.ti = ti; self.tf = tf
        self.L = np.log(tf / ti)
        self.dchi = SQ3 * self.L
        self.r = beta * self.dchi / (3 * np.pi)
        self.base = CENTER.copy() if base is None else np.array(base, float)
        self.axes = axes

    def t_of_s(self, s):
        return self.ti * np.exp(self.L * s)

    def dtds(self, s):
        return self.L * self.t_of_s(s)

    def _theta(self, s):
        th = 2 * np.pi * (3 * s * s - 2 * s ** 3)
        dth = 12 * np.pi * s * (1 - s)
        ddth = 12 * np.pi * (1 - 2 * s)
        return th, dth, ddth

    def X_of_s(self, s):
        th, _, _ = self._theta(s)
        o = np.zeros(3)
        o[self.axes[0]] = self.r * np.sin(th)
        o[self.axes[1]] = self.sign * self.r * (1 - np.cos(th))
        return self.base + o

    def kin(self, s):
        """(t, X, w=dx/dt, dw/dt) at parameter s."""
        t = self.t_of_s(s)
        dts = self.L * t            # dt/ds
        ddts = self.L * self.L * t  # d2t/ds2
        th, dth, ddth = self._theta(s)
        o1 = np.zeros(3); o2 = np.zeros(3)
        a1, a2 = self.axes
        o1[a1] = self.r * np.cos(th) * dth
        o1[a2] = self.sign * self.r * np.sin(th) * dth
        o2[a1] = self.r * (-np.sin(th) * dth ** 2 + np.cos(th) * ddth)
        o2[a2] = self.sign * self.r * (np.cos(th) * dth ** 2
                                       + np.sin(th) * ddth)
        X = self.X_of_s(s)
        w = o1 / dts
        dwdt = o2 / dts ** 2 - o1 * ddts / dts ** 3
        return t, X, w, dwdt


class StraightPath:
    """Gate-2583 straight excursion in the global comoving chart:
    t(s) as in Path (chi = sqrt3 ln t), offset
    +/- (beta * dchi/pi) sin^2(pi s) e_axis, so the peculiar speed
    dx/dchi = +/- beta sin(2 pi s) e_axis peaks at beta."""

    def __init__(self, beta, sign, ti=1.02, tf=1.06, base=None, axis=1):
        self.beta = beta; self.sign = sign
        self.ti = ti; self.tf = tf
        self.L = np.log(tf / ti)
        self.dchi = SQ3 * self.L
        self.base = CENTER.copy() if base is None else np.array(base, float)
        self.axis = axis

    def t_of_s(self, s):
        return self.ti * np.exp(self.L * s)

    def dtds(self, s):
        return self.L * self.t_of_s(s)

    def X_of_s(self, s):
        o = np.zeros(3)
        o[self.axis] = self.sign * (self.beta * self.dchi / np.pi) \
            * np.sin(np.pi * s) ** 2
        return self.base + o

    def kin(self, s):
        t = self.t_of_s(s)
        dts = self.L * t
        ddts = self.L * self.L * t
        amp = self.sign * self.beta * self.dchi / np.pi
        o1 = np.zeros(3); o2 = np.zeros(3)
        o1[self.axis] = amp * np.pi * np.sin(2 * np.pi * s)
        o2[self.axis] = amp * 2 * np.pi ** 2 * np.cos(2 * np.pi * s)
        w = o1 / dts
        dwdt = o2 / dts ** 2 - o1 * ddts / dts ** 3
        return t, self.X_of_s(s), w, dwdt


# ------------------------------------------------------------- providers
class FLRWProvider:
    """Analytic coasting FLRW: g = diag(-1, a^2, a^2, a^2), a = t/sqrt3."""

    def metric_g_dg(self, t, X):
        a2 = t * t / 3.0
        g = np.diag([-1.0, a2, a2, a2])
        dg = np.zeros((4, 4, 4))
        for i in range(3):
            dg[0, i + 1, i + 1] = 2 * t / 3.0
        return g, dg


class EvalProvider:
    def __init__(self, evaluator):
        self.ev = evaluator

    def metric_g_dg(self, t, X):
        return self.ev.metric_g_dg(t, X)


# -------------------------------------------------------------- geometry
def christoffel(g, dg):
    ginv = np.linalg.inv(g)
    Gam = np.zeros((4, 4, 4))
    for mu in range(4):
        for nu in range(4):
            for sg in range(4):
                Gam[mu, nu, sg] = 0.5 * np.sum(
                    ginv[mu] * (dg[nu, :, sg] + dg[sg, :, nu]
                                - dg[:, nu, sg]))
    return Gam, ginv


def slice_normal_tetrad(g, ginv):
    """T columns [n, E1, E2, E3]; n unit slice normal; Ei spatial,
    Ei^0 = 0, spatial part = gamma^{-1/2} (positive symmetric sqrt
    inverse of the spatial metric gamma_ij = g_ij)."""
    alpha = 1.0 / np.sqrt(-ginv[0, 0])
    beta = ginv[0, 1:] * alpha * alpha
    n = np.zeros(4); n[0] = 1.0 / alpha; n[1:] = -beta / alpha
    gam = g[1:, 1:]
    w, V = np.linalg.eigh(gam)
    assert np.all(w > 0), "spatial metric not positive definite"
    ginvhalf = (V * (1.0 / np.sqrt(w))) @ V.T
    T = np.zeros((4, 4)); T[:, 0] = n
    T[1:, 1:] = ginvhalf
    return T


def boost_matrix(v):
    """Canonical (rotationless) boost in tetrad components sending
    the time axis to gamma(1, v)."""
    v = np.asarray(v, float)
    v2 = v @ v
    gam = 1.0 / np.sqrt(1.0 - v2)
    B = np.eye(4)
    B[0, 0] = gam; B[0, 1:] = gam * v; B[1:, 0] = gam * v
    if v2 > 0:
        B[1:, 1:] = np.eye(3) + (gam - 1.0) * np.outer(v, v) / v2
    return B


def canonical_tetrad(g, ginv, U):
    """(T_boost, v, gamma_n): slice-normal tetrad boosted by the
    canonical boost to the rest frame of U; v = peculiar velocity of
    U in the slice-normal tetrad."""
    T = slice_normal_tetrad(g, ginv)
    Uh = np.linalg.solve(T, U)
    gam_n = Uh[0]
    v = Uh[1:] / gam_n
    Tb = T @ boost_matrix(v)
    return Tb, v, gam_n


def worldline_kinematics(provider, path, s):
    """(t, X, U, A, Nfac, g, dg, Gam) for the prescribed worldline."""
    t, X, w, dwdt = path.kin(s)
    g, dg = provider.metric_g_dg(t, X)
    Uh = np.r_[1.0, w]                       # dx^mu/dt
    Q = Uh @ g @ Uh
    Nfac = np.sqrt(-Q)                       # dtau/dt
    U = Uh / Nfac
    # dQ/dt along path: dX^lam/dt = Uh^lam
    dQ = sum(Uh[l] * (Uh @ dg[l] @ Uh) for l in range(4))
    dQ += 2.0 * (g @ Uh) @ np.r_[0.0, dwdt]
    dNfac = -dQ / (2.0 * Nfac)
    dUdt = np.r_[0.0, dwdt] / Nfac - Uh * dNfac / Nfac ** 2
    Gam, ginv = christoffel(g, dg)
    A = dUdt / Nfac + np.einsum('mns,n,s->m', Gam, U, U)
    return dict(t=t, X=X, U=U, A=A, Nfac=Nfac, g=g, dg=dg, Gam=Gam,
                ginv=ginv, w=w)


# ------------------------------------------------------- route A: coords
def transport_coordinate(provider, path, rtol=1e-11, atol=1e-13,
                         nsample=41):
    kin0 = worldline_kinematics(provider, path, 0.0)
    Tb0, _, _ = canonical_tetrad(kin0["g"], kin0["ginv"], kin0["U"])
    Y0 = Tb0[:, 1:]

    def rhs(s, y):
        s = min(max(s, 0.0), 1.0)  # solver step-size probes may overshoot
        kin = worldline_kinematics(provider, path, s)
        U, A, g, Gam = kin["U"], kin["A"], kin["g"], kin["Gam"]
        Y = y[:12].reshape(4, 3)
        Gmat = np.einsum('mns,n->ms', Gam, U)      # Gamma(U)^mu_sigma
        F = -Gmat + np.outer(U, A @ g) - np.outer(A, U @ g)
        dY = kin["Nfac"] * path.dtds(s) * (F @ Y)
        dtau = kin["Nfac"] * path.dtds(s)
        return np.r_[dY.ravel(), dtau]

    y0 = np.r_[Y0.ravel(), 0.0]
    sol = solve_ivp(rhs, [0, 1], y0, method="DOP853", rtol=rtol,
                    atol=atol, dense_output=True)
    assert sol.success, sol.message
    Y1 = sol.y[:12, -1].reshape(4, 3)
    tau = sol.y[12, -1]
    kin1 = worldline_kinematics(provider, path, 1.0)
    Tb1, _, _ = canonical_tetrad(kin1["g"], kin1["ginv"], kin1["U"])
    R = Tb1[:, 1:].T @ kin1["g"] @ Y1
    # diagnostics on samples
    diag = dict(gram=0.0, udots=0.0, unorm=0.0, uorth_a=0.0,
                endpos=0.0, nfev=int(sol.nfev))
    for s in np.linspace(0, 1, nsample):
        kin = worldline_kinematics(provider, path, s)
        Ys = sol.sol(s)[:12].reshape(4, 3)
        g = kin["g"]; U = kin["U"]; A = kin["A"]
        diag["gram"] = max(diag["gram"],
                           np.max(np.abs(Ys.T @ g @ Ys - np.eye(3))))
        diag["udots"] = max(diag["udots"],
                            np.max(np.abs(U @ g @ Ys)))
        diag["unorm"] = max(diag["unorm"], abs(U @ g @ U + 1.0))
        diag["uorth_a"] = max(diag["uorth_a"], abs(U @ g @ A))
    diag["endpos"] = float(np.max(np.abs(
        path.X_of_s(1.0) - path.X_of_s(0.0))))
    out = dict(R=R, Y1=Y1, tau=tau, diag=diag,
               U_end=kin1["U"], U_start=kin0["U"],
               Tb_end=Tb1, Tb_start=Tb0)
    return out


# ------------------------------------------- route B: boost-frame split
def _tetrad_along(provider, path, s, rot=None):
    """Slice-normal tetrad (optionally spatially rotated by rot(s),
    a 3x3) and worldline data at s."""
    kin = worldline_kinematics(provider, path, s)
    T = slice_normal_tetrad(kin["g"], kin["ginv"])
    if rot is not None:
        R4 = np.eye(4); R4[1:, 1:] = rot(s)
        T = T @ R4
    return kin, T


def _conn_tetrad(provider, path, s, rot=None, h=2e-6):
    """C_s = T^-1 (dT/ds + Gamma(dx/ds) T): tetrad connection along
    the worldline per unit s. dT/ds by centered differences."""
    kin, T = _tetrad_along(provider, path, s, rot)
    sp = min(s + h, 1.0); sm = max(s - h, 0.0)
    _, Tp = _tetrad_along(provider, path, sp, rot)
    _, Tm = _tetrad_along(provider, path, sm, rot)
    dT = (Tp - Tm) / (sp - sm)
    dxds = path.dtds(s) * np.r_[1.0, kin["w"]]
    M = np.einsum('mns,n->ms', kin["Gam"], dxds)
    C = np.linalg.solve(T, dT + M @ T)
    Uh = np.linalg.solve(T, kin["U"])
    v = Uh[1:] / Uh[0]
    return C, v, kin, T


def omega_of_s(provider, path, s, rot=None, h=2e-6):
    C, v, kin, T = _conn_tetrad(provider, path, s, rot)
    sp = min(s + h, 1.0); sm = max(s - h, 0.0)
    _, vp, _, _ = _conn_tetrad(provider, path, sp, rot)
    _, vm, _, _ = _conn_tetrad(provider, path, sm, rot)
    dv = (vp - vm) / (sp - sm)
    B = boost_matrix(v)
    Binv = np.linalg.inv(B)
    # dB/ds from dv/ds analytically through boost_matrix derivative:
    gam = 1.0 / np.sqrt(1.0 - v @ v)
    dg = gam ** 3 * (v @ dv)
    dB = np.zeros((4, 4))
    dB[0, 0] = dg; dB[0, 1:] = dg * v + gam * dv; dB[1:, 0] = dB[0, 1:]
    v2 = v @ v
    if v2 > 0:
        dB[1:, 1:] = (dg * np.outer(v, v) / v2
                      + (gam - 1.0) * (np.outer(dv, v)
                                       + np.outer(v, dv)) / v2
                      - (gam - 1.0) * np.outer(v, v)
                      * (2.0 * (v @ dv)) / v2 ** 2)
    tot = Binv @ dB + Binv @ C @ B
    return -tot[1:, 1:], tot, v


def omega_split(provider, path, s, rot=None, h=2e-6):
    """(Omega, boost_block, conn_block): the two spatial blocks of
    B^-1 dB/ds and B^-1 C_s B separately (Omega = -(sum))."""
    C, v, kin, T = _conn_tetrad(provider, path, s, rot)
    sp = min(s + h, 1.0); sm = max(s - h, 0.0)
    _, vp, _, _ = _conn_tetrad(provider, path, sp, rot)
    _, vm, _, _ = _conn_tetrad(provider, path, sm, rot)
    dv = (vp - vm) / (sp - sm)
    B = boost_matrix(v)
    Binv = np.linalg.inv(B)
    gam = 1.0 / np.sqrt(1.0 - v @ v)
    dg = gam ** 3 * (v @ dv)
    dB = np.zeros((4, 4))
    dB[0, 0] = dg; dB[0, 1:] = dg * v + gam * dv; dB[1:, 0] = dB[0, 1:]
    v2 = v @ v
    if v2 > 0:
        dB[1:, 1:] = (dg * np.outer(v, v) / v2
                      + (gam - 1.0) * (np.outer(dv, v)
                                       + np.outer(v, dv)) / v2
                      - (gam - 1.0) * np.outer(v, v)
                      * (2.0 * (v @ dv)) / v2 ** 2)
    bb = (Binv @ dB)[1:, 1:]
    cb = (Binv @ C @ B)[1:, 1:]
    return -(bb + cb), bb, cb, v


def transport_decomposition(provider, path, rtol=1e-10, atol=1e-12,
                            rot=None):
    def rhs(s, y):
        s = min(max(s, 0.0), 1.0)  # solver step-size probes may overshoot
        Om, _, _ = omega_of_s(provider, path, s, rot)
        W = y.reshape(3, 3)
        return (Om @ W).ravel()

    sol = solve_ivp(rhs, [0, 1], np.eye(3).ravel(), method="DOP853",
                    rtol=rtol, atol=atol, max_step=0.05)
    assert sol.success, sol.message
    return sol.y[:, -1].reshape(3, 3), int(sol.nfev)


# --------------------------------------- route C: matched flat Thomas
def transport_flat_matched(v_of_s, rtol=1e-11, atol=1e-13, h=1e-6):
    """Flat FW transport for prescribed tetrad velocity history v(s).
    Returns W = rotation of the transported frame relative to the
    canonical boost frame at s=1 (v(1)=v(0) for our histories)."""
    def U_of(s):
        v = v_of_s(s)
        gam = 1.0 / np.sqrt(1.0 - v @ v)
        return gam * np.r_[1.0, v]

    def rhs(s, y):
        s = min(max(s, 0.0), 1.0)  # solver step-size probes may overshoot
        sp = min(s + h, 1.0); sm = max(s - h, 0.0)
        dU = (U_of(sp) - U_of(sm)) / (sp - sm)
        U = U_of(s)
        F = np.outer(U, dU @ ETA) - np.outer(dU, U @ ETA)
        return (F @ y.reshape(4, 3)).ravel()

    B0 = boost_matrix(v_of_s(0.0))
    sol = solve_ivp(rhs, [0, 1], B0[:, 1:].ravel(), method="DOP853",
                    rtol=rtol, atol=atol)
    assert sol.success, sol.message
    Y1 = sol.y[:, -1].reshape(4, 3)
    B1 = boost_matrix(v_of_s(1.0))
    return B1[:, 1:].T @ ETA @ Y1


# ------------------------------------------------------------- reporting
def axis_angle(R):
    """Principal axis-angle: angle in [0, pi] from the trace, axis
    from logm (branch: principal log). Also signed z-angle."""
    tr = np.clip((np.trace(R) - 1.0) / 2.0, -1.0, 1.0)
    ang = float(np.arccos(tr))
    L = logm(R)
    Lr = np.real(L)
    ax = np.array([Lr[2, 1], Lr[0, 2], Lr[1, 0]])
    n = np.linalg.norm(ax)
    axis = (ax / n).tolist() if n > 1e-12 else [0.0, 0.0, 0.0]
    return dict(angle_deg=float(np.degrees(ang)), axis=axis,
                angle_log_deg=float(np.degrees(n)),
                signed_z_deg=float(np.degrees(
                    np.arctan2(R[1, 0], R[0, 0]))),
                det=float(np.linalg.det(R)),
                ortho_err=float(np.max(np.abs(R.T @ R - np.eye(3)))))


def rel_rotation(Rm, Rp):
    """Relative rotation R_-^T R_+ and its axis-angle report."""
    Rrel = Rm.T @ Rp
    out = axis_angle(Rrel)
    out["R"] = Rrel.tolist()
    return out
