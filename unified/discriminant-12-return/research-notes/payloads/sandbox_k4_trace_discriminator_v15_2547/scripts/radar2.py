#!/usr/bin/env python3
"""Gate 2540: physical Fermi mirror / null-shooting radar on the
Gate 2539 evaluator (v15.2426 apparatus, staged first pass).

Construction (declared): central observer = timelike geodesic through
the vertex event with initial velocity = slice-normal tetrad leg e_0;
its Fermi frame is the parallel-transported tetrad (geodesic observer:
Fermi = parallel). Mirror preparation: spacelike geodesic from the
vertex with initial tangent = tetrad leg e_a, affine parameter =
proper length s (unit spacelike tangent), observer tetrad parallel
transported along it; at s = L the endpoint is the mirror's initial
event, its initial velocity is the transported u (zero Fermi relative
velocity by construction), and the mirror then follows its own
timelike geodesic with its tetrad parallel transported. The mirror is
an ideal redirecting transponder: on photon arrival it immediately
emits the return photon. Radar observable: central proper time
Delta tau between emission (at the vertex event, tau = 0) and
reception on the observer worldline.

Photon legs are integrated in coordinate time t (state x^i, k^mu);
the meeting with a worldline (stored as a CubicSpline in t) is solved
by scipy.optimize.root on (theta, phi, t_meet). Null norm and tetrad
orthonormality are monitored throughout.

Providers: (t, x) -> (g, dg), x = displacement from the vertex's
spatial origin in the provider's coordinates.
  - FLRW analytic (the construction's exact background)
  - static harmonic potential (prior-run provider_static form)
  - DiskEvaluator at the origin point (field), x = FFT-frame offset
Controls: FLRW vs an independent 1D radial reduction with hand-coded
Christoffels; static vs the Born/analytic Delta tau = 2L -/+ eps L^3/3
per arm (differential -2 eps L^3/3)."""
import sys
import numpy as np
from scipy.interpolate import CubicSpline
from scipy.optimize import root

SQ3 = np.sqrt(3.0)


def christoffel(g, dg):
    ginv = np.linalg.inv(g)
    Gam = np.zeros((4, 4, 4))
    for r in range(4):
        for m in range(4):
            for n in range(4):
                Gam[r, m, n] = 0.5 * sum(
                    ginv[r, s] * (dg[m, n, s] + dg[n, m, s] - dg[s, m, n])
                    for s in range(4))
    return Gam


def geo_rhs(provider, x4, vecs):
    """RHS for parallel transport of vecs along geodesic with tangent
    vecs[0]: returns derivatives wrt the curve parameter."""
    g, dg = provider(x4[0], x4[1:])
    Gam = christoffel(g, dg)
    out = [vecs[0]]
    for V in vecs:
        out.append(-np.einsum("r mn,m,n->r", Gam, vecs[0], V))
    return out


def rk4_step(f, y, h):
    k1 = f(y)
    k2 = f(tuple(yi + h / 2 * di for yi, di in zip(y, k1)))
    k3 = f(tuple(yi + h / 2 * di for yi, di in zip(y, k2)))
    k4 = f(tuple(yi + h * di for yi, di in zip(y, k3)))
    return tuple(yi + h * (a + 2 * b + 2 * c + d) / 6
                 for yi, a, b, c, d in zip(y, k1, k2, k3, k4))


def integrate_worldline(provider, x0, u0, legs0, tau_max, nsteps):
    """Timelike geodesic + parallel-transported tetrad.
    Returns dict of sample arrays and splines x(t), tau(t)."""
    y = (np.array(x0, float), np.array(u0, float)) + tuple(
        np.array(l, float) for l in legs0)
    taus = [0.0]; xs = [y[0].copy()]; us = [y[1].copy()]
    legs = [[y[2 + a].copy()] for a in range(3)]
    h = tau_max / nsteps
    for i in range(nsteps):
        y = rk4_step(lambda yy: geo_rhs(provider, yy[0], list(yy[1:])),
                     y, h)
        taus.append((i + 1) * h); xs.append(y[0].copy()); us.append(y[1].copy())
        for a in range(3):
            legs[a].append(y[2 + a].copy())
    taus = np.array(taus); xs = np.array(xs); us = np.array(us)
    legs = [np.array(l) for l in legs]
    return dict(taus=taus, xs=xs, us=us, legs=legs,
                x_of_t=[CubicSpline(xs[:, 0], xs[:, i]) for i in range(4)],
                tau_of_t=CubicSpline(xs[:, 0], taus),
                u_of_t=[CubicSpline(xs[:, 0], us[:, i]) for i in range(4)],
                legs_of_t=[[CubicSpline(xs[:, 0], legs[a][:, i])
                            for i in range(4)] for a in range(3)])


def prepare_mirror(provider, vertex, tetrad0, axis, L, nsteps=200):
    """Spacelike geodesic preparation. tetrad0: (u, e1, e2, e3) at the
    vertex. Returns (x_m, u_m, legs_m) at proper length L."""
    u0, legs0 = tetrad0[0], list(tetrad0[1])
    w0 = legs0[axis]
    y = (np.array(vertex, float), np.array(w0, float),
         np.array(u0, float)) + tuple(np.array(l, float) for l in legs0)
    # state: x, w (tangent), then transported (u, e1, e2, e3); the
    # transported e_{axis} coincides with w and is integrated twice --
    # harmless duplication, keeps indexing uniform.
    def f(yy):
        g, dg = provider(yy[0][0], yy[0][1:])
        Gam = christoffel(g, dg)
        out = [yy[1]]
        for V in yy[1:]:
            out.append(-np.einsum("r mn,m,n->r", Gam, yy[1], V))
        return tuple(out)
    h = L / nsteps
    for _ in range(nsteps):
        y = rk4_step(f, y, h)
    x_m = y[0]; u_m = y[2]; legs_m = [y[3], y[4], y[5]]
    return x_m, u_m, legs_m


def photon_traj(provider, x_e, k_e, t_end, nsteps):
    """Null geodesic in t-parametrization from event x_e with initial
    covariant-direction k_e (k^mu). Returns (ts, xs) samples."""
    def f(t, y):
        x = np.array([t, y[0], y[1], y[2]]); k = y[3:]
        g, dg = provider(t, y[:3])
        Gam = christoffel(g, dg)
        dk = -np.einsum("r mn,m,n->r", Gam, k, k) / k[0]
        return np.concatenate([k[1:] / k[0], dk])
    ts = np.linspace(x_e[0], t_end, nsteps + 1)
    y = np.concatenate([x_e[1:], k_e])
    xs = [y[:3].copy()]; ks = [y[3:].copy()]
    for i in range(nsteps):
        h = ts[i + 1] - ts[i]
        y = _rk4_t(f, ts[i], y, h)
        xs.append(y[:3].copy()); ks.append(y[3:].copy())
    return ts, np.array(xs), np.array(ks)


def _rk4_t(f, t, y, h):
    k1 = f(t, y)
    k2 = f(t + h / 2, y + h / 2 * k1)
    k3 = f(t + h / 2, y + h / 2 * k2)
    k4 = f(t + h, y + h * k3)
    return y + h * (k1 + 2 * k2 + 2 * k3 + k4) / 6


def shoot_leg(provider, x_e, u_e, legs_e, target_wl, t_guess, nsteps=48,
              guess_angles=None):
    """Fire a photon from event x_e (emitter 4-velocity u_e, spatial
    tetrad legs_e) to intercept worldline target_wl (dict with
    x_of_t splines). Returns (t_meet, x_meet, k_dir_angles, resid)."""
    def direction(theta, phi):
        n = np.array([np.cos(theta),
                      np.sin(theta) * np.cos(phi),
                      np.sin(theta) * np.sin(phi)])
        k = np.array(u_e, float)
        for a in range(3):
            k = k + n[a] * legs_e[a]
        return k, n

    def miss(params):
        theta, phi, t_m = params
        k, _n = direction(theta, phi)
        ts, xs, _ks = photon_traj(provider, x_e, k, t_m, nsteps)
        spl = [CubicSpline(ts, xs[:, i]) for i in range(3)]
        xt = np.array([float(s(t_m)) for s in target_wl["x_of_t"][1:]])
        xp = np.array([float(s(t_m)) for s in spl])
        return xp - xt

    if guess_angles is None:
        xt0 = np.array([float(s(t_guess)) for s in target_wl["x_of_t"][1:]])
        d = xt0 - x_e[1:]
        # tetrad components of the coordinate displacement
        g_e, _ = provider(x_e[0], x_e[1:])
        c = np.array([legs_e[a] @ g_e @ np.concatenate([[0.0], d])
                      for a in range(3)])
        c = c / np.linalg.norm(c)
        theta0 = np.arccos(np.clip(c[0], -1, 1))
        phi0 = np.arctan2(c[2], c[1])
        guess_angles = (theta0, phi0)
    sol = root(miss, [guess_angles[0], guess_angles[1], t_guess],
               method="hybr", options=dict(xtol=1e-12))
    theta, phi, t_m = sol.x
    k, n = direction(theta, phi)
    ts, xs, ks = photon_traj(provider, x_e, k, t_m, nsteps)
    x_meet = np.concatenate([[t_m], xs[-1]])
    resid = float(np.linalg.norm(sol.fun))
    return dict(t_meet=float(t_m), x_meet=x_meet, theta=float(theta),
                phi=float(phi), resid=resid, k_end=ks[-1],
                success=bool(sol.success))


def radar_arm(provider, vertex, tetrad0, axis, sign, L,
              tau_max=0.06, wl_steps=240, nsteps=48, guess=None):
    """Full round trip for one arm. Returns dict with Delta tau,
    meeting data, norm diagnostics."""
    u0, legs0 = tetrad0[0], list(tetrad0[1])
    if sign < 0:
        legs0 = list(legs0)
        legs0[axis] = -legs0[axis]
    obs = integrate_worldline(provider, vertex, u0, legs0, tau_max,
                              wl_steps)
    x_m, u_m, legs_m = prepare_mirror(provider, vertex, (u0, legs0),
                                      axis, L)
    mir = integrate_worldline(provider, x_m, u_m, legs_m, tau_max,
                               wl_steps)
    a_i = vertex[0]
    t_guess = a_i + 2.2 * L
    out_leg = shoot_leg(provider, np.array(vertex, float), u0, legs0,
                        mir, t_guess, nsteps=nsteps,
                        guess_angles=(guess or {}).get("out"))
    t_m = out_leg["t_meet"]
    u_mt = np.array([float(s(t_m)) for s in mir["u_of_t"]])
    legs_mt = [[float(s(t_m)) for s in mir["legs_of_t"][a]]
               for a in range(3)]
    legs_mt = [np.array(l) for l in legs_mt]
    ret_leg = shoot_leg(provider, out_leg["x_meet"], u_mt, legs_mt,
                        obs, t_m + 2.2 * L, nsteps=nsteps,
                        guess_angles=(guess or {}).get("ret"))
    t_r = ret_leg["t_meet"]
    tau_r = float(obs["tau_of_t"](t_r))
    # null-norm diagnostics on BOTH legs' end tangents (true values,
    # no blanket floor -- cf. the v15.2435 prose correction in v15.2436)
    g_end, _ = provider(t_m, out_leg["x_meet"][1:])
    null_end = float(out_leg["k_end"] @ g_end @ out_leg["k_end"])
    g_ret, _ = provider(t_r, ret_leg["x_meet"][1:])
    null_end_ret = float(ret_leg["k_end"] @ g_ret @ ret_leg["k_end"])
    return dict(L=L, axis=axis, sign=sign, Delta_tau=tau_r,
                t_meet=t_m, t_return=t_r,
                out_resid=out_leg["resid"], ret_resid=ret_leg["resid"],
                out_angles=(out_leg["theta"], out_leg["phi"]),
                ret_angles=(ret_leg["theta"], ret_leg["phi"]),
                null_end=null_end, null_end_ret=null_end_ret,
                mirror_x0=x_m.tolist())


# ------------------------------------------------------------- providers
def provider_FLRW(t, x):
    a = t / SQ3; ad = 1.0 / SQ3
    g = np.diag([-1.0, a * a, a * a, a * a])
    dg = np.zeros((4, 4, 4))
    for i in range(3):
        dg[0, i + 1, i + 1] = 2 * a * ad
    return g, dg


def provider_static(eps):
    def f(t, x):
        Phi = eps * (x[0] ** 2 - x[1] ** 2) / 2
        g = np.diag([-1 - 2 * Phi, 1 - 2 * Phi, 1 - 2 * Phi, 1 - 2 * Phi])
        dg = np.zeros((4, 4, 4))
        dPhi = np.array([eps * x[0], -eps * x[1], 0.0])
        for i in range(3):
            dg[i + 1, 0, 0] = -2 * dPhi[i]
            for j in range(3):
                dg[i + 1, j + 1, j + 1] = -2 * dPhi[i]
        return g, dg
    return f


def flrw_1d_radar(L, t_i=1.0, nsteps=4000):
    """Independent 1D radial reduction of the FLRW radar problem with
    hand-coded Christoffels (Gamma^0_xx = a adot, Gamma^x_0x = adot/a).
    Preparation, mirror geodesic, photon round trip; observer at x=0
    has tau = t - t_i. Returns Delta tau."""
    def adot_a(t):
        return 1.0 / t
    def a_of(t):
        return t / SQ3
    # spacelike preparation: state (t, x, w0, wx, u0, ux); param s
    def rhs_prep(y):
        t, x, w0, wx, u0, ux = y
        aa = a_of(t); h = adot_a(t)
        # dw/ds = -Gam(w,w): Gam^0_xx = a^2 h ; Gam^x_0x = h
        dw0 = -aa * aa * h * wx * wx
        dwx = -2 * h * w0 * wx
        du0 = -aa * aa * h * wx * ux
        dux = -h * (w0 * ux + wx * u0)
        return np.array([w0, wx, dw0, dwx, du0, dux])
    y = np.array([t_i, 0.0, 0.0, 1.0 / a_of(t_i), 1.0, 0.0])
    hstep = L / nsteps
    for _ in range(nsteps):
        y = _rk4_t(lambda t_, yy: rhs_prep(yy), 0, y, hstep)
    t_m0, x_m0, _w0, _wx, um0, umx = y
    # mirror geodesic in t: state (x, ux); u0 from normalization
    def rhs_mir(t, y):
        x, ux = y
        aa = a_of(t); h = adot_a(t)
        u0 = np.sqrt(1 + aa * aa * ux * ux)
        dux = -2 * h * u0 * ux / u0  # du^x/dt = -Gam^x(u,u)/u^0
        return np.array([ux / u0, dux])
    # photon outgoing in t: dx/dt = 1/a
    tm = t_m0; ym = np.array([x_m0, umx / um0])
    xp = 0.0; tp = t_i
    # integrate mirror and photon together in t until crossing
    t_end = t_i + 4 * L
    n = 20000; dt = (t_end - t_i) / n
    met = None
    for i in range(n):
        t0 = t_i + i * dt
        ym_new = _rk4_t(rhs_mir, t0, ym, dt)
        xp_new = xp + 0.5 * dt * (1 / a_of(t0) + 1 / a_of(t0 + dt))
        if xp <= ym[0] and xp_new >= ym_new[0]:
            frac = (ym[0] - xp) / ((xp_new - xp) - (ym_new[0] - ym[0]) + 1e-300)
            met = t0 + frac * dt
            break
        ym, xp = ym_new, xp_new
    if met is None:
        return dict(Delta_tau=None, note="photon never met mirror")
    # recompute x_meet by a fresh fine integration to met
    xp2 = 0.0; tt = t_i
    while tt < met - 1e-12:
        h2 = min(dt, met - tt)
        xp2 += 0.5 * h2 * (1 / a_of(tt) + 1 / a_of(tt + h2))
        tt += h2
    x_meet = xp2
    # return leg
    xr = x_meet; tr = met
    while xr > 0:
        h2 = min(dt, xr * a_of(tr) * 1.0001 + 1e-9)
        xr -= 0.5 * h2 * (1 / a_of(tr) + 1 / a_of(tr + h2))
        tr += h2
        if h2 <= 0:
            break
    return dict(Delta_tau=float(tr - t_i), t_meet=float(met),
                x_m0=float(x_m0), t_m0=float(t_m0))
