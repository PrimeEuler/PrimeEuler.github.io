#!/usr/bin/env python3
"""Gate 2638 item 3 (radar half) + gate 2642 shear readout: free-mirror
radar arms along ARBITRARY tetrad-frame directions n (axes and the
+/-45-degree screen diagonals), protocol identical to v15.2441 step2
(tau_max=0.055, wl_steps=220, photon nsteps=32 field / 64 background;
mirror prepared by spacelike geodesic to proper length L with zero
Fermi relative velocity, then free timelike geodesic; ideal
transponder). All integration machinery imported from the archived
radar2.py; the only changes are (a) christoffel vectorized by einsum
(monkeypatched in; validated against archived arms), (b) mirror
preparation along a direction vector instead of a flipped axis leg,
(c) the observer worldline is integrated once per (provider, vertex)
and reused across arms (its x(t)/tau(t) splines are independent of
the arm direction; the return leg's emitter frame is the mirror's).
"""
import sys

import numpy as np

sys.path.insert(0, "/home/hatch/workspace/d12/lane_b/sandbox/runs/"
                   "2026-12-12-v152436-radar-convergence/work")
import radar2  # noqa: E402
from radar2 import integrate_worldline, rk4_step, shoot_leg  # noqa: E402


def christoffel_fast(g, dg):
    ginv = np.linalg.inv(g)
    return 0.5 * (np.einsum('rs,mns->rmn', ginv, dg)
                  + np.einsum('rs,nms->rmn', ginv, dg)
                  - np.einsum('rs,smn->rmn', ginv, dg))


radar2.christoffel = christoffel_fast


def prepare_mirror_dir(provider, vertex, tetrad0, nvec, L, nsteps=200):
    """Spacelike geodesic preparation along tetrad direction nvec
    (unit 3-vector in tetrad components). Mirrors radar2.prepare_mirror
    with w0 = sum_a nvec[a] * legs0[a]."""
    u0, legs0 = tetrad0[0], list(tetrad0[1])
    w0 = sum(nvec[a] * legs0[a] for a in range(3))
    y = (np.array(vertex, float), np.array(w0, float),
         np.array(u0, float)) + tuple(np.array(l, float) for l in legs0)

    def f(yy):
        g, dg = provider(yy[0][0], yy[0][1:])
        Gam = christoffel_fast(g, dg)
        out = [yy[1]]
        for V in yy[1:]:
            out.append(-np.einsum("r mn,m,n->r", Gam, yy[1], V))
        return tuple(out)

    h = L / nsteps
    for _ in range(nsteps):
        y = rk4_step(f, y, h)
    return y[0], y[2], [y[3], y[4], y[5]]


def radar_arm_dir(provider, vertex, tetrad0, nvec, L, obs=None,
                  tau_max=0.055, wl_steps=220, nsteps=32):
    """Full round trip for one arm along tetrad direction nvec.
    obs: precomputed observer worldline dict (integrate_worldline at
    the same vertex/tetrad); integrated here if not supplied."""
    u0, legs0 = tetrad0[0], list(tetrad0[1])
    if obs is None:
        obs = integrate_worldline(provider, vertex, u0, legs0,
                                  tau_max, wl_steps)
    x_m, u_m, legs_m = prepare_mirror_dir(provider, vertex,
                                          (u0, legs0), nvec, L)
    mir = integrate_worldline(provider, x_m, u_m, legs_m, tau_max,
                               wl_steps)
    a_i = vertex[0]
    t_guess = a_i + 2.2 * L
    out_leg = shoot_leg(provider, np.array(vertex, float), u0, legs0,
                        mir, t_guess, nsteps=nsteps)
    t_m = out_leg["t_meet"]
    u_mt = np.array([float(s(t_m)) for s in mir["u_of_t"]])
    legs_mt = [np.array([float(s(t_m)) for s in mir["legs_of_t"][a]])
               for a in range(3)]
    ret_leg = shoot_leg(provider, out_leg["x_meet"], u_mt, legs_mt,
                        obs, t_m + 2.2 * L, nsteps=nsteps)
    t_r = ret_leg["t_meet"]
    tau_r = float(obs["tau_of_t"](t_r))
    g_end, _ = provider(t_m, out_leg["x_meet"][1:])
    null_end = float(out_leg["k_end"] @ g_end @ out_leg["k_end"])
    g_ret, _ = provider(t_r, ret_leg["x_meet"][1:])
    null_end_ret = float(ret_leg["k_end"] @ g_ret @ ret_leg["k_end"])
    return dict(L=L, nvec=np.asarray(nvec, float).tolist(),
                Delta_tau=tau_r, t_meet=t_m, t_return=t_r,
                out_resid=out_leg["resid"], ret_resid=ret_leg["resid"],
                out_angles=(out_leg["theta"], out_leg["phi"]),
                ret_angles=(ret_leg["theta"], ret_leg["phi"]),
                null_end=null_end, null_end_ret=null_end_ret,
                mirror_x0=np.asarray(x_m, float).tolist())


# direction sets: name -> unit tetrad-frame vector
SQ = 1.0 / np.sqrt(2.0)
DIRECTIONS = {}
for _a, _nm in enumerate("xyz"):
    DIRECTIONS[_nm] = np.eye(3)[_a]
for _a, _b, _nm in ((0, 1, "x+y"), (0, 2, "x+z"), (1, 2, "y+z")):
    DIRECTIONS[_nm] = SQ * (np.eye(3)[_a] + np.eye(3)[_b])
    _nm2 = _nm.replace("+", "-")
    DIRECTIONS[_nm2] = SQ * (np.eye(3)[_a] - np.eye(3)[_b])
