#!/usr/bin/env python3
"""Stage 3+4 (gate 2598): first-variation prediction for the existing
global-coordinate straight path families, and the apparent-matrix
decomposition with actual kernels.

Prediction per axis k and beta:  dTheta = int [M xi + xi x j] dtau,
xi = signed separation between the +beta and -beta paths projected
into the central FW triad (tangential part drops, gate 2595), M from
Route A in the boosted central FW tetrad, j the independently
computed central proper jerk. Curvature-only, jerk-only and sum are
reported separately. No fitted jerk, no scalar area normalization.

Measured side: raw beta-odd SO(3) logs (rotvec of R_-^T R_+) from the
committed v15.2500 result files, background-subtracted exactly as in
v15.2500 (background rel = I), Richardson-extrapolated to beta -> 0.
"""
import json, os, sys
import numpy as np
from scipy.interpolate import CubicSpline
from scipy.spatial.transform import Rotation
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, "/home/hatch/workspace/d12/lane_b/sandbox/runs/fw_k4_v2493")
import lib2598 as L
import fw
import run_field

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(HERE, "outputs")
RES_OLD = "/home/hatch/workspace/d12/lane_b/sandbox/runs/fw_k4_v2493/results"
BETAS = (0.08, 0.04, 0.02)
DCHI = np.sqrt(3.0) * np.log(L.TF / L.TI)


def central_fields(amp, nt, ns=801):
    """Recompute central samples in-process; splines for M(s), j(s)
    from the stage-2 JSON of the matching config."""
    prov, _ = run_field.get_provider(24, amp, nt)
    run = L.integrate_central(prov)
    ss = np.linspace(0, 1, ns)
    samp = L.sample_central(prov, run, ss)
    tag = f"a{amp}_nt{nt}"
    st = json.load(open(os.path.join(OUT, f"central_{tag}.json")))
    ex_s = np.array(st["ex"]["s"]); ex_M = np.array(st["ex"]["M_fw"])
    M_spl = [[CubicSpline(ex_s, ex_M[:, i, k]) for k in range(3)]
             for i in range(3)]
    jf = st["jerk_finest"]
    tau_j = np.array(jf["tau"]); j_j = np.array(jf["j"])
    s_j = np.interp(tau_j, samp["tau"], samp["s"])
    j_spl = [CubicSpline(s_j, j_j[:, i]) for i in range(3)]
    return prov, samp, M_spl, j_spl


def predict(amp, nt):
    prov, samp, M_spl, j_spl = central_fields(amp, nt)
    ss = samp["s"]; dtauds = samp["dtauds"]
    Y = samp["Y"]; U = samp["U"]
    # metric at central events on the fine grid
    gs = []
    for n in range(len(ss)):
        g, _ = prov.metric_g_dg(samp["t"][n], samp["X"][n])
        gs.append(g)
    gs = np.array(gs)
    M_s = np.array([[M_spl[i][k](ss) for k in range(3)] for i in range(3)])
    M_s = np.moveaxis(M_s, -1, 0)  # (ns,3,3)
    j_s = np.array([j_spl[i](ss) for i in range(3)]).T  # (ns,3)
    out = {}
    for k in range(3):
        for beta in BETAS:
            dX = np.zeros((len(ss), 3))
            dX[:, k] = 2 * (beta * DCHI / np.pi) * np.sin(np.pi * ss) ** 2
            # xi^i = g( (0,dX), S_i ): W_nu = V^mu g_munu, xi^i = W . S_i
            V = np.zeros((len(ss), 4)); V[:, 1:] = dX
            W = np.einsum('nm,nmk->nk', V, gs)
            xi = np.einsum('nk,nki->ni', W, Y)
            integ_c = np.einsum('nij,nj->ni', M_s, xi) * dtauds[:, None]
            integ_j = np.cross(xi, j_s) * dtauds[:, None]
            dth_c = np.trapz(integ_c, ss, axis=0)
            dth_j = np.trapz(integ_j, ss, axis=0)
            a_vec = np.trapz(xi / beta * dtauds[:, None], ss, axis=0)
            out[f"ax{k}_b{beta}"] = dict(
                curv=dth_c.tolist(), jerk=dth_j.tolist(),
                sum=(dth_c + dth_j).tolist(), a_vec=a_vec.tolist())
    return out


def measured(tag_suffix="", N=24):
    """rotvec coefficients from committed v15.2500 results."""
    res = {}
    for k in range(3):
        for beta in BETAS:
            f = json.load(open(os.path.join(
                RES_OLD, f"st_offc_N{N}_a0.1_b{beta}_ax{k}{tag_suffix}.json")))
            b = json.load(open(os.path.join(
                RES_OLD, f"st_offc_N{N}_a0.0_b{beta}_ax{k}{tag_suffix}.json")))
            Rf = np.array(f["rel"]["R"]); Rb = np.array(b["rel"]["R"])
            rv_res = Rotation.from_matrix(Rb.T @ Rf).as_rotvec()
            rv_raw = Rotation.from_matrix(Rf).as_rotvec()
            res[f"ax{k}_b{beta}"] = dict(rv_resid=rv_res.tolist(),
                                         rv_raw=rv_raw.tolist(),
                                         bg_angle_deg=b["rel"]["angle_deg"])
    return res


def richardson_coeff(rv_by_beta):
    """c1 = lim rv(beta)/beta from two-speed Richardson (.04,.02),
    plus the raw per-beta coefficients."""
    c = {b: np.array(rv_by_beta[b]) / b for b in BETAS}
    c1 = (4 * c[0.02] - c[0.04]) / 3.0
    c1_84 = (4 * c[0.04] - c[0.08]) / 3.0
    return c, c1, c1_84


def main():
    pred = predict(0.1, 25)
    pred49 = predict(0.1, 49)
    meas = measured()
    out = dict(prediction_nt25=pred, prediction_nt49=pred49)
    # per-axis comparison
    comp = {}
    Acols = []; Ccols = []; Jcols = []; Mcols = []
    for k in range(3):
        rvb = {b: meas[f"ax{k}_b{b}"]["rv_resid"] for b in BETAS}
        c, c1, c1_84 = richardson_coeff(rvb)
        pc = {b: np.array(pred[f"ax{k}_b{b}"]["curv"]) / b for b in BETAS}
        pj = {b: np.array(pred[f"ax{k}_b{b}"]["jerk"]) / b for b in BETAS}
        ps = {b: pc[b] + pj[b] for b in BETAS}
        comp[f"ax{k}"] = dict(
            meas_coeff={str(b): c[b].tolist() for b in BETAS},
            meas_c1_richardson=c1.tolist(), meas_c1_richardson_84=c1_84.tolist(),
            pred_curv_coeff={str(b): pc[b].tolist() for b in BETAS},
            pred_jerk_coeff={str(b): pj[b].tolist() for b in BETAS},
            pred_sum_coeff={str(b): ps[b].tolist() for b in BETAS},
            err_sum_vs_c1=float(np.linalg.norm(ps[0.02] - c1)),
            err_curv_vs_c1=float(np.linalg.norm(pc[0.02] - c1)),
            rel_err_sum=float(np.linalg.norm(ps[0.02] - c1) / np.linalg.norm(c1)),
            rel_err_curv=float(np.linalg.norm(pc[0.02] - c1) / np.linalg.norm(c1)))
        Acols.append(np.array(pred[f"ax{k}_b0.04"]["a_vec"]))
        Ccols.append(pc[0.04]); Jcols.append(pj[0.04]); Mcols.append(c1)
    Aker = np.column_stack(Acols); Cmat = np.column_stack(Ccols)
    Jmat = np.column_stack(Jcols); Mmat = np.column_stack(Mcols)
    Ainv = np.linalg.inv(Aker)
    M_ext = Cmat @ Ainv; J_eq = Jmat @ Ainv; M_app = Mmat @ Ainv
    M_pred = M_ext + J_eq
    from extract import EPS
    def sym(m): return 0.5 * (m + m.T)
    def asym(m): return 0.5 * (m - m.T)
    def ric0(m): return np.einsum('ik,ikj->j', m, EPS)
    jbar = 0.5 * ric0(J_eq)
    decomp = dict(
        A_kernel=Aker.tolist(), A_kernel_cond=float(np.linalg.cond(Aker)),
        M_ext_fw=M_ext.tolist(), J_eq=J_eq.tolist(),
        J_eq_sym_norm=float(np.linalg.norm(sym(J_eq))),
        M_pred_eq=M_pred.tolist(), M_app=M_app.tolist(),
        B_ext=sym(M_ext).tolist(), B_app=sym(M_app).tolist(),
        B_err_actual_kernels=float(np.linalg.norm(sym(M_app) - sym(M_ext))),
        B_rel_err_actual_kernels=float(
            np.linalg.norm(sym(M_app) - sym(M_ext)) / np.linalg.norm(sym(M_ext))),
        Ric0_ext=ric0(M_ext).tolist(), Ric0_app=ric0(M_app).tolist(),
        jbar_from_Jeq=jbar.tolist(),
        Ric0_app_minus_2jbar=(ric0(M_app) - 2 * jbar).tolist(),
        flux_err_before_jerk=float(np.linalg.norm(ric0(M_app) - ric0(M_ext))),
        flux_err_after_jerk=float(np.linalg.norm(
            ric0(M_app) - 2 * jbar - ric0(M_ext))),
        total_err_pred_vs_app=float(np.linalg.norm(M_app - M_pred)),
        total_err_curvonly_vs_app=float(np.linalg.norm(M_app - M_ext)))
    out["comparison"] = comp
    out["decomposition_actual_kernels"] = decomp
    out["measured"] = meas
    json.dump(out, open(os.path.join(OUT, "stage3_prediction.json"), "w"),
              indent=1)
    print(json.dumps(comp, indent=1))
    print(json.dumps({k: v for k, v in decomp.items()
                      if not isinstance(v, list)}, indent=1))
    print("STAGE3_DONE")


if __name__ == "__main__":
    main()
