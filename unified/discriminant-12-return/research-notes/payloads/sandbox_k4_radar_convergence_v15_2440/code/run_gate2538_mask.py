#!/usr/bin/env python3
"""Gate 2538 driver: full LINEAR delta G vs kappa (delta T_solid +
T_Maxwell) on the frozen v15.1347 metric, same frame/point/grid.

- Metric side: curv.py linearized-in-h curvature of the assembled metric
  (parent pipeline v15.2428); delta G = G_lin - G_bg in coordinates.
  G is NEVER replaced by the evolution equations.
- Solid side: pi histories sampled from the frozen evolution itself via
  runner_core2 callbacks (P = p, f = v; pi_i = d_i P - f_i per
  v15.1315/v15.1318), delta T_solid from the independent action
  variation in solid.py (verified against parents v15.1314/1315/1318
  and Gravity's U/w formulas).
- Maxwell side: maxwell.py retained stress, (t,x)-chart physical tensor
  exactly as gate 2535 (closed-form in t: evaluated AT the event time;
  metric event times are RK nodes, asserted equal to targets).
- Residual R_munu = delta G - kappa (delta T_solid + T_Maxwell),
  kappa = 1, reported in the background slice-normal tetrad (primary)
  and the full event tetrad (continuity with gates 2534/2535).
Background closure is checked first and separately: G_bg vs
T_solid,bg from the exact functional (solid.selftest, <= 9e-16).
"""
import json, os, sys, time
import numpy as np
sys.path.insert(0, ".")
sys.path.insert(0, "../src")
import runner_core2_mask as runner_core2
from curv import (PointCollector, build_metric_series, metric_at, curvature,
                  tetrad, to_tetrad2, background_metric, background_gamma,
                  POINTS, CENTER, SQ3)
from maxwell import MaxwellSource
import solid

TARGET_T = [1.0, 1.02, 1.04, 1.06]


class PiCollector:
    """Samples pi = grad P - f and its derivatives at the test points.
    ddphi[mu, I] = d_mu pi^I: row 0 = pi-dot (grad Pdot - fdot),
    rows 1..3 = spatial derivatives (Hessian P - grad f)."""
    def __init__(self, grid_out):
        self.grid_out = grid_out
        self.ready = False
        self.steps = []
        self.max_imag = 0.0
        self.hist_norms = []

    def _init(self):
        q = self.grid_out["q"]
        self.qf = [q[j].ravel() for j in range(3)]
        self.pts = {}
        for name, d in POINTS.items():
            X = CENTER + d
            self.pts[name] = np.exp(1j * sum(self.qf[j] * X[j] for j in range(3)))
        self.ready = True

    def __call__(self, t, phi, psi, Bv, h0, hom_u, sh0, p0, p1, v0, v1):
        if not self.ready:
            self._init()
        self.hist_norms.append(dict(
            t=float(t), max_P=float(np.abs(p0).max()),
            max_Pdot=float(np.abs(p1).max()),
            max_f=float(np.abs(v0).max()), max_fdot=float(np.abs(v1).max())))
        P = p0.ravel(); Pd = p1.ravel()
        F = [v0[i].ravel() for i in range(3)]
        Fd = [v1[i].ravel() for i in range(3)]
        rec = {"t": float(t), "pts": {}}
        for name, phase in self.pts.items():
            def dot(c, mult=None):
                cc = c if mult is None else c * mult
                v = np.dot(cc, phase)
                self.max_imag = max(self.max_imag, abs(v.imag))
                return v.real
            ddphi = np.zeros((4, 3))
            for I in range(3):
                # pi-dot_I = d_I Pdot - fdot_I
                ddphi[0, I] = dot(Pd, 1j * self.qf[I]) - dot(Fd[I])
                for i in range(3):
                    # d_i pi^I = d_i d^I P - d_i f^I
                    ddphi[i + 1, I] = dot(P, -self.qf[i] * self.qf[I]) \
                        - dot(F[I], 1j * self.qf[i])
            rec["pts"][name] = ddphi
        self.steps.append(rec)


def maxwell_Tphys(ms, tt, X):
    """Physical Maxwell stress in the (t,x) chart at time tt, point X
    (identical construction to gate 2535)."""
    src = ms.source(tt)
    Trec = ms.reconstruct_T(src)
    Tc = ms.eval_at(Trec, X)
    # r is mask-zeroed at k=0; restore the homogeneous mean (src["R"] is
    # the exact spatial mean of the conformal density field)
    rho_c = ms.eval_at(src["r"], X) + src["R"]
    F_c = ms.eval_at(src["Fh"], X)
    a = tt / SQ3
    S = np.zeros((4, 4))
    S[0, 0] = rho_c
    for i in range(3):
        S[0, i + 1] = S[i + 1, 0] = -F_c[i]
        for j in range(3):
            S[i + 1, j + 1] = Tc[i, j]
    Sp = S.copy()
    Sp[0, 0] = S[0, 0] / a ** 2
    Sp[0, 1:] = S[0, 1:] / a
    Sp[1:, 0] = S[1:, 0] / a
    return Sp / a ** 2


def bg_series(ts):
    """Background metric in curv's series layout (same nodes), for
    epsilon-differencing the FULL curvature operator."""
    n = len(ts)
    G = np.zeros((n, 10)); GX = np.zeros((n, 10, 3)); GXX = np.zeros((n, 10, 6))
    for j, t in enumerate(ts):
        a = t / SQ3
        G[j, 0] = -1.0
        G[j, 4] = G[j, 5] = G[j, 6] = a * a
    return dict(ts=ts, G=G, GX=GX, GXX=GXX)


def blend_series(series, bgs, eps):
    return dict(ts=series["ts"],
                G=bgs["G"] + eps * (series["G"] - bgs["G"]),
                GX=bgs["GX"] + eps * (series["GX"] - bgs["GX"]),
                GXX=bgs["GXX"] + eps * (series["GXX"] - bgs["GXX"]))


def full_G(series, j0):
    g, dg, ddg = metric_at(series, j0, route="A", width=7)
    c = curvature(g, dg, ddg)
    return c["Ric"] - 0.5 * c["Rsc"] * g


def delta_G_eps(series, bgs, j0, eps=1e-3):
    """Linearized Einstein tensor = centred epsilon-difference of the
    full (nonlinear) curvature operator along (g - g_bg). This is the
    order-consistent delta G for a linear delta T; it does NOT use the
    evolution equations."""
    Gp = full_G(blend_series(series, bgs, eps), j0)
    Gm = full_G(blend_series(series, bgs, -eps), j0)
    return (Gp - Gm) / (2 * eps)


def run_config(tag, N, nt, amp, tf=1.08):
    path = f"../outputs/g2538_{tag}.json"
    if os.path.exists(path):
        print(f"[{tag}] checkpoint hit")
        return json.load(open(path))
    grid_out = {}
    mcol = PointCollector(grid_out)
    pcol = PiCollector(grid_out)

    def cb(t, phi, psi, Bv, h0, hom_u, sh0, p0, p1, v0, v1):
        mcol(t, phi, psi, Bv, h0, hom_u, sh0)
        pcol(t, phi, psi, Bv, h0, hom_u, sh0, p0, p1, v0, v1)

    t0 = time.time()
    row = runner_core2.run(N, nt=nt, tf=tf, amplitude=amp, on_step=cb,
                           grid_out=grid_out)
    series_all = build_metric_series(mcol)
    ts = series_all["origin"]["ts"]
    jmap = {}
    for tt in TARGET_T:
        j = int(np.argmin(np.abs(ts - tt)))
        assert abs(ts[j] - tt) < 1e-12, (tt, ts[j])
        jmap[tt] = j
    ms = MaxwellSource(N, amp)
    bgs = bg_series(series_all["origin"]["ts"])
    events = {}
    for name, delta in POINTS.items():
        X = CENTER + delta
        events[name] = {}
        for tt in TARGET_T:
            j0 = jmap[tt]
            g, dg, ddg = metric_at(series_all[name], j0, route="A", width=7)
            gb, dgb, ddgb, ginvb = background_metric(tt)
            GamBG, Rbg = background_gamma(tt)
            # Route A (primary): epsilon-linearization of full curvature
            dG = delta_G_eps(series_all[name], bgs, j0)
            # Route B (cross-check): curv linearized Ricci + corrected
            # scalar assembly (adds tr(dginv Ric_bg) to delta R and the
            # -1/2 R_bg delta g term the naive assembly omits)
            clin = curvature(g, dg, ddg,
                             linearized_bg=(ginvb, dgb, ddgb, GamBG, Rbg))
            cbg = curvature(gb, dgb, ddgb)
            dg_metric0 = g - gb
            dginv = -ginvb @ dg_metric0 @ ginvb
            dRsc_B = (clin["Rsc"] - cbg["Rsc"]) \
                + float(np.einsum("mn,nm", dginv, cbg["Ric"]))
            dG_B = (clin["Ric"] - cbg["Ric"]) \
                - 0.5 * (dRsc_B * gb + cbg["Rsc"] * dg_metric0)
            dg_metric = dg_metric0
            ddphi = pcol.steps[j0]["pts"][name]
            dTs, sinfo = solid.delta_T(tt, dg_metric, ddphi)
            TMx = maxwell_Tphys(ms, tt, X)
            resid = dG - (dTs + TMx)
            # tetrad reports: background legs (primary), full legs
            a = tt / SQ3
            Ebg = np.diag([1.0, 1 / a, 1 / a, 1 / a])
            resid_tet_bg = Ebg.T @ resid @ Ebg
            resid_B = dG_B - (dTs + TMx)
            resid_tet_B = Ebg.T @ resid_B @ Ebg
            dG_tet_bg = Ebg.T @ dG @ Ebg
            dTs_tet_bg = Ebg.T @ dTs @ Ebg
            TMx_tet_bg = Ebg.T @ TMx @ Ebg
            e_full = tetrad(g)
            resid_tet_full = to_tetrad2(resid, e_full)
            # Gravity component-formula diagnostics on the solid sector
            H = dg_metric[1:, 1:] / a ** 2
            dpi = ddphi[1:, :]
            U = -H + dpi + dpi.T
            F0 = 1.0 / a ** 2
            drho_formula = F0 * np.trace(U) / 3
            USTF = U - np.trace(U) * np.eye(3) / 3
            stf_formula = (4 * solid.ETA_S * F0 / 9) * USTF
            # full-tetrad solid delta T (Tbg+deltaT transformed, bg diag removed)
            g_s, Phib = solid.background(tt)
            Tbg_s = solid.T_exact(g_s, Phib)
            dTs_tet_full = to_tetrad2(Tbg_s + dTs, e_full) \
                - np.diag([3., -1, -1, -1]) / tt ** 2
            stf_tet = dTs_tet_full[1:, 1:]
            stf_tet = stf_tet - np.trace(stf_tet) * np.eye(3) / 3
            Bv_pt = np.array([(g[0, i + 1]) / -a for i in range(3)])
            w = ddphi[0, :] + Bv_pt / a
            T0i_formula = (2.0 / (3 * a)) * w
            events[name][str(tt)] = dict(
                resid_tet_bg=resid_tet_bg.tolist(),
                resid_tet_full=resid_tet_full.tolist(),
                max_abs_resid_tet_bg=float(np.abs(resid_tet_bg).max()),
                max_abs_resid_tet_full=float(np.abs(resid_tet_full).max()),
                max_abs_resid_routeB=float(np.abs(resid_tet_B).max()),
                max_abs_dG_routes_diff=float(np.abs(
                    Ebg.T @ (dG - dG_B) @ Ebg).max()),
                dG_tet_bg=dG_tet_bg.tolist(),
                dT_solid_tet_bg=dTs_tet_bg.tolist(),
                dT_maxwell_tet_bg=TMx_tet_bg.tolist(),
                diag_drho=float(abs(dTs_tet_full[0, 0] - drho_formula)),
                diag_stf=float(np.abs(stf_tet - stf_formula).max()),
                diag_T0i=float(np.abs(dTs_tet_full[0, 1:] - T0i_formula).max()),
                ddphi=ddphi.tolist())
    d = dict(tag=tag, N=N, nt=nt, tf=tf, amplitude=amp,
             parent_row={k: (float(v) if isinstance(v, float) else v)
                         for k, v in row.items()},
             pi_hist_norms=pcol.hist_norms,
             max_imag_pi=float(pcol.max_imag),
             wall_secs=time.time() - t0, events=events)
    with open(path, "w") as f:
        json.dump(d, f, indent=1)
    print(f"[{tag}] wrote {path} ({d['wall_secs']:.1f}s)")
    return d


if __name__ == "__main__":
    jobs = {"n16": (16, 25, 0.1), "n24": (24, 25, 0.1), "n32": (32, 25, 0.1),
            "n32nt49": (32, 49, 0.1), "amp05": (32, 25, 0.05)}
    for tag in (sys.argv[1:] or list(jobs)):
        N, nt, amp = jobs[tag]
        run_config(tag, N, nt, amp)
    print("GATE2538 RUNS DONE")
