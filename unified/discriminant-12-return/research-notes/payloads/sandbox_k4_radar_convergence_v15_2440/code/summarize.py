#!/usr/bin/env python3
"""Assemble SUMMARY.json + printed tables for the v15.2436 return:
step 1 E^R N-sequence (incl. deposited g2534 references and the
nt-sensitivity axis), mask-check comparison, step 2 c_i(L) tables with
L->0 intercepts vs same-grid local predictions, step 3 matched
q_even / T_free / Q_k at (origin, t=1.02), step 4 linearized variants.
"""
import json, os
import numpy as np

OUT = "../outputs"
CH = "../../2026-12-12-v152426-curvature-handoff/outputs"
SC = "../../2026-12-12-v152431-solid-closure/outputs"
LV = [0.01, 0.005, 0.0025]


def load(p):
    return json.load(open(p)) if os.path.exists(p) else None


def fit_intercept(xs, ys):
    """Least squares y = y0 + y1 * x (x = L^2 for the L-fits)."""
    A = np.vstack([np.ones_like(xs), xs]).T
    coef, *_ = np.linalg.lstsq(A, ys, rcond=None)
    return float(coef[0]), float(coef[1])


def ER_diag(entry):
    ER = np.array(entry["full_A7"]["ER"])
    return [float(ER[i, i]) for i in range(3)]


def main():
    S = {}
    # ---------------- step 1: E^R N-sequence at origin, t=1.02
    seq = {}
    refs = {24: "g2534_n24.json", 32: "g2534_n32.json",
            "24nt17": "g2534_nt17.json", "24nt49": "g2534_nt49.json",
            "32nt49": "g2534_n32nt49.json", "48nt17": "g2534_n48nt17.json"}
    for k, fn in refs.items():
        d = load(os.path.join(CH, fn))
        if d:
            e = d["events"]["origin"]["1.02"]["full_A7"]
            ER = np.array(e["ER"])
            seq[f"deposited_{k}"] = dict(
                ER_diag=[float(ER[i, i]) for i in range(3)],
                c_local=[float(-4 * ER[i, i] / 3) for i in range(3)])
    for tag in ("n24nt25", "n32nt25", "n48nt17", "n48nt25", "n64nt9",
                "n64nt13", "n64nt17"):
        d = load(f"{OUT}/step1_{tag}.json")
        if d:
            e = d["events"]["origin@1.02"]
            ER = ER_diag(e)
            seq[tag] = dict(
                ER_diag=ER, c_local=[-4 * v / 3 for v in ER],
                lin_ER_diag=[float(np.array(e["lin_A7"]["ER"])[i, i])
                             for i in range(3)],
                epsdiff_ER_diag=[float(np.array(e["epsdiff"]["ER"])[i, i])
                                 for i in range(3)],
                ER_full_minus_epsdiff=e["ER_full_minus_epsdiff"],
                Ric_full_diag=[float(np.array(e["full_A7"]["Ric"])[i, i])
                               for i in range(4)],
                Ric_epsdiff_diag=[float(np.array(e["epsdiff"]["Ric"])[i, i])
                                  for i in range(4)],
                wall_secs=d["wall_secs"], peak_rss_mb=d["peak_rss_mb"],
                parent_row=d["parent_row"])
    S["step1_ER_sequence_origin_t1.02"] = seq

    # ---------------- step 1b: mask check
    mask = {}
    mp = load(f"{OUT}/step1_maskn24nt25.json")
    if mp:
        e = mp["events"]["origin@1.02"]
        ER = ER_diag(e)
        mask["variant_k<=6_N24_ER_diag"] = ER
        mask["variant_k<=6_N24_c_local"] = [-4 * v / 3 for v in ER]
        e2 = mp["events"]["offcenter@1.02"]
        mask["variant_offcenter1.02_ER_diag"] = ER_diag(e2)
    g38 = load(f"{OUT}/g2538_mask24.json")
    if g38:
        ev = {}
        for name, by_t in g38["events"].items():
            ev[name] = {tt: dict(max_abs_resid_tet_bg=v["max_abs_resid_tet_bg"],
                                 resid_tet_bg=v["resid_tet_bg"])
                        for tt, v in by_t.items()}
        mask["variant_gate2538_residuals"] = ev
    for tag, fn in (("production_n24", f"{SC}/g2538_modeaudit_n24.json"),
                    ("production_n32", f"{OUT}/g2538_modeaudit_n32.json"),
                    ("variant_mask24", f"{OUT}/g2538_modeaudit_mask24.json")):
        d = load(fn)
        if d:
            mask[f"modeaudit_{tag}"] = d["events"]
    S["step1b_mask_check"] = mask

    # ---------------- step 2: radar c_i(L), intercepts, local comparison
    radar = {}
    for grid in ("n24", "n32"):
        radar[grid] = {}
        st1 = load(f"{OUT}/step1_{grid}nt25.json")
        ERloc = ER_diag(st1["events"]["origin@1.02"]) if st1 else None
        for axis in range(3):
            rows = {}
            for L in LV:
                a = load(f"{OUT}/step2_{grid}_a{axis}s+1_L{L}.json")
                if a:
                    rows[str(L)] = dict(
                        delta=a["delta_Delta_tau"], c=a["c"],
                        null_end=a["null_end"],
                        null_end_ret=a["null_end_ret"],
                        out_resid=a["out_resid"], ret_resid=a["ret_resid"],
                        Delta_tau=a["Delta_tau"],
                        Delta_tau_bg=a["Delta_tau_bg"], secs=a["secs"])
            neg = load(f"{OUT}/step2_{grid}_a{axis}s-1_L0.01.json")
            ent = dict(per_L=rows)
            if rows:
                xs = np.array([L * L for L in LV])
                ys = np.array([rows[str(L)]["c"] for L in LV])
                c0, c1 = fit_intercept(xs, ys)
                ent["intercept_c0"] = c0
                ent["fit_slope_c1"] = c1
                if ERloc is not None:
                    loc = -4 * ERloc[axis] / 3
                    ent["c_local_same_grid"] = loc
                    ent["frac_diff_L0.01"] = (rows["0.01"]["c"] - loc) / loc
                    ent["frac_diff_intercept"] = (c0 - loc) / loc
            if neg:
                ent["minus_arm_L0.01"] = dict(
                    delta=neg["delta_Delta_tau"], c=neg["c"],
                    null_end=neg["null_end"],
                    null_end_ret=neg["null_end_ret"])
                if rows:
                    ent["odd_half_diff_L0.01"] = (
                        rows["0.01"]["delta"] - neg["delta_Delta_tau"]) / 2
            radar[grid]["xyz"[axis]] = ent
    S["step2_radar"] = radar

    # lambda-linearized radar (step 4), N24, L=0.01
    lam = {}
    for axis in range(3):
        p = load(f"{OUT}/step2_n24_a{axis}s+1_L0.01_lam+0.50.json")
        m = load(f"{OUT}/step2_n24_a{axis}s+1_L0.01_lam-0.50.json")
        f = load(f"{OUT}/step2_n24_a{axis}s+1_L0.01.json")
        if p and m:
            dlin = (p["delta_Delta_tau"] - m["delta_Delta_tau"]) / (2 * 0.5)
            ent = dict(c_linearized=dlin / 0.01 ** 3,
                       delta_plus=p["delta_Delta_tau"],
                       delta_minus=m["delta_Delta_tau"])
            if f:
                ent["c_full"] = f["c"]
                ent["frac_lin_vs_full"] = (
                    ent["c_linearized"] - f["c"]) / f["c"]
            lam["xyz"[axis]] = ent
    S["step4_lambda_radar_n24"] = lam

    # ---------------- step 3: matched q_even / T_free / Q_k
    step3 = {}
    jac = load(f"{OUT}/step3_field.json")
    jacbg = load(f"{OUT}/step3_bg.json")
    for grid in ("n24", "n32"):
        st1 = load(f"{OUT}/step1_{grid}nt25.json")
        if not st1:
            continue
        e = st1["events"]["origin@1.02"]["full_A7"]
        ER = np.array(e["ER"]); E = np.array(e["E"])
        Ric = np.array(e["Ric"])
        ent = {}
        for k in range(3):
            a, b = (k + 1) % 3, (k + 2) % 3
            ent["xyz"[k]] = dict(
                q_even_local=-(E[a, a] - E[b, b]) / 6,
                T_free_local=-2 * (ER[a, a] - ER[b, b]) / 3,
                Q_local=-(Ric[a + 1, a + 1] - Ric[b + 1, b + 1]) / 12)
        step3[grid] = dict(local=ent)
        # integrated T_free from radar intercepts of the screen axes
        if grid in radar:
            tf = {}
            for k in range(3):
                a, b = (k + 1) % 3, (k + 2) % 3
                ra, rb = radar[grid]["xyz"[a]], radar[grid]["xyz"[b]]
                if "intercept_c0" in ra and "intercept_c0" in rb:
                    tf["xyz"[k]] = (ra["intercept_c0"] - rb["intercept_c0"]) / 2
            step3[grid]["T_free_over_L2_from_radar_intercepts"] = tf
    if jac:
        qint = {}
        for k in range(3):
            for mode in ("full", "lin"):
                pp = jac["axes"][f"{'xyz'[k]}_plus_{mode}"]
                mm = jac["axes"][f"{'xyz'[k]}_minus_{mode}"]
                xs = np.array([L * L for L in LV])
                qe = np.array([(pp[str(L)]["q_over_L2"]
                                + mm[str(L)]["q_over_L2"]) / 2 for L in LV])
                qo = np.array([(pp[str(L)]["q_over_L2"]
                                - mm[str(L)]["q_over_L2"]) / 2 for L in LV])
                q0, q1 = fit_intercept(xs, qe)
                qint[f"{'xyz'[k]}_{mode}"] = dict(
                    q_even_per_L=[float(v) for v in qe],
                    q_odd_per_L=[float(v) for v in qo],
                    q_even_intercept=q0, fit_slope=q1)
        step3["jacobi_n32"] = qint
    if jacbg:
        mx = 0.0
        for key, ax in jacbg["axes"].items():
            for L, v in ax.items():
                mx = max(mx, abs(v["q_over_L2"]))
        step3["jacobi_bg_max_abs_q_over_L2"] = mx
    # matched Q_k: q_even (Jacobi intercept, N32) - T_free/4 (radar, N32)
    if "jacobi_n32" in step3 and "n32" in step3 and \
            "T_free_over_L2_from_radar_intercepts" in step3["n32"]:
        Q = {}
        for k in range(3):
            kk = "xyz"[k]
            qe = step3["jacobi_n32"][f"{kk}_full"]["q_even_intercept"]
            tfree = step3["n32"]["T_free_over_L2_from_radar_intercepts"][kk]
            Q[kk] = dict(q_even_jacobi=qe, T_free_radar=tfree,
                         Q_measured=qe - tfree / 4,
                         Q_local=step3["n32"]["local"][kk]["Q_local"],
                         q_even_local=step3["n32"]["local"][kk]["q_even_local"],
                         T_free_local=step3["n32"]["local"][kk]["T_free_local"])
        step3["matched_Q_n32"] = Q
    S["step3_matched"] = step3

    with open(f"{OUT}/SUMMARY.json", "w") as f:
        json.dump(S, f, indent=1)
    print(json.dumps(S, indent=1))


if __name__ == "__main__":
    main()
