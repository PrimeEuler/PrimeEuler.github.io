#!/usr/bin/env python3
"""Gate 2598 (v15.2516) shared machinery.

- extract_M_correct: Route-A mixed-curvature extraction with the
  mathematically correct tetrad transform (tetrad vectors as COLUMNS
  of T). Validated in test_tetrad_convention.py: gate-2580 identity
  and rotation covariance at machine precision for general tetrads.
  (extract.extract_M uses a transposed einsum; it agrees only for
  tetrads whose matrix is symmetric in the relevant blocks, e.g.
  slice-normal with zero shift admixture -- see run report.)
- CentralFW: the central coordinate-rest worldline at a base point,
  its FW tetrad integrated from the actual canonical endpoint rest
  tetrad, U/A samples, proper jerk by two independent routes, and
  Route-A M along the worldline in the FW tetrad.
"""
import sys
import numpy as np
from scipy.integrate import solve_ivp
from scipy.interpolate import CubicSpline

sys.path.insert(0, "/home/hatch/workspace/d12/lane_b/sandbox/runs/fw_k4_v2493")
sys.path.insert(0, "/home/hatch/workspace/d12/lane_b/sandbox/runs/"
                   "2026-12-12-v152431-solid-closure/work")
import fw  # noqa: E402
from extract import EPS  # noqa: E402
from curv import curvature  # noqa: E402

BASE = fw.CENTER + np.array([0.7, -0.5, 0.3])
TI, TF = 1.02, 1.06


def extract_M_correct(g, dg, ddg, T):
    """T: 4x4, columns = tetrad vectors (T[:,0] timelike unit)."""
    cur = curvature(g, dg, ddg)
    Rlow, Ric, C = cur["Rlow"], cur["Ric"], cur["C"]
    Rt = np.einsum('ma,nb,rc,sd,mnrs->abcd', T, T, T, T, Rlow)
    Ct = np.einsum('ma,nb,rc,sd,mnrs->abcd', T, T, T, T, C)
    Rict = T.T @ Ric @ T
    M = np.zeros((3, 3)); B = np.zeros((3, 3))
    for k in range(3):
        M[:, k] = -0.5 * np.einsum('iab,ab->i', EPS, Rt[1:, 1:, 0, k + 1])
        B[k, :] = 0.5 * np.einsum('iab,ab->i', EPS, Ct[k + 1, 0, 1:, 1:])
    Ric0 = Rict[0, 1:]
    ident = B.T + 0.5 * np.einsum('ikj,j->ik', EPS, Ric0)
    return dict(M=M, B=B, Ric0=Ric0,
                identity_resid=float(np.max(np.abs(M - ident))),
                Rsc=cur["Rsc"], B_trace=float(np.trace(B)))


def ric0_of(M):
    """Axial flux vector of a 3x3: Ric0_j = eps_ikj M_ik (so that the
    antisymmetric part of M is eps_ikj Ric0_j / 2)."""
    return np.einsum('ik,ikj->j', M, EPS)


def central_path(base=BASE, ti=TI, tf=TF):
    return fw.StraightPath(0.0, 1, ti=ti, tf=tf, base=base, axis=0)


def integrate_central(provider, base=BASE, ti=TI, tf=TF,
                      rtol=1e-11, atol=1e-13):
    """Integrate the FW tetrad of the coordinate-rest central
    worldline starting from the canonical endpoint rest tetrad.
    Returns dict with dense-output sampler."""
    path = central_path(base, ti, tf)
    kin0 = fw.worldline_kinematics(provider, path, 0.0)
    Tb0, _, _ = fw.canonical_tetrad(kin0["g"], kin0["ginv"], kin0["U"])
    Y0 = Tb0[:, 1:]

    def rhs(s, y):
        s = min(max(s, 0.0), 1.0)
        kin = fw.worldline_kinematics(provider, path, s)
        U, A, g, Gam = kin["U"], kin["A"], kin["g"], kin["Gam"]
        Y = y[:12].reshape(4, 3)
        Gmat = np.einsum('mns,n->ms', Gam, U)
        F = -Gmat + np.outer(U, A @ g) - np.outer(A, U @ g)
        fac = kin["Nfac"] * path.dtds(s)
        return np.r_[fac * (F @ Y).ravel(), fac]

    sol = solve_ivp(rhs, [0, 1], np.r_[Y0.ravel(), 0.0], method="DOP853",
                    rtol=rtol, atol=atol, dense_output=True)
    assert sol.success, sol.message
    return dict(path=path, sol=sol, Tb0=Tb0, U0=kin0["U"],
                nfev=int(sol.nfev))


def sample_central(provider, run, ss):
    """At parameter values ss: t, X, U, A, g, Gam, Nfac, Y (FW triad),
    tau, A_fw (triad components of A)."""
    path, sol = run["path"], run["sol"]
    out = dict(s=np.asarray(ss), t=[], X=[], U=[], A=[], Y=[], tau=[],
               A_fw=[], Nfac=[], dtauds=[])
    for s in ss:
        kin = fw.worldline_kinematics(provider, path, float(s))
        y = sol.sol(float(s))
        Y = y[:12].reshape(4, 3)
        out["t"].append(kin["t"]); out["X"].append(kin["X"])
        out["U"].append(kin["U"]); out["A"].append(kin["A"])
        out["Y"].append(Y); out["tau"].append(float(y[12]))
        out["Nfac"].append(kin["Nfac"])
        out["dtauds"].append(kin["Nfac"] * path.dtds(float(s)))
        out["A_fw"].append(kin["A"] @ kin["g"] @ Y)
    for k in ("t", "X", "U", "A", "Y", "tau", "A_fw", "Nfac", "dtauds"):
        out[k] = np.array(out[k])
    out["g_at"] = None
    return out


def jerk_routes(samp, nfd=241):
    """Proper jerk in the FW triad by two routes on a uniform-tau
    resampling (cubic spline) of the samples.
    Route 1: j1^i = d A_fw^i / dtau (FW triad is FW-transported, so
    triad components of P nabla_U A are ordinary tau-derivatives).
    Route 2: j2 = P( dA/dtau + Gamma(U,A) ), components in triad,
    with dA/dtau from spline derivative of coordinate components and
    Gamma(U,.) from the sampled kinematics (recomputed here via
    provider-free stored data is impossible -> caller passes Gammas).
    This function implements route 1 plus FD convergence; route 2 is
    in jerk_route2 (needs provider)."""
    tau = samp["tau"]; Afw = samp["A_fw"]
    spl = [CubicSpline(tau, Afw[:, i]) for i in range(3)]
    res = {}
    for name, n in [("h1/40", 41), ("h1/80", 81), ("h1/160", 161),
                    ("h1/320", 321)]:
        tt = np.linspace(tau[0], tau[-1], n)
        h = tt[1] - tt[0]
        A = np.array([sp(tt) for sp in spl]).T
        dA = (A[2:] - A[:-2]) / (2 * h)
        res[name] = dict(tau=tt[1:-1], j=dA)
    return res


def jerk_route2(provider, path, samp, nfd=161):
    """Route 2: coordinate-component derivative + connection term."""
    tau = samp["tau"]
    Aco = samp["A"]
    spl = [CubicSpline(tau, Aco[:, mu]) for mu in range(4)]
    tt = np.linspace(tau[0], tau[-1], nfd)
    # map tau back to s by inverting the (monotone) tau(s) spline
    s_of_tau = CubicSpline(tau, samp["s"])
    dA = np.array([sp(tt, 1) for sp in spl]).T  # dA^mu/dtau
    j = np.zeros((nfd, 3)); Ua = np.zeros((nfd, 4))
    for n in range(nfd):
        s = float(s_of_tau(tt[n]))
        kin = fw.worldline_kinematics(provider, path, s)
        U, g, Gam = kin["U"], kin["g"], kin["Gam"]
        # interpolate triad at s from samples
        Y = np.array([CubicSpline(samp["s"], samp["Y"][:, a, b])(s)
                      for a in range(4) for b in range(3)]).reshape(4, 3)
        Ahere = np.array([sp(tt[n]) for sp in spl])
        nab = dA[n] + np.einsum('mns,n,s->m', Gam, U, Ahere)
        j[n] = nab @ g @ Y
        Ua[n] = U
    return dict(tau=tt, j=j)
