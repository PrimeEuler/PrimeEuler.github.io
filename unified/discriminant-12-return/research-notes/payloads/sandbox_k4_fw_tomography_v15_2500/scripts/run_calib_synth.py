#!/usr/bin/env python3
"""Calibration of MY extraction + transport chain on the gate-2581
synthetic controls (independent of Gravity's cone2579.py numbers,
which were reproduced verbatim in control_cone2579.log).
Targets at D=.12, beta=.02 (from the entry):
 Weyl err 7.397954e-05, flux err 4.58430648e-05,
 electric magnitude 3.69468815e-04 (response/area norms)."""
import json
import numpy as np
from scipy.spatial.transform import Rotation
import fw
from extract import SyntheticProvider, SyntheticPath, extract_M, EPS

Z = np.zeros((3, 3))
MB = np.array([[.04, .07, -.03], [.07, -.02, .05], [-.03, .05, -.02]])
MR = .5 * np.einsum('ikj,j->ik', EPS, np.array([.06, -.08, .1]))
EE = np.diag([.1, -.06, -.04])
CONTROLS = [("Weyl", MB, Z), ("flux", MR, Z), ("electric", Z, EE)]
out = {}

# 1) extraction at origin, T = I
ext = {}
for name, M, E in CONTROLS:
    prov = SyntheticProvider(M, E)
    g, dg, ddg = prov.metric_full(0.0, np.zeros(3))
    r = extract_M(g, dg, ddg, np.eye(4))
    ext[name] = dict(
        M_err=float(np.max(np.abs(r["M"] - M))),
        B_err=float(np.max(np.abs(r["B"] - (MB if name == "Weyl"
                                            else Z)))),
        Ric0=list(r["Ric0"]),
        Ric0_target=([0, 0, 0] if name != "flux" else [.06, -.08, .1]),
        identity_resid=r["identity_resid"],
        M_trace=r["M_trace"], B_trace=r["B_trace"])
    print(name, "extract:", json.dumps(ext[name]), flush=True)
out["extraction"] = ext

# 2) transport at D=.12, beta=.02 through fw.transport_coordinate
D, beta = 0.12, 0.02
C_area = 0.7214667686833727
area = 2 * beta * D ** 2 * C_area / (3 * np.pi)


def rel_of(M, E):
    prov = SyntheticProvider(M, E)
    Rs = {}
    for sg in (1, -1):
        r = fw.transport_coordinate(prov, SyntheticPath(beta, sg, D),
                                    rtol=3e-12, atol=3e-14)
        Rs[sg] = r["R"]
    return Rs[-1].T @ Rs[1]


rel_flat = rel_of(Z, Z)
tr = {}
for name, M, E in CONTROLS:
    rel = rel_of(M, E)
    rv = Rotation.from_matrix(rel_flat.T @ rel).as_rotvec()
    resp = rv / area
    tr[name] = dict(response_over_area=list(resp),
                    err_vs_Mcol1=float(np.linalg.norm(resp - M[:, 1])),
                    norm=float(np.linalg.norm(resp)))
    print(name, "transport:", json.dumps(tr[name]), flush=True)
out["transport_D012_b002"] = tr
json.dump(out, open("outputs_calib_synth.json", "w"), indent=1)
ok = (all(ext[n]["M_err"] < 1e-10 for n, _, _ in CONTROLS)
      and abs(tr["Weyl"]["err_vs_Mcol1"] - 7.397954e-05) < 5e-6
      and abs(tr["flux"]["err_vs_Mcol1"] - 4.58430648e-05) < 5e-6
      and abs(tr["electric"]["norm"] - 3.69468815e-04) < 2e-5)
print("CALIB_SYNTH", "PASS" if ok else "CHECK")
