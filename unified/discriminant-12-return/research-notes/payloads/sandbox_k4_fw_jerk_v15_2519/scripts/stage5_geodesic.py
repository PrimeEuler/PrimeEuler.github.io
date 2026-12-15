#!/usr/bin/env python3
"""Stage 5 (gate 2598): genuinely central geodesic version.

Central geodesic from the off-center event with the central
observer's initial 4-velocity and initial FW (= parallel) triad;
small straight Fermi excursions about it (mirrored +/-, 3 axes,
beta ladder), full FW transport in the frozen field; prediction
int M xi dtau with M from Route A in the geodesic FW tetrad
(j = a = 0 identically). Decisive Ricci-channel test without
acceleration aliasing. A=0 control included."""
import json, os, sys, time
import numpy as np
from scipy.integrate import solve_ivp
from scipy.interpolate import CubicSpline
from scipy.spatial.transform import Rotation
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, "/home/hatch/workspace/d12/lane_b/sandbox/runs/fw_k4_v2493")
import lib2598 as L
import fw
import run_field
from extract import EPS

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(HERE, "outputs", "geodesic")
os.makedirs(OUT, exist_ok=True)
BETAS = (0.08, 0.04, 0.02)


def integrate_geodesic(prov, U0, Tb0, tau_f, rtol=1e-11, atol=1e-13):
    x0 = np.r_[L.TI, L.BASE]
    y0 = np.r_[x0, U0, Tb0[:, 1:].ravel()]

    def rhs(tau, y):
        x = y[:4]; U = y[4:8]; S = y[8:].reshape(4, 3)
        g, dg = prov.metric_g_dg(x[0], x[1:])
        Gam, _ = fw.christoffel(g, dg)
        dU = -np.einsum('mns,n,s->m', Gam, U, U)
        dS = -np.einsum('mns,n->ms', Gam, U) @ S
        return np.r_[U, dU, dS.ravel()]

    sol = solve_ivp(rhs, [0, tau_f], y0, method="DOP853", rtol=rtol,
                    atol=atol, dense_output=True)
    assert sol.success, sol.message
    return sol


def geo_diag(prov, sol, tau_f, ns=41):
    d = dict(unorm=0.0, gram=0.0, udots=0.0, drift=0.0)
    for tau in np.linspace(0, tau_f, ns):
        y = sol.sol(tau)
        x, U, S = y[:4], y[4:8], y[8:].reshape(4, 3)
        g, _ = prov.metric_g_dg(x[0], x[1:])
        d["unorm"] = max(d["unorm"], abs(U @ g @ U + 1.0))
        d["gram"] = max(d["gram"], np.max(np.abs(S.T @ g @ S - np.eye(3))))
        d["udots"] = max(d["udots"], np.max(np.abs(U @ g @ S)))
        d["drift"] = max(d["drift"], float(np.max(np.abs(x[1:] - L.BASE))))
    return d


class FermiPath:
    """Excursion worldline X(s) = gamma(tau) + D(s) S_k(tau),
    tau = tau_f * s, D = sign (beta tau_f/pi) sin^2(pi s), with
    ANALYTIC first/second s-derivatives from the geodesic ODE data
    (Sdot = -Gamma(U) S, Udot = -Gamma(U,U); Sddot by centered FD of
    Sdot along the geodesic). Replaces a spline-tabulated version
    whose noisy second derivatives stalled the transport integrator
    (~6 min/case); the analytic worldline is the same curve with
    exact derivatives."""

    def __init__(self, prov, sol, tau_f, k, beta, sign):
        self.prov = prov; self.sol = sol; self.tau_f = tau_f
        self.k = k; self.beta = beta; self.sign = sign

    def _geo(self, tau):
        y = self.sol.sol(min(max(tau, 0.0), self.tau_f))
        x, U, S = y[:4], y[4:8], y[8:].reshape(4, 3)
        g, dg = self.prov.metric_g_dg(x[0], x[1:])
        Gam, _ = fw.christoffel(g, dg)
        return x, U, S, Gam

    def _Sdot(self, tau):
        x, U, S, Gam = self._geo(tau)
        return -np.einsum('mns,n->ms', Gam, U) @ S[:, self.k]

    def _full(self, s):
        tau_f = self.tau_f
        tau = tau_f * s
        x, U, S, Gam = self._geo(tau)
        Sk = S[:, self.k]
        GU = np.einsum('mns,n->ms', Gam, U)
        Sdot = -GU @ Sk
        Udot = -np.einsum('mns,n,s->m', Gam, U, U)
        h = tau_f * 2e-3
        tp = min(tau + h, tau_f); tm = max(tau - h, 0.0)
        Sddot = (self._Sdot(tp) - self._Sdot(tm)) / (tp - tm)
        b, sg = self.beta, self.sign
        D = sg * (b * tau_f / np.pi) * np.sin(np.pi * s) ** 2
        D1 = sg * b * tau_f * np.sin(2 * np.pi * s)
        D2 = sg * b * tau_f * 2 * np.pi * np.cos(2 * np.pi * s)
        X = x + D * Sk
        X1 = tau_f * U + D1 * Sk + D * tau_f * Sdot
        X2 = (tau_f ** 2 * Udot + D2 * Sk + 2 * D1 * tau_f * Sdot
              + D * tau_f ** 2 * Sddot)
        return X, X1, X2

    def t_of_s(self, s):
        return float(self._full(min(max(s, 0.0), 1.0))[0][0])

    def dtds(self, s):
        return float(self._full(min(max(s, 0.0), 1.0))[1][0])

    def X_of_s(self, s):
        return self._full(min(max(s, 0.0), 1.0))[0][1:]

    def kin(self, s):
        s = min(max(s, 0.0), 1.0)
        X, X1, X2 = self._full(s)
        t1, t2 = X1[0], X2[0]
        w = X1[1:] / t1
        dwdt = (X2[1:] * t1 - X1[1:] * t2) / t1 ** 3
        return float(X[0]), X[1:], w, dwdt


def excursion_case(prov, sol, tau_f, amp, k, beta, sign):
    name = f"geo_a{amp}_ax{k}_b{beta}_s{sign:+d}"
    fp = os.path.join(OUT, name + ".json")
    if os.path.exists(fp):
        return json.load(open(fp))
    path = FermiPath(prov, sol, tau_f, k, beta, sign)
    r = fw.transport_coordinate(prov, path)
    out = dict(name=name, amp=amp, axis=k, beta=beta, sign=sign,
               R=r["R"].tolist(), tau=float(r["tau"]), diag=r["diag"])
    json.dump(out, open(fp, "w"), indent=1)
    print(f"[geo] {name}: wall diag gram={r['diag']['gram']:.2e}", flush=True)
    return out


def prediction(prov, sol, tau_f, nex=65):
    """M(s) in the geodesic FW tetrad; returns spline-ready arrays."""
    ev = prov.ev
    ss = np.linspace(0, 1, nex)
    Ms = []
    idmax = 0.0
    for s in ss:
        y = sol.sol(tau_f * s)
        x, U, S = y[:4], y[4:8], y[8:].reshape(4, 3)
        g, dg, ddg = ev.metric(x[0], x[1:])
        T = np.column_stack([U, S])
        r = L.extract_M_correct(g, dg, ddg, T)
        Ms.append(r["M"]); idmax = max(idmax, r["identity_resid"])
    return ss, np.array(Ms), idmax


def run_amp(amp, betas):
    prov, meta = run_field.get_provider(24, amp, 25)
    cen = json.load(open(os.path.join(
        HERE, "outputs", f"central_a{amp}_nt25.json")))
    tau_f = cen["diag"]["tau_f"]
    run = L.integrate_central(prov)
    sol = integrate_geodesic(prov, run["U0"], run["Tb0"], tau_f)
    diag = geo_diag(prov, sol, tau_f)
    print(f"[geo] amp={amp}: geodesic diag {diag}", flush=True)
    ssM, Ms, idmax = prediction(prov, sol, tau_f)
    res = dict(amp=amp, tau_f=tau_f, geo_diag=diag,
               extract_id_resid_max=idmax, cases={})
    for k in range(3):
        for beta in betas:
            rp = excursion_case(prov, sol, tau_f, amp, k, beta, +1)
            rm = excursion_case(prov, sol, tau_f, amp, k, beta, -1)
            Rrel = np.array(rm["R"]).T @ np.array(rp["R"])
            rv = Rotation.from_matrix(Rrel).as_rotvec()
            # prediction: xi_pm = 2 (beta tau_f/pi) sin^2(pi s) e_k
            xi = 2 * (beta * tau_f / np.pi) * np.sin(np.pi * ssM) ** 2
            dth = tau_f * np.trapz(Ms[:, :, k] * xi[:, None], ssM, axis=0)
            res["cases"][f"ax{k}_b{beta}"] = dict(
                rv_meas=rv.tolist(), rv_pred=dth.tolist(),
                coeff_meas=(rv / beta).tolist(),
                coeff_pred=(dth / beta).tolist())
    # Richardson coefficients + apparent matrix decomposition
    if len(betas) == 3:
        Aker = np.diag([tau_f ** 2 / np.pi] * 3)
        Cpred = []; Cmeas = []
        for k in range(3):
            cp = res["cases"][f"ax{k}_b{betas[0]}"]["coeff_pred"]
            cm = {b: np.array(res["cases"][f"ax{k}_b{b}"]["coeff_meas"])
                  for b in betas}
            c1 = (4 * cm[0.02] - cm[0.04]) / 3.0
            res["cases"][f"ax{k}_richardson"] = dict(c1=c1.tolist())
            Cpred.append(cp); Cmeas.append(c1)
        Mext = np.column_stack(Cpred) @ np.linalg.inv(Aker)
        Mapp = np.column_stack(Cmeas) @ np.linalg.inv(Aker)
        def sym(m): return 0.5 * (m + m.T)
        def ric0(m): return np.einsum('ik,ikj->j', m, EPS)
        res["decomposition"] = dict(
            M_ext=Mext.tolist(), M_app=Mapp.tolist(),
            B_err=float(np.linalg.norm(sym(Mapp) - sym(Mext))),
            B_rel_err=float(np.linalg.norm(sym(Mapp) - sym(Mext))
                            / max(np.linalg.norm(sym(Mext)), 1e-30)),
            Ric0_ext=ric0(Mext).tolist(), Ric0_app=ric0(Mapp).tolist(),
            flux_err=float(np.linalg.norm(ric0(Mapp) - ric0(Mext))),
            total_err=float(np.linalg.norm(Mapp - Mext)))
    json.dump(res, open(os.path.join(OUT, f"geo_summary_a{amp}.json"), "w"),
              indent=1)
    print(f"[geo] amp={amp} summary written", flush=True)
    return res


def main():
    run_amp(0.1, BETAS)
    run_amp(0.0, (0.04,))
    print("STAGE5_DONE")


if __name__ == "__main__":
    main()
