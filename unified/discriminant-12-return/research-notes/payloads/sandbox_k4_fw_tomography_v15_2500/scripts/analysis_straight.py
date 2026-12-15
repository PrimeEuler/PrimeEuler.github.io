#!/usr/bin/env python3
"""Straight-excursion analysis (gates 2583-2586):
- off-center: residual rotvec per axis/beta, A_F by the declared
  construction, column estimates rv/A -> M_est, Richardson in beta,
  comparison vs extracted M(t_i), sin^2-weighted M_w along the
  central worldline, and midpoint M(t_m).
- origin: parity-null (field R_rel angle itself).
Writes summary_straight.json."""
import json, os, sys
import numpy as np
from scipy.spatial.transform import Rotation
sys.path.insert(0, ".")
import fw
import run_field
from extract import extract_M

HERE = os.path.dirname(os.path.abspath(__file__))
RES = os.path.join(HERE, "results")
BASE = fw.CENTER + np.array([0.7, -0.5, 0.3])


def load(name):
    fp = os.path.join(RES, name + ".json")
    return json.load(open(fp)) if os.path.exists(fp) else None


def area_vec_straight(amp, N, beta, axis, tf, Xc):
    prov, _ = run_field.get_provider(N, amp, 25)
    ti = 1.02
    p = fw.StraightPath(beta, 1, ti=ti, tf=tf, base=Xc, axis=axis)
    g0, _ = prov.metric_g_dg(ti, Xc)
    gam = g0[1:, 1:]
    w, V = np.linalg.eigh(gam)
    gsqrt = (V * np.sqrt(w)) @ V.T
    ss = np.linspace(0, 1, 401)
    vals = []
    for s in ss:
        t = p.t_of_s(s)
        dX = (fw.StraightPath(beta, 1, ti=ti, tf=tf, base=Xc,
                              axis=axis).X_of_s(s)
              - fw.StraightPath(beta, -1, ti=ti, tf=tf, base=Xc,
                                axis=axis).X_of_s(s))
        gc, _ = prov.metric_g_dg(t, Xc)
        vals.append(gsqrt @ dX * np.sqrt(-gc[0, 0]) * p.dtds(s))
    return np.trapz(np.array(vals), ss, axis=0)


def weighted_M(amp, N, tf, Xc, ns=17):
    """M_w = 2 int_0^1 sin^2(pi s) M(t(s)) ds along central
    worldline; also M at midpoint and at t_i. Tetrad: slice-normal
    at each event (declared identification)."""
    prov, _ = run_field.get_provider(N, amp, 25)
    ev = prov.ev
    ti = 1.02
    L = np.log(tf / ti)
    ss = np.linspace(0, 1, ns)
    Ms = []
    for s in ss:
        t = ti * np.exp(L * s)
        g, dg, ddg = ev.metric(t, Xc)
        T = fw.slice_normal_tetrad(g, np.linalg.inv(g))
        Ms.append(extract_M(g, dg, ddg, T)["M"])
    Ms = np.array(Ms)
    wgt = np.sin(np.pi * ss) ** 2
    Mw = 2 * np.trapz(Ms * wgt[:, None, None], ss, axis=0)
    return Mw, Ms[0], Ms[ns // 2]


def main():
    S = {}
    Mw, M_ti, M_tm = weighted_M(0.1, 24, 1.06, BASE)
    S["weighted_M_a0.1_N24"] = dict(M_w=Mw.tolist(), M_ti=M_ti.tolist(),
                                    M_mid=M_tm.tolist())
    print("M_w computed", flush=True)
    # ---- off-center ladder
    lad = {}
    Mest_by_beta = {}
    for beta in (0.08, 0.04, 0.02):
        Mest = np.zeros((3, 3)); det = {}
        for axis in (0, 1, 2):
            bg = load(f"st_offc_N24_a0.0_b{beta}_ax{axis}")
            f = load(f"st_offc_N24_a0.1_b{beta}_ax{axis}")
            if bg is None or f is None:
                continue
            Rres = np.array(bg["rel"]["R"]).T @ np.array(f["rel"]["R"])
            rv = Rotation.from_matrix(Rres).as_rotvec()
            A = area_vec_straight(0.1, 24, beta, axis, 1.06, BASE)
            kdom = int(np.argmax(np.abs(A)))
            Mest[:, axis] = rv / A[kdom] if abs(A[kdom]) > 0 else rv
            det[f"ax{axis}"] = dict(
                resid_rotvec=list(rv),
                resid_angle_deg=float(np.degrees(np.linalg.norm(rv))),
                bg_rel_angle_deg=bg["rel"]["angle_deg"],
                A_vec=list(A),
                clock_field_minus_bg_plus=f["tau_plus"]
                - bg["tau_plus"],
                clock_field_minus_bg_minus=f["tau_minus"]
                - bg["tau_minus"])
        Mest_by_beta[beta] = Mest
        lad[f"b{beta}"] = dict(M_est=Mest.tolist(),
                               M_est_err_vs_Mw=float(np.linalg.norm(
                                   Mest - Mw)),
                               M_est_err_vs_Mti=float(np.linalg.norm(
                                   Mest - M_ti)),
                               detail=det)
    if 0.04 in Mest_by_beta and 0.02 in Mest_by_beta:
        Mr = (4 * Mest_by_beta[0.02] - Mest_by_beta[0.04]) / 3
        lad["richardson_04_02"] = dict(
            M_rich=Mr.tolist(),
            err_vs_Mw=float(np.linalg.norm(Mr - Mw)),
            err_vs_Mti=float(np.linalg.norm(Mr - M_ti)))
    if 0.08 in Mest_by_beta and 0.04 in Mest_by_beta:
        Mr = (4 * Mest_by_beta[0.04] - Mest_by_beta[0.08]) / 3
        lad["richardson_08_04"] = dict(
            M_rich=Mr.tolist(),
            err_vs_Mw=float(np.linalg.norm(Mr - Mw)),
            err_vs_Mti=float(np.linalg.norm(Mr - M_ti)))
    # decompose best estimate (Richardson if available)
    Mest = (lad.get("richardson_04_02", {}).get("M_rich")
            or Mest_by_beta.get(0.02))
    if Mest is not None:
        Mest = np.array(Mest)
        from extract import EPS
        B = 0.5 * (Mest + Mest.T)
        Ric0 = np.einsum('ik,ikj->j', Mest, EPS)
        Bw = 0.5 * (Mw + Mw.T)
        Ric0w = np.einsum('ik,ikj->j', Mw, EPS)
        lad["decomposition"] = dict(
            B_meas=B.tolist(), B_extracted_weighted=Bw.tolist(),
            B_err=float(np.linalg.norm(B - Bw)),
            Ric0_meas=list(Ric0), Ric0_extracted_weighted=list(Ric0w),
            Ric0_err=float(np.linalg.norm(Ric0 - Ric0w)))
    S["offcenter_ladder"] = lad
    # ---- tf104 + N32 + amp005 spot entries
    spot = {}
    for tag, nm_bg, nm_f in [
            ("tf104", "st_offc_N24_a0.0_b0.04_ax{ax}_tf104",
             "st_offc_N24_a0.1_b0.04_ax{ax}_tf104"),
            ("N32", "st_offc_N32_a0.0_b0.04_ax{ax}",
             "st_offc_N32_a0.1_b0.04_ax{ax}")]:
        for axis in (0, 1, 2):
            bg = load(nm_bg.format(ax=axis)); f = load(nm_f.format(
                ax=axis))
            if bg is None or f is None:
                continue
            Rres = np.array(bg["rel"]["R"]).T @ np.array(f["rel"]["R"])
            rv = Rotation.from_matrix(Rres).as_rotvec()
            spot[f"{tag}_ax{axis}"] = dict(
                resid_rotvec=list(rv),
                resid_angle_deg=float(np.degrees(np.linalg.norm(rv))))
    S["spots"] = spot
    # ---- origin parity null
    par = {}
    for axis in (0, 1, 2):
        for amp in (0.0, 0.1):
            c = load(f"st_origin_N24_a{amp}_b0.04_ax{axis}")
            if c:
                par[f"a{amp}_ax{axis}"] = dict(
                    rel_angle_deg=c["rel"]["angle_deg"],
                    rel_axis=c["rel"]["axis"],
                    gram_max=max(c["diag_plus"]["gram"],
                                 c["diag_minus"]["gram"]))
    S["origin_parity"] = par
    json.dump(S, open(os.path.join(HERE, "summary_straight.json"),
                      "w"), indent=1)
    print(json.dumps(S, indent=1))


if __name__ == "__main__":
    main()
