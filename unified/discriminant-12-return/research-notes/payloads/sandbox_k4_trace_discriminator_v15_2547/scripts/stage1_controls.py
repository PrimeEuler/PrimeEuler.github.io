#!/usr/bin/env python3
"""Stage 1 (gate 2638 return): reproduce every archived control number
from the archived v15.2441 step1 outputs ALONE (no field rerun).

Checks: gate 2635 trace pair/Q + K diagonals + trE^R=Ric00 + C column;
gate 2636 isotropic diagonal mismatch (formula identification);
gate 2637 deltaR, trK fractions, deltaK/ER diag norm ratios, N64
Weyl-diag reconstruction; gate 2637 optical traces incl. the N64
predicted triple; gate 2640/2641 D_balance / anti-alignment cosines /
W and STF(P) norms (v15.2532 cross-check).
"""
import json
import numpy as np

RAD = "/home/hatch/workspace/d12/lane_b/sandbox/runs/" \
      "2026-12-12-v152436-radar-convergence/outputs"
T = 1.02
K0 = 1.0 / T**2

CONFIGS = ["n24nt25", "n32nt25", "n48nt17", "n64nt9"]
GATE_2635 = {  # (trER, trK, Q)
    "n24nt25": (0.0441740836558871, 2.91829689032, -0.0151369396),
    "n32nt25": (0.0261866972645762, 2.90090000431, -0.00902709408),
    "n48nt17": (-0.0000795180755908, 2.87527823439, 0.0000276557846),
    "n64nt9": (0.00255557050118148, 2.87786147757, -0.000888010254),
}
GATE_KDIAG = {
    "n24nt25": (0.97846319, 0.97571517, 0.96411853),
    "n32nt25": (0.97909779, 0.96595037, 0.95585185),
    "n48nt17": (0.97740876, 0.95185680, 0.94601267),
    "n64nt9": (0.97757326, 0.95332739, 0.94696083),
}
GATE_C = [-66.0635524, -110.77762, 36158.8005, -1126.11312]
GATE_MISMATCH_INV = [0.71827346, 0.71371580, 0.70724847, 0.70788746]
GATE_DELTAR = [-0.0187670741, -0.0175860733, -0.0162971825, -0.0164008733]
GATE_TRK_FRAC = [1.01206536, 1.00603212, 0.99714649, 0.99804236]
GATE_NORMRATIO = [0.3182231936, 0.4276192753, 0.9104847889, 0.8854214153]
GATE_OPT_N64 = (1.92199768, 1.92242610, 1.91641031)
GATE_2640 = {  # cosine, D_balance, ||W||, ||STF(P)||
    "n24nt25": (-0.3747340197478205, 1.0442244336024742,
                0.03315041703225192, 0.06923295089837814),
    "n32nt25": (0.26274096795316765, 0.6812824272432446,
                0.02665618684614413, 0.03632078335118106),
    "n48nt17": (0.9351709970083936, 0.1631693678759787,
                0.02474693209631567, 0.00807588253405121),
    "n64nt9": (0.9860355102539606, 0.09739598996699167,
               0.024367806272195376, 0.004746653230408739),
}
GATE_2641 = {  # N64 negative controls: D_balance, ||W||, ||STF(P)||, cosine
    "offcenter@1.02": (1.2789782559180092, 0.0735425880307563,
                       0.18811874195054665, -0.6459532980786328),
    "generic@1.02": (1.2697254485512077, 0.03906721836305337,
                     0.09920928271935184, -0.646517561795823),
}


def stf(A):
    return A - np.trace(A) / 3.0 * np.eye(3)


def blocks(fa):
    ER = np.array(fa["ER"]); E = np.array(fa["E"]); B = np.array(fa["B"])
    Ric = np.array(fa["Ric"]); Rsc = float(fa["Rsc"])
    Ric_sp = Ric[1:, 1:]
    trER = float(np.trace(ER))
    trK = (float(np.trace(Ric_sp)) + trER) / 2.0
    K = trK * np.eye(3) - Ric_sp - ER
    return ER, E, B, Ric, Rsc, K, trER, trK


def mismatch_variants(ERd, Kd):
    """Try candidate definitions of the gate-2636 relative mismatch.
    Returns dict variant -> {sign: (mismatch, 1/mismatch, a*)}."""
    d = np.concatenate([ERd, Kd])
    out = {}
    for name, dd, mm in [
        ("V1_norm_data_unit_model", d / np.linalg.norm(d), None),
        ("V2_raw_data_unit_model", d, None),
        ("V3_raw_data_raw_model", d, "raw"),
    ]:
        out[name] = {}
        for s in (+1, -1):
            m = np.array([-1., -1., -1., s, s, s])
            if mm != "raw":
                m = m / np.linalg.norm(m)
            a = float(dd @ m / (m @ m)) if mm == "raw" else float(dd @ m)
            a = max(a, 0.0)
            r = dd - a * m
            rel_data = np.linalg.norm(r) / np.linalg.norm(dd)
            rel_model = np.linalg.norm(r) / (a * np.linalg.norm(m)) \
                if a > 0 else np.inf
            out[name][s] = dict(a=a, rel_data=rel_data,
                                inv_rel_data=1.0 / rel_data,
                                rel_model=rel_model,
                                inv_rel_model=1.0 / rel_model)
    return out


def main():
    res = {"t": T, "k0": K0, "configs": {}}
    for ci, cfg in enumerate(CONFIGS):
        d = json.load(open(f"{RAD}/step1_{cfg}.json"))
        fa = d["events"]["origin@1.02"]["full_A7"]
        ER, E, B, Ric, Rsc, K, trER, trK = blocks(fa)
        Ric00 = float(Ric[0, 0])
        Q = -trER / trK
        g_trER, g_trK, g_Q = GATE_2635[cfg]
        row = {
            "trER": trER, "trER_minus_Ric00": trER - Ric00,
            "trK": trK, "Q": Q,
            "gate_trER": g_trER, "gate_trK": g_trK, "gate_Q": g_Q,
            "d_trER": trER - g_trER, "d_trK": trK - g_trK, "d_Q": Q - g_Q,
            "C": trK / (-trER), "gate_C": GATE_C[ci],
            "K_diag": np.diag(K).tolist(),
            "gate_K_diag": list(GATE_KDIAG[cfg]),
            "K_diag_max_abs_diff": float(np.max(np.abs(
                np.diag(K) - np.array(GATE_KDIAG[cfg])))),
            "deltaR": 2.0 * ((trK - 3 * K0) - trER),
            "gate_deltaR": GATE_DELTAR[ci],
            "trK_frac": trK / (3 * K0), "gate_trK_frac": GATE_TRK_FRAC[ci],
            "normratio_dK_ER_diag": float(
                np.linalg.norm(np.diag(K) - K0) / np.linalg.norm(np.diag(ER))),
            "gate_normratio": GATE_NORMRATIO[ci],
            "offdiag_max": {
                "ER": float(np.max(np.abs(ER - np.diag(np.diag(ER))))),
                "Ric_sp": float(np.max(np.abs(
                    Ric[1:, 1:] - np.diag(np.diag(Ric[1:, 1:]))))),
                "E": float(np.max(np.abs(E - np.diag(np.diag(E))))),
                "B": float(np.max(np.abs(B - np.diag(np.diag(B))))),
                "Ric_0i": float(np.max(np.abs(Ric[0, 1:]))),
            },
        }
        # optical traces from archived opt dict
        opt = fa["opt"]
        traces, ident_resid = [], []
        for ax, axn in enumerate("xyz"):
            o = opt[axn]
            ev = np.array(o["even"])
            traces.append(float(np.trace(ev)))
            ident_resid.append(abs(traces[-1] - (Ric00 + Ric[ax + 1, ax + 1])))
        row["opt_trO_even"] = traces
        row["opt_identity_max_resid"] = max(ident_resid)
        row["opt_sum_minus_2_trER_trK"] = sum(traces) - 2 * (trER + trK)
        if cfg == "n64nt9":
            row["gate_opt_N64"] = list(GATE_OPT_N64)
            row["opt_N64_max_abs_diff"] = float(np.max(np.abs(
                np.array(traces) - np.array(GATE_OPT_N64))))
            row["gate_dK_diag_N64"] = [0.01640448, -0.00784140, -0.01420795]
            row["dK_diag"] = (np.diag(K) - K0).tolist()
            row["gate_ER_diag_N64"] = [-0.01915390, 0.00466356, 0.01704591]
            row["ER_diag"] = np.diag(ER).tolist()
            # Weyl diag reconstruction per gate 2637 formula
            W_rec = ER - (Ric00 * np.eye(3) - Ric[1:, 1:]) / 2.0 \
                - Rsc * np.eye(3) / 6.0
            row["Weyl_diag_reconstructed"] = np.diag(W_rec).tolist()
            row["Weyl_diag_direct"] = np.diag(E).tolist()
            row["gate_Weyl_diag_N64"] = [-0.01914593, 0.00488574, 0.01426019]
            row["Weyl_recon_vs_direct_max"] = float(
                np.max(np.abs(W_rec - E)))
        # mismatch variants
        row["mismatch"] = mismatch_variants(np.diag(ER), np.diag(K))
        row["gate_mismatch_inv"] = GATE_MISMATCH_INV[ci]
        # gate 2640 quantities
        P = Ric[1:, 1:]
        dK = K - K0 * np.eye(3)
        cos = float(np.sum(-ER * dK) / (np.linalg.norm(ER)
                                        * np.linalg.norm(dK)))
        row["g2640"] = {
            "cosine": cos, "D_balance": float(
                np.linalg.norm(stf(P)) / (2 * np.linalg.norm(E))),
            "W_norm": float(np.linalg.norm(E)),
            "STFP_norm": float(np.linalg.norm(stf(P))),
            "gate": GATE_2640[cfg],
        }
        res["configs"][cfg] = row
    # gate 2641 negative controls at N64
    d = json.load(open(f"{RAD}/step1_n64nt9.json"))
    res["g2641"] = {}
    for evname, gate in GATE_2641.items():
        fa = d["events"][evname]["full_A7"]
        ER, E, B, Ric, Rsc, K, trER, trK = blocks(fa)
        P = Ric[1:, 1:]
        dK = K - K0 * np.eye(3)
        res["g2641"][evname] = {
            "D_balance": float(np.linalg.norm(stf(P))
                               / (2 * np.linalg.norm(E))),
            "W_norm": float(np.linalg.norm(E)),
            "STFP_norm": float(np.linalg.norm(stf(P))),
            "cosine": float(np.sum(-ER * dK) / (np.linalg.norm(ER)
                                                * np.linalg.norm(dK))),
            "gate": gate,
            "offdiag_max_ER": float(np.max(np.abs(
                ER - np.diag(np.diag(ER))))),
        }
    out = "/home/hatch/workspace/d12/lane_b/sandbox/runs/" \
          "2026-12-15-gate2638-trace-discriminator/outputs/" \
          "stage1_controls.json"
    json.dump(res, open(out, "w"), indent=1)
    # console summary
    for cfg in CONFIGS:
        r = res["configs"][cfg]
        print(f"== {cfg}: trER={r['trER']:+.16g} (d={r['d_trER']:+.2e}) "
              f"trK={r['trK']:.11f} (d={r['d_trK']:+.2e}) "
              f"Q={r['Q']:+.10f} (d={r['d_Q']:+.2e})")
        print(f"   trER-Ric00={r['trER_minus_Ric00']:+.2e}  C={r['C']:.6f} "
              f"(gate {r['gate_C']})  Kdiag maxdiff="
              f"{r['K_diag_max_abs_diff']:.2e}")
        print(f"   deltaR={r['deltaR']:.10f} (gate {r['gate_deltaR']})  "
              f"trKfrac={r['trK_frac']:.8f} (gate {r['gate_trK_frac']})  "
              f"normratio={r['normratio_dK_ER_diag']:.10f} "
              f"(gate {r['gate_normratio']})")
        print(f"   opt trO={['%.8f' % x for x in r['opt_trO_even']]} "
              f"ident={r['opt_identity_max_resid']:.2e} "
              f"sumresid={r['opt_sum_minus_2_trER_trK']:+.2e}")
        print(f"   offdiag max: {r['offdiag_max']}")
        g = r["g2640"]
        print(f"   2640: cos={g['cosine']:.13f} (gate {g['gate'][0]:.13f}) "
              f"Dbal={g['D_balance']:.13f} (gate {g['gate'][1]:.13f}) "
              f"W={g['W_norm']:.14f} (gate {g['gate'][2]:.14f}) "
              f"STFP={g['STFP_norm']:.14f} (gate {g['gate'][3]:.14f})")
        for vn, vv in r["mismatch"].items():
            for s in (+1, -1):
                v = vv[s]
                print(f"   mismatch {vn} sign {s:+d}: a={v['a']:.6f} "
                      f"rel_data={v['rel_data']:.8f} "
                      f"1/rel_data={v['inv_rel_data']:.8f} "
                      f"rel_model={v['rel_model']:.8f} "
                      f"1/rel_model={v['inv_rel_model']:.8f} "
                      f"[gate inv {r['gate_mismatch_inv']}]")
    for evname, r in res["g2641"].items():
        print(f"2641 {evname}: Dbal={r['D_balance']:.13f} "
              f"(gate {r['gate'][0]:.13f}) W={r['W_norm']:.13f} "
              f"(gate {r['gate'][1]:.13f}) STFP={r['STFP_norm']:.13f} "
              f"(gate {r['gate'][2]:.13f}) cos={r['cosine']:.13f} "
              f"(gate {r['gate'][3]:.13f}) offdiagER={r['offdiag_max_ER']:.2e}")
    r = res["configs"]["n64nt9"]
    if "opt_N64_max_abs_diff" in r:
        print(f"N64 optical vs gate prediction: max abs diff "
              f"{r['opt_N64_max_abs_diff']:.2e}; Weyl recon vs direct "
              f"{r['Weyl_recon_vs_direct_max']:.2e}")


if __name__ == "__main__":
    main()
