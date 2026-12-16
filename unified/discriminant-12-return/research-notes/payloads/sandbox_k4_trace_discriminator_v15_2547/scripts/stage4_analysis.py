#!/usr/bin/env python3
"""Stage 4: synthesis. Per grid/vertex combine
  - local tensors (stage-2 archive): trER, trK, Q, c_i, P_i, s_k, u_k,
    D_balance, off-diagonals;
  - actual-ray Jacobi ladder estimates: P_i, s_k = (q, r) intercepts;
  - free-mirror radar ladder: c_i(L) -> c0_i, Csum; diagonal arms ->
    u_k (gate 2642 quarter differences);
  - trace reconstruction (total and consistently background-
    subtracted channels) vs local traces; Q_est vs Q_local with
    propagated ladder-spread uncertainties;
  - D_balance: local vs H(Q)/H(s) from rays (gate 2642 estimator).
Tolerant of missing stage-3 pieces (marks them null).
"""
import json
import os

import numpy as np

RUN = "/home/hatch/workspace/d12/lane_b/sandbox/runs/" \
      "2026-12-15-gate2638-trace-discriminator"
OUT = RUN + "/outputs"
T = 1.02
K0 = 1.0 / T ** 2
CFG = {"n24": "n24nt25", "n32": "n32nt25", "n48": "n48nt17",
       "n64": "n64nt9"}
AXES = "xyz"
PAIRS = [(0, 1), (0, 2), (1, 2)]         # (a, b) for ray axis k
DIAG = {(0, 1): ("x+y", "x-y"), (0, 2): ("x+z", "x-z"),
        (1, 2): ("y+z", "y-z")}


def stf(A):
    A = np.asarray(A, float)
    return A - np.trace(A) / 3.0 * np.eye(3)


def S_k(A, k):
    a, b = (k + 1) % 3, (k + 2) % 3
    return np.array([(A[a, a] - A[b, b]) / 2.0, A[a, b]])


def H(vs):
    return float(np.sqrt((4.0 / 3.0) * sum(v[0] ** 2 for v in vs)
                         + 2.0 * sum(v[1] ** 2 for v in vs)))


def load(p):
    return json.load(open(p)) if os.path.exists(p) else None


def radar_c0(grid, vertex, dname):
    """Ladder extrapolation of c(L) for one direction: returns
    (c0_3pt, c0_2pt, odd_half_diff_L001, per_L dict)."""
    per = {}
    odd = None
    for L in (0.01, 0.005, 0.0025):
        d = load(f"{OUT}/radar/{grid}_{vertex}_{dname}_L{L}.json")
        if d:
            per[L] = d["c"]
    dn = load(f"{OUT}/radar/{grid}_{vertex}_{dname}_L0.01_neg.json")
    if dn and 0.01 in per:
        odd = 0.5 * (per[0.01] - dn["c"])
    if len(per) >= 3:
        Ls = sorted(per)
        A = np.vstack([np.ones(3), Ls, np.array(Ls) ** 2]).T
        coef = np.linalg.solve(A, [per[l] for l in Ls])
        c3 = float(coef[0])
        c2 = float(np.polyfit(Ls[:2], [per[l] for l in Ls[:2]], 1)[1])
        return c3, c2, odd, per, 3
    if len(per) == 2:
        Ls = sorted(per)
        c2 = float(np.polyfit(Ls, [per[l] for l in Ls], 1)[1])
        return c2, c2, odd, per, 2
    if len(per) == 1:
        return per[0.01], per[0.01], odd, per, 1
    return None, None, odd, per, 0


def bg_csum():
    """Csum of the FLRW background from the cached bg radar arms
    (axis-x direction; isotropy spot-checked): c_bg(L) =
    (Delta_tau_bg - 2L)/L^3, same ladder extrapolation as the field."""
    per = {}
    for L in (0.01, 0.005, 0.0025):
        d = load(f"{OUT}/radar/bg_L{L}_n+1.000_+0.000_+0.000.json")
        if d:
            per[L] = (d["Delta_tau"] - 2 * L) / L ** 3
    if len(per) >= 2:
        Ls = sorted(per)
        return float(np.polyfit(Ls, [per[l] for l in Ls], 1)[1]), per
    if per:
        return float(list(per.values())[0]), per
    return 0.0, per


def main():
    flrw = load(f"{OUT}/jacobi_flrw_control_x.json")
    P_bg_meas = flrw["estimates"]["p"]["intercept_2pt"] if flrw else None
    Csum_bg, Csum_bg_per = bg_csum()
    P_bg_analytic = -(2 * K0) / 12.0
    res = {"P_bg_measured_FLRW_x": P_bg_meas,
           "P_bg_analytic": P_bg_analytic,
           "Csum_bg_per_axis": Csum_bg, "Csum_bg_per_L": Csum_bg_per,
           "grids": {}}
    for grid, cfg in CFG.items():
        arch = load(f"{OUT}/archive_{cfg}_A01.json")
        if arch is None:
            continue
        for vertex in ("origin", "offcenter", "generic"):
            if vertex != "origin" and grid != "n32":
                continue
            ev = arch["events"][vertex]
            ER = np.array(ev["ER"]); K = np.array(ev["K"])
            W = np.array(ev["E"]); Ric = np.array(ev["Ric"])
            P = Ric[1:, 1:]
            trER, trK = float(np.trace(ER)), float(np.trace(K))
            loc = dict(
                trER=trER, trK=trK, Q=-trER / trK,
                c_local=[float(-4 * ER[i, i] / 3) for i in range(3)],
                P_local=[float(-ev["scalars"]["opt_trO_even"][AXES[i]] / 12)
                         for i in range(3)],
                s_local=[(-S_k(W, k) / 3).tolist() for k in range(3)],
                u_local=[(-S_k(ER, k) / 3).tolist() for k in range(3)],
                D_balance=float(np.linalg.norm(stf(P))
                                / (2 * np.linalg.norm(W))),
                W_norm=float(np.linalg.norm(W)),
                STFP_norm=float(np.linalg.norm(stf(P))))
            loc["Q_local_vec"] = [
                (np.array(loc["s_local"][k]) - np.array(loc["u_local"][k])
                 ).tolist() for k in range(3)]
            loc["D_balance_from_local_su"] = H(
                [np.array(v) for v in loc["Q_local_vec"]]) / H(
                [np.array(v) for v in loc["s_local"]])
            g = {"local": loc}
            # ---- Jacobi
            est = load(f"{OUT}/jacobi/{grid}_{vertex}_estimates.json")
            if est:
                Pj, sj = [], []
                for i, axn in enumerate(AXES):
                    Pj.append(est[axn]["p"]["intercept_3pt"])
                    sj.append([est[axn]["q"]["intercept_3pt"],
                               est[axn]["r"]["intercept_3pt"]])
                g["jacobi"] = dict(
                    P=Pj, s=sj,
                    P_spread=[est[a]["p"]["spread"] for a in AXES],
                    Psum=float(sum(Pj)))
            # ---- radar axes
            c0, c0_spread, odds = [], [], []
            ok = True
            for axn in AXES:
                a3, a2, odd, per, _nl = radar_c0(grid, vertex, axn)
                if a3 is None:
                    ok = False
                    break
                c0.append(a3); c0_spread.append(abs(a3 - a2)); odds.append(odd)
            if ok:
                Csum_sub = float(sum(c0))
                dC = float(np.sqrt(sum(s ** 2 for s in c0_spread)))
                g["radar"] = dict(c0=c0, c0_spread=c0_spread,
                                  odd_half_diff_L001=odds,
                                  Csum_subtracted=Csum_sub,
                                  Csum_total=Csum_sub + 3 * Csum_bg,
                                  Csum_unc=dC)
                # ---- radar diagonals -> u_k
                uk, uk_ok, uk_single = [], True, False
                # axes finite-L correction ratios (for single-L diagonals)
                ax_corr = []
                for i, axn in enumerate(AXES):
                    _a3, _a2, _o, per_ax, _n = radar_c0(grid, vertex, axn)
                    if 0.01 in per_ax and c0[i] != 0:
                        ax_corr.append(abs(c0[i] / per_ax[0.01]))
                for k in range(3):
                    a, b = (k + 1) % 3, (k + 2) % 3
                    dp, dm = DIAG[tuple(sorted((a, b)))]
                    cp, _, _, _, nlp = radar_c0(grid, vertex, dp)
                    cm, _, _, _, nlm = radar_c0(grid, vertex, dm)
                    if cp is None or cm is None:
                        uk_ok = False
                        break
                    if nlp == 1 or nlm == 1:
                        uk_single = True
                    uk.append([(c0[a] - c0[b]) / 8.0, (cp - cm) / 8.0])
                if uk_ok:
                    g["radar"]["u"] = uk
                    g["radar"]["u_single_L"] = uk_single
                    g["radar"]["axes_corr_ratios"] = ax_corr
            # ---- reconstruction
            if "radar" in g and "jacobi" in g:
                Csum = g["radar"]["Csum_total"]; dC = g["radar"]["Csum_unc"]
                Psum = g["jacobi"]["Psum"]
                dP = float(np.sqrt(sum(
                    s ** 2 for s in g["jacobi"]["P_spread"])))
                trE_est = -3 * Csum / 4
                trK_est = -6 * Psum + 3 * Csum / 4
                Q_est = Csum / (Csum - 8 * Psum)
                den = (Csum - 8 * Psum) ** 2
                dQ = float(np.sqrt(((-8 * Psum / den) * dC) ** 2
                                   + ((8 * Csum / den) * dP) ** 2)) \
                    if den > 0 else None
                # perturbation channel (bg subtracted in BOTH channels;
                # the radar c values are already bg-subtracted per arm)
                dCsum = g["radar"]["Csum_subtracted"]
                dPsum = Psum - 3 * P_bg_meas if P_bg_meas else None
                rec = dict(Csum=Csum, Csum_unc=dC, Psum=Psum, Psum_unc=dP,
                           trE_est=trE_est, trK_est=trK_est, Q_est=Q_est,
                           Q_unc=dQ,
                           trE_local=trER, trK_local=trK,
                           Q_local=-trER / trK)
                if dPsum is not None:
                    rec["delta_trE_est"] = -3 * dCsum / 4
                    rec["delta_trK_est"] = -6 * dPsum + 3 * dCsum / 4
                    rec["delta_trK_local"] = trK - 3 * K0
                # estimator calibration from the FLRW control ONLY
                # (ratio analytic/measured on the independent control;
                # never fitted to the field target)
                if P_bg_meas:
                    cal = P_bg_analytic / P_bg_meas
                    Pc = Psum * cal
                    rec["P_cal_factor"] = cal
                    rec["Psum_cal"] = Pc
                    rec["trK_est_cal"] = -6 * Pc + 3 * Csum / 4
                    rec["Q_est_cal"] = Csum / (Csum - 8 * Pc)
                    rec["delta_trK_est_cal"] = \
                        -6 * (Pc - 3 * P_bg_analytic) + 3 * dCsum / 4
                g["reconstruction"] = rec
                sv = [np.array(v) for v in g["jacobi"]["s"]]
                uv_loc = [np.array(v) for v in loc["u_local"]]
                qv_loc = [sv[k] - uv_loc[k] for k in range(3)]
                g["D_balance_ray_s_localu"] = dict(
                    s=[v.tolist() for v in sv],
                    Q_vec=[v.tolist() for v in qv_loc],
                    D=float(H(qv_loc) / H(sv)), H_s=float(H(sv)),
                    H_Q=float(H(qv_loc)), D_local=loc["D_balance"])
                if "u" in g["radar"]:
                    uv = [np.array(v) for v in g["radar"]["u"]]
                    qv = [sv[k] - uv[k] for k in range(3)]
                    g["D_balance_ray"] = dict(
                        s=[v.tolist() for v in sv],
                        u=[v.tolist() for v in uv],
                        Q_vec=[v.tolist() for v in qv],
                        D=float(H(qv) / H(sv)), H_s=float(H(sv)),
                        H_Q=float(H(qv)),
                        D_local=loc["D_balance"],
                        u_single_L=g["radar"].get("u_single_L", False))
            res["grids"].setdefault(grid, {})[vertex] = g
    json.dump(res, open(f"{OUT}/stage4_analysis.json", "w"), indent=1)
    for grid, vv in res["grids"].items():
        for vertex, g in vv.items():
            loc = g["local"]
            print(f"== {grid} {vertex}: local trER={loc['trER']:+.6f} "
                  f"trK={loc['trK']:.6f} Q={loc['Q']:+.6f} "
                  f"Dbal={loc['D_balance']:.6f} "
                  f"(su-check {loc['D_balance_from_local_su']:.6f})")
            if "reconstruction" in g:
                r = g["reconstruction"]
                print(f"   rays: Csum={r['Csum']:+.6f}±{r['Csum_unc']:.6f} "
                      f"Psum={r['Psum']:+.6f}±{r['Psum_unc']:.6f} "
                      f"Q_est={r['Q_est']:+.6f}±{r['Q_unc']:.6f} "
                      f"(local {r['Q_local']:+.6f})")
                print(f"   trE_est={r['trE_est']:+.6f} (local "
                      f"{r['trE_local']:+.6f})  trK_est={r['trK_est']:.6f} "
                      f"(local {r['trK_local']:.6f})")
                if "delta_trK_est" in r:
                    print(f"   delta: dtrK_est={r['delta_trK_est']:+.6f} "
                          f"(local {r['delta_trK_local']:+.6f})")
            if "D_balance_ray" in g:
                d = g["D_balance_ray"]
                print(f"   D_ray={d['D']:.6f} (local {d['D_local']:.6f}) "
                      f"H_s={d['H_s']:.6f} H_Q={d['H_Q']:.6f}")


if __name__ == "__main__":
    main()
