#!/usr/bin/env python3
"""Stage 1d: signed quarter vector Qhat_k = -(Ric_aa - Ric_bb)/12
(cyclic screens) from archived local extractions, vs the gate-2648
source-only continuum comparator Qhat_EM = (-S, +S, 0),
S = Bz^2/(12 a^4), Bz the gate-2645 polynomial, a = t/sqrt(3).
Sources: v152436 step1 (origin@1.0, origin@1.02, all grids) and
v152426 g2534 (origin at 1.0/1.02/1.04/1.06, n24/n32/n48nt17).
Gate 2649 references: N64 t=1 Qhat (-7.75111400e-5, +2.20257499e-5,
+5.54853901e-5); N64 t=1.02 (-.000501316488, +.000465614755,
+.0000357017325), Euclidean discrepancy to continuum
5.92656524524502e-5 (relative .09206780796483316); N48 errors at
1.02/1.04/1.06 .0006733214617573248, .000515267755004193,
.0003420139522895444. Gate 2647: N48 W norms at 1.04/1.06
.022000892382156318/.020458234427547878, D .4130615478842127/
.8035641863830757.
"""
import json
from math import log, sqrt

import numpy as np

R436 = "/home/hatch/workspace/d12/lane_b/sandbox/runs/" \
       "2026-12-12-v152436-radar-convergence/outputs"
R426 = "/home/hatch/workspace/d12/lane_b/sandbox/runs/" \
       "2026-12-12-v152426-curvature-handoff/outputs"
OUT = "/home/hatch/workspace/d12/lane_b/sandbox/runs/" \
      "2026-12-15-gate2638-trace-discriminator/outputs"
COEF = [(-3 / 4, 1), (93 / 40, 3), (-3747 / 1600, 5), (11733 / 11200, 7),
        (-741 / 2800, 9), (2201 / 61600, 11), (-739 / 320320, 13),
        (31 / 320320, 15), (-1 / 544544, 17)]


def S_cont(t):
    xi = sqrt(3.0) * log(t)
    Bz = sum(c * xi ** p for c, p in COEF)
    a = t / sqrt(3.0)
    return Bz ** 2 / (12 * a ** 4)


def qhat(Ric):
    P = np.array(Ric)[1:, 1:]
    return [float(-(P[(k + 1) % 3, (k + 1) % 3]
                    - P[(k + 2) % 3, (k + 2) % 3]) / 12)
            for k in range(3)]


def stf(A):
    A = np.asarray(A, float)
    return A - np.trace(A) / 3.0 * np.eye(3)


def main():
    res = {"S_continuum": {str(t): S_cont(t)
                           for t in (1.0, 1.02, 1.04, 1.06)},
           "gate_S": {"1.02": 0.0004551769577981026,
                      "1.04": 0.0016171320540644182,
                      "1.06": 0.003194299643579361},
           "series": {}}
    for cfg in ("n24nt25", "n32nt25", "n48nt17", "n64nt9"):
        d = json.load(open(f"{R436}/step1_{cfg}.json"))
        res["series"][cfg] = {}
        for tt in ("1.0", "1.02"):
            fa = d["events"][f"origin@{tt}"]["full_A7"]
            q = qhat(fa["Ric"])
            t = float(tt)
            em = np.array([-S_cont(t), S_cont(t), 0.0])
            res["series"][cfg][tt] = dict(
                Qhat=q, Qhat_EM=em.tolist(),
                euclid_err=float(np.linalg.norm(np.array(q) - em)),
                rel_err=float(np.linalg.norm(np.array(q) - em)
                              / np.linalg.norm(em)) if t > 1 else None)
    for cfg in ("n24", "n32", "n48nt17"):
        d = json.load(open(f"{R426}/g2534_{cfg}.json"))
        key = {"n24": "n24nt25", "n32": "n32nt25"}.get(cfg, cfg)
        for tt in ("1.0", "1.02", "1.04", "1.06"):
            fa = d["events"]["origin"][tt]["full_A7"]
            q = qhat(fa["Ric_tet"])
            t = float(tt)
            em = np.array([-S_cont(t), S_cont(t), 0.0])
            W = np.array(fa["E"]); P = np.array(fa["Ric_tet"])[1:, 1:]
            res["series"][key][tt] = dict(
                Qhat=q, Qhat_EM=em.tolist(),
                euclid_err=float(np.linalg.norm(np.array(q) - em)),
                rel_err=float(np.linalg.norm(np.array(q) - em)
                              / np.linalg.norm(em)) if t > 1 else None,
                W_norm=float(np.linalg.norm(W)),
                D_balance=float(np.linalg.norm(stf(P))
                                / (2 * np.linalg.norm(W))))
    json.dump(res, open(f"{OUT}/stage1d_qhat.json", "w"), indent=1)
    print("S continuum:", res["S_continuum"], "gate:", res["gate_S"])
    for cfg, ss in res["series"].items():
        for tt, r in sorted(ss.items()):
            print(f"{cfg} t={tt}: Qhat={['%+.6e' % x for x in r['Qhat']]} "
                  f"err={r['euclid_err']:.6e} rel={r['rel_err']}")


if __name__ == "__main__":
    main()
