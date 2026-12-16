#!/usr/bin/env python3
"""Stage 1c: initial-slice (t=1.0) comparators from the archived
v15.2441 step1 outputs at events origin@1.0 (full_A7 + epsdiff).

Gate 2651/2652 (v15.2538): sampled initial W norms per grid
(.03851218598707417, .029687993900949967, .027024586498327858,
.02643887952807348), continuum J256 W norm .02637326683729633 and
diag (-.02043175, .00432670, .01610505); N64 sampled W diag
(-.02041038, .00411671, .01629367). epsdiff reconstruction
W = STF(epsdiff.ER + epsdiff.Ric_sp/2): gate's max component
discrepancies vs its independent W: 1.88e-8, 9.20e-8, 8.23e-8,
2.87e-6; full_A7 W discrepancies 7.87e-5, 4.66e-5, 3.47e-5, 3.16e-5.
Gate 2655 (v15.2539): continuum S = .0009812831775944451;
delta Ric_sp = -6S I = -.005887699065566671 (isotropic, at t=1,
background Ric_ii = 2), delta K_iso = -3S = -.0029438495327833354,
delta scalar = -18S = -.017663097196700013 (background Rsc = 6);
gate quotes archived N64 Rsc(origin@1.0) = 5.982335283991418.
Tracefree balance at t=1: STF(ER) = W - STF(P)/2, STF(K) = -W -
STF(P)/2 exactly (identity); the physical content is the size of
STF(P) at the initial slice (D_balance(t=1)).
"""
import json

import numpy as np

RAD = "/home/hatch/workspace/d12/lane_b/sandbox/runs/" \
      "2026-12-12-v152436-radar-convergence/outputs"
OUT = "/home/hatch/workspace/d12/lane_b/sandbox/runs/" \
      "2026-12-15-gate2638-trace-discriminator/outputs"
CFGS = ["n24nt25", "n32nt25", "n48nt17", "n64nt9"]
GATE_W_NORM = [0.03851218598707417, 0.029687993900949967,
               0.027024586498327858, 0.02643887952807348]
GATE_W_CONT_NORM = 0.02637326683729633
GATE_W_CONT_DIAG = np.array([-0.02043175, 0.00432670, 0.01610505])
GATE_W_N64_DIAG = np.array([-0.02041038, 0.00411671, 0.01629367])
GATE_EPS_DISC = [1.8836143891171053e-8, 9.202242881069245e-8,
                 8.231553353874044e-8, 2.8713262270781137e-6]
GATE_FULL_DISC = [7.865717433253039e-5, 4.664690511735868e-5,
                  3.4709003569322744e-5, 3.1584054233289166e-5]
S = 0.0009812831775944451


def stf(A):
    A = np.asarray(A, float)
    return A - np.trace(A) / 3.0 * np.eye(3)


def main():
    res = {"S_continuum": S, "grids": {}}
    for ci, cfg in enumerate(CFGS):
        d = json.load(open(f"{RAD}/step1_{cfg}.json"))
        ev = d["events"]["origin@1.0"]
        fa, ep = ev["full_A7"], ev["epsdiff"]
        ER = np.array(fa["ER"]); W = np.array(fa["E"])
        Ric = np.array(fa["Ric"]); Rsc = float(fa["Rsc"])
        Ric_sp = Ric[1:, 1:]
        trER = float(np.trace(ER))
        trK = (float(np.trace(Ric_sp)) + trER) / 2.0
        K = trK * np.eye(3) - Ric_sp - ER
        # epsdiff W reconstruction (gate 2652 formula)
        ER_e = np.array(ep["ER"]); Ric_e = np.array(ep["Ric"])
        W_eps = stf(ER_e + Ric_e[1:, 1:] / 2.0)
        row = dict(
            W_norm_full=float(np.linalg.norm(W)),
            gate_W_norm_sampled=GATE_W_NORM[ci],
            W_norm_epsdiff=float(np.linalg.norm(W_eps)),
            W_diag_full=np.diag(W).tolist(),
            W_diag_epsdiff=np.diag(W_eps).tolist(),
            eps_vs_full_diag_maxdiff=float(np.max(np.abs(
                np.diag(W_eps) - np.diag(W)))),
            D_balance_t1=float(np.linalg.norm(stf(Ric_sp))
                               / (2 * np.linalg.norm(W))),
            STFP_norm_t1=float(np.linalg.norm(stf(Ric_sp))),
            balance_resid_STFER_plus_STFK=float(np.linalg.norm(
                stf(ER) + stf(K))),
            STFER_minus_W_plus_STFP_half=float(np.max(np.abs(
                stf(ER) - W + stf(Ric_sp) / 2.0))),
            STFK_plus_W_plus_STFP_half=float(np.max(np.abs(
                stf(K) + W + stf(Ric_sp) / 2.0))),
            trER_t1=trER, Ric00_t1=float(Ric[0, 0]),
            dRsc=Rsc - 6.0, gate_dRsc=-18 * S,
            dRic_sp_iso=float(np.mean(np.diag(Ric_sp)) - 2.0),
            gate_dRic_sp=-6 * S,
            dK_iso=float(np.mean(np.diag(K)) - 1.0), gate_dK=-3 * S,
            Rsc=Rsc)
        if cfg == "n64nt9":
            row["W_diag_vs_gate_sampled_maxdiff"] = float(np.max(np.abs(
                np.diag(W) - GATE_W_N64_DIAG)))
            row["W_diag_vs_continuum_maxdiff"] = float(np.max(np.abs(
                np.diag(W) - GATE_W_CONT_DIAG)))
            row["gate_Rsc_N64"] = 5.982335283991418
        res["grids"][cfg] = row
    json.dump(res, open(f"{OUT}/stage1c_initial.json", "w"), indent=1)
    for cfg in CFGS:
        r = res["grids"][cfg]
        print(f"== {cfg} t=1.0: ||W|| full={r['W_norm_full']:.11f} "
              f"(gate sampled {r['gate_W_norm_sampled']:.11f}) "
              f"epsdiff={r['W_norm_epsdiff']:.11f}")
        print(f"   W diag full {['%.8f' % x for x in r['W_diag_full']]} "
              f"eps {['%.8f' % x for x in r['W_diag_epsdiff']]} "
              f"maxdiff={r['eps_vs_full_diag_maxdiff']:.2e}")
        print(f"   D_bal(t=1)={r['D_balance_t1']:.6f} "
              f"||STF(P)||={r['STFP_norm_t1']:.6f} "
              f"balance resid={r['balance_resid_STFER_plus_STFK']:.2e} "
              f"ident1={r['STFER_minus_W_plus_STFP_half']:.2e} "
              f"ident2={r['STFK_plus_W_plus_STFP_half']:.2e}")
        print(f"   trER={r['trER_t1']:+.3e} Ric00={r['Ric00_t1']:+.3e} "
              f"dRsc={r['dRsc']:+.9f} (gate {r['gate_dRsc']:+.9f}) "
              f"dRic_iso={r['dRic_sp_iso']:+.9f} (gate {r['gate_dRic_sp']:+.9f}) "
              f"dK_iso={r['dK_iso']:+.9f} (gate {r['gate_dK']:+.9f})")


if __name__ == "__main__":
    main()
