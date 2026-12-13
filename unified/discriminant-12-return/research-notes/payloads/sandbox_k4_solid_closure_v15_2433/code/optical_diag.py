#!/usr/bin/env python3
"""Gate 2537 optical trace/flux diagnostic from the Gate 2538 stored
tetrad Einstein tensor (background tetrad, N24): for each spatial
direction n, A(n) = Ric_00 + Ric_nn = G_00 + G_nn (the trace terms
cancel identically) and J(n) = Ric_0n = G_0n; compared against
kappa*(T_00 + T_nn) and kappa*T_0n with T = T_solid + T_Maxwell,
kappa = 1, background included on both sides."""
import json
import numpy as np

d = json.load(open("../outputs/g2538_n24.json"))
out = {}
for pt in ("origin", "generic"):
    for ts in ("1.0", "1.06"):
        e = d["events"][pt][ts]
        t = float(ts)
        dG = np.array(e["dG_tet_bg"])
        dT = np.array(e["dT_solid_tet_bg"]) + np.array(e["dT_maxwell_tet_bg"])
        Gbg = np.diag([3., -1, -1, -1]) / t ** 2
        G = Gbg + dG
        T = Gbg + dT
        rec = {}
        for a, nm in enumerate("xyz"):
            rec[nm] = dict(A=float(G[0, 0] + G[a + 1, a + 1]),
                           A_minus_kappaT=float(G[0, 0] + G[a + 1, a + 1]
                                                - T[0, 0] - T[a + 1, a + 1]),
                           J=float(G[0, a + 1]),
                           J_minus_kappaT=float(G[0, a + 1] - T[0, a + 1]))
        out[f"{pt}@{ts}"] = rec
json.dump(out, open("../outputs/g2540_optical_diag.json", "w"), indent=1)
print(json.dumps(out, indent=1))
