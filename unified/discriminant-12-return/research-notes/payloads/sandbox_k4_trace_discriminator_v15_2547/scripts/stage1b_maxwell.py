#!/usr/bin/env python3
"""Stage 1b: v15.2533 (gates 2643-2645) comparator checks from archived
files alone.
(a) gate 2643: from g2538_n24/n32 (solid closure payload): STF
    diagonal closure ||STF(diag(dG - dT_solid - dT_maxwell))|| and
    solid/Maxwell STF diagonal norm ratios.
(b) gate 2644: STF(diag) norms of the archived step1 epsdiff Ricci
    spatial block at N48/N64 vs the gate's quoted .00800774651613309 /
    .004610438240322229, and the retained-Maxwell sequence vs the full
    STF(P) norms from stage 1.
(c) gate 2645: continuum Maxwell polynomial B_z(xi), xi = sqrt(3)
    ln(1.02); stress STF norm sqrt(2/3) a^-4 B_z^2 vs gate's
    .004459805157110815; Maxwell-only D per grid = that norm /
    (2 ||W||_grid) vs observed D_balance per grid.
"""
import json
from math import log, sqrt

import numpy as np

RUN = "/home/hatch/workspace/d12/lane_b/sandbox/runs"
SOLID = RUN + "/2026-12-12-v152431-solid-closure/outputs"
RAD = RUN + "/2026-12-12-v152436-radar-convergence/outputs"
OUT = RUN + "/2026-12-15-gate2638-trace-discriminator/outputs"
T = 1.02


def stf(A):
    A = np.asarray(A, float)
    return A - np.trace(A) / 3.0 * np.eye(3)


def main():
    res = {}
    # (a) gate 2643 archived source split
    res["g2643"] = {}
    for cfg, gate_ratio, gate_close in (
            ("n24", 0.0005451021975451196, 1.1096246959237153e-8),
            ("n32", 0.0008153432064520016, 2.602589910135175e-9)):
        d = json.load(open(f"{SOLID}/g2538_{cfg}.json"))
        ev = d["events"]["origin"]["1.02"]
        dG = np.array(ev["dG_tet_bg"]); dS = np.array(ev["dT_solid_tet_bg"])
        dM = np.array(ev["dT_maxwell_tet_bg"])
        sG = stf(np.diag(np.diag(dG[1:, 1:])))
        sS = stf(np.diag(np.diag(dS[1:, 1:])))
        sM = stf(np.diag(np.diag(dM[1:, 1:])))
        resid = dG[1:, 1:] - dS[1:, 1:] - dM[1:, 1:]
        close = float(np.linalg.norm(stf(np.diag(np.diag(resid)))))
        ratio = float(np.linalg.norm(sS) / np.linalg.norm(sM))
        res["g2643"][cfg] = dict(
            closure_STF_diag_norm=close, gate_closure=gate_close,
            solid_over_maxwell_STFdiag=ratio, gate_ratio=gate_ratio,
            maxwell_STFdiag_norm=float(np.linalg.norm(sM)),
            solid_STFdiag_norm=float(np.linalg.norm(sS)))
    # (b) epsdiff STF diag norms + retained-Maxwell comparison
    stage1 = json.load(open(f"{OUT}/stage1_controls.json"))
    retained = {"n24nt25": 0.06913540507993635, "n32nt25": 0.0362271638025915,
                "n48nt17": 0.008009535938033939, "n64nt9": 0.004611133058975333}
    res["g2644"] = {}
    for cfg in ("n48nt17", "n64nt9"):
        d = json.load(open(f"{RAD}/step1_{cfg}.json"))
        Ric_e = np.array(d["events"]["origin@1.02"]["epsdiff"]["Ric"])
        val = float(np.linalg.norm(stf(np.diag(np.diag(Ric_e[1:, 1:])))))
        res["g2644"][cfg] = dict(epsdiff_Ric_STFdiag_norm=val)
    res["g2644"]["gate_epsdiff"] = {"n48nt17": 0.00800774651613309,
                                    "n64nt9": 0.004610438240322229}
    res["retained_vs_full_STFP"] = {}
    for cfg, ret in retained.items():
        full = stage1["configs"][cfg]["g2640"]["STFP_norm"]
        res["retained_vs_full_STFP"][cfg] = dict(
            retained_maxwell_STFdiag=ret, full_STFP_norm=full,
            ratio_full_over_retained=full / ret)
    # (c) gate 2645 continuum Maxwell
    xi = sqrt(3.0) * log(T)
    coef = [(-3 / 4, 1), (93 / 40, 3), (-3747 / 1600, 5), (11733 / 11200, 7),
            (-741 / 2800, 9), (2201 / 61600, 11), (-739 / 320320, 13),
            (31 / 320320, 15), (-1 / 544544, 17)]
    Bz = sum(c * xi ** p for c, p in coef)
    a = T / sqrt(3.0)
    norm = sqrt(2.0 / 3.0) * a ** -4 * Bz ** 2
    res["g2645"] = dict(xi=xi, Bz=Bz, gate_Bz=-0.025630663344560007,
                        STF_norm=norm, gate_STF_norm=0.004459805157110815,
                        a=a, STF_diag=(a ** -4 * Bz ** 2
                                        * np.array([1., 1., -2.]) / 3).tolist())
    res["maxwell_only_D"] = {}
    for cfg in ("n24nt25", "n32nt25", "n48nt17", "n64nt9"):
        W = stage1["configs"][cfg]["g2640"]["W_norm"]
        Db = stage1["configs"][cfg]["g2640"]["D_balance"]
        res["maxwell_only_D"][cfg] = dict(
            D_maxwell_only=norm / (2 * W), D_observed=Db)
    res["g2645"]["gate_D_maxwell_only_N64"] = 0.09151018986472384
    json.dump(res, open(f"{OUT}/stage1b_maxwell.json", "w"), indent=1)
    for k, v in res.items():
        print(k, json.dumps(v, default=float)[:600], "\n")


if __name__ == "__main__":
    main()
