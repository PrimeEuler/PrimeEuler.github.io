#!/usr/bin/env python3
"""Stage 2 analysis: validate the fresh archive.
- A=0.1 origin scalars vs stage-1 archived values (must agree).
- A=0 background vs analytic coasting FLRW: ER=0, K=I/t^2, M=0,
  E=B=0, Ric00=0, Ric_ii=2/t^2, Rsc=6/t^2, trO=2/t^2 per axis.
- Identity residuals (K direct vs identity, M gate-2580 identity,
  Bianchi/Weyl/opt) at ALL events incl. generic (where M != 0).
"""
import json

import numpy as np

OUT = "/home/hatch/workspace/d12/lane_b/sandbox/runs/" \
      "2026-12-15-gate2638-trace-discriminator/outputs"
T = 1.02
K0 = 1.0 / T ** 2
CFGS = ["n24nt25", "n32nt25", "n48nt17", "n64nt9"]


def main():
    s1 = json.load(open(f"{OUT}/stage1_controls.json"))
    res = {}
    for cfg in CFGS:
        fa = json.load(open(f"{OUT}/archive_{cfg}_A01.json"))
        fb = json.load(open(f"{OUT}/archive_{cfg}_A00.json"))
        row = {"field": {}, "background": {}}
        ev = fa["events"]["origin"]
        sc, g1 = ev["scalars"], s1["configs"][cfg]
        row["field"]["origin_vs_stage1"] = dict(
            d_trER=sc["trER"] - g1["trER"], d_trK=sc["trK"] - g1["trK"],
            d_Q=sc["Q"] - g1["Q"],
            d_D_balance=sc["D_balance"] - g1["g2640"]["D_balance"],
            d_W_norm=sc["W_norm"] - g1["g2640"]["W_norm"],
            d_STFP=sc["STFP_norm"] - g1["g2640"]["STFP_norm"],
            parent_source_mean=fa["parent_row"]["source_mean"])
        row["field"]["checks_all_events"] = {
            en: evv["checks"] for en, evv in fa["events"].items()}
        row["field"]["M_norms"] = {
            en: float(np.linalg.norm(np.array(evv["M"])))
            for en, evv in fa["events"].items()}
        row["field"]["scalars_all_events"] = {
            en: {k: evv["scalars"][k] for k in
                 ("trER", "trK", "Q", "D_balance", "W_norm", "STFP_norm",
                  "cosine_minusER_dK")}
            for en, evv in fa["events"].items()}
        # background checks at origin
        bv = fb["events"]["origin"]
        K = np.array(bv["K"]); ER = np.array(bv["ER"])
        M = np.array(bv["M"]); E = np.array(bv["E"]); B = np.array(bv["B"])
        Ric = np.array(bv["Ric"])
        row["background"]["origin"] = dict(
            ER_max=float(np.max(np.abs(ER))),
            K_minus_I_over_t2_max=float(np.max(np.abs(K - K0 * np.eye(3)))),
            M_max=float(np.max(np.abs(M))),
            E_max=float(np.max(np.abs(E))), B_max=float(np.max(np.abs(B))),
            Ric00=float(Ric[0, 0]), Ric_ii=np.diag(Ric)[1:].tolist(),
            Ric_ii_expected=2 * K0, Rsc=bv["Rsc"], Rsc_expected=6 * K0,
            opt_trO_even=bv["scalars"]["opt_trO_even"],
            opt_expected=2 * K0,
            parent_source_mean=fb["parent_row"]["source_mean"])
        row["background"]["checks_all_events"] = {
            en: evv["checks"] for en, evv in fb["events"].items()}
        res[cfg] = row
    json.dump(res, open(f"{OUT}/stage2_analysis.json", "w"), indent=1)
    for cfg in CFGS:
        r = res[cfg]
        f = r["field"]["origin_vs_stage1"]
        print(f"== {cfg} field origin vs stage1: d_trER={f['d_trER']:+.2e} "
              f"d_trK={f['d_trK']:+.2e} d_Q={f['d_Q']:+.2e} "
              f"d_Dbal={f['d_D_balance']:+.2e}")
        for en, chk in r["field"]["checks_all_events"].items():
            print(f"   {en}: K_id={chk['K_direct_minus_identity']:.2e} "
                  f"M_id={chk['M_identity_resid']:.2e} "
                  f"bianchi={chk['algebraic_bianchi']:.2e} "
                  f"weyl_tr={chk['weyl_trace']:.2e} "
                  f"opt={chk['opt_identity_max']:.2e} "
                  f"Mnorm={r['field']['M_norms'][en]:.4f}")
        b = r["background"]["origin"]
        print(f"   bg origin: ERmax={b['ER_max']:.2e} "
              f"K-I/t2={b['K_minus_I_over_t2_max']:.2e} "
              f"Mmax={b['M_max']:.2e} Emax={b['E_max']:.2e} "
              f"Ric00={b['Ric00']:.2e} Ric_ii={['%.9f' % x for x in b['Ric_ii']]} "
              f"(exp {b['Ric_ii_expected']:.9f}) Rsc={b['Rsc']:.9f} "
              f"(exp {b['Rsc_expected']:.9f}) src={b['parent_source_mean']}")


if __name__ == "__main__":
    main()
