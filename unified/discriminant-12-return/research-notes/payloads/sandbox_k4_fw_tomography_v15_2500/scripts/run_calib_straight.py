#!/usr/bin/env python3
"""My-chain calibration for gate-2583 straight excursions on the
synthetic metric (nondiagonal E), D=.06, beta=.02, three axes.
Targets (entry 2585): parity/electric null exact; Weyl-only matrix
error 3.86590621e-5; flux-only 3.00052514e-5; combined recovered
B/flux near the printed values; Richardson (.04/.02) combined
3.4295336652970875e-8 at D=.06."""
import json
import numpy as np
from scipy.spatial.transform import Rotation
import fw
from extract import SyntheticProvider, SyntheticStraightPath, EPS

Z = np.zeros((3, 3))
MB = np.array([[.04, .07, -.03], [.07, -.02, .05], [-.03, .05, -.02]])
F = np.array([.06, -.08, .1])
MR = .5 * np.einsum('ikj,j->ik', EPS, F)
END = np.array([[.1, .03, -.02], [.03, -.06, .04], [-.02, .04, -.04]])
D = 0.06


def rel_of(M, E, beta, axis):
    prov = SyntheticProvider(M, E)
    Rs = {}
    for sg in (1, -1):
        r = fw.transport_coordinate(
            prov, SyntheticStraightPath(beta, sg, D, axis),
            rtol=3e-12, atol=3e-14)
        Rs[sg] = r["R"]
    return Rs[-1].T @ Rs[1]


def estimate(M, E, beta):
    A = beta * D ** 2 / np.pi
    Mest = np.zeros((3, 3))
    for axis in range(3):
        rel = rel_of(M, E, beta, axis)
        rel0 = rel_of(Z, Z, beta, axis)
        rv = Rotation.from_matrix(rel0.T @ rel).as_rotvec()
        Mest[:, axis] = rv / A
    return Mest


def decompose(Mest):
    B = 0.5 * (Mest + Mest.T)
    Ric0 = np.einsum('ik,ikj->j', Mest, EPS)
    return B, Ric0


out = {}
for name, M, E in [("Weyl", MB, Z), ("flux", MR, Z),
                   ("electric", Z, END), ("combined", MB + MR, END)]:
    Mest = estimate(M, E, 0.02)
    B, Ric0 = decompose(Mest)
    out[name] = dict(
        M_est=Mest.tolist(),
        matrix_err=float(np.linalg.norm(Mest - M)),
        B=B.tolist(), B_err=float(np.linalg.norm(B - (MB if name
                                                      in ("Weyl",
                                                          "combined")
                                                      else Z))),
        flux=list(Ric0),
        flux_err=float(np.linalg.norm(Ric0 - (F if name in ("flux",
                                                            "combined")
                                              else np.zeros(3)))))
    print(name, json.dumps({k: out[name][k] for k in
                            ("matrix_err", "B_err", "flux_err")}),
          flush=True)
# parity null: electric-only rel per axis should be identity
par = {}
for axis in range(3):
    rel = rel_of(Z, END, 0.02, axis)
    par[f"axis{axis}"] = float(np.degrees(np.arccos(np.clip(
        (np.trace(rel) - 1) / 2, -1, 1))))
out["electric_rel_angle_deg"] = par
# Richardson on combined, beta .04/.02
M04 = estimate(MB + MR, END, 0.04)
M02 = estimate(MB + MR, END, 0.02)
Mrich = (4 * M02 - M04) / 3
out["richardson_combined_err"] = float(np.linalg.norm(
    Mrich - (MB + MR)))
print("richardson combined err", out["richardson_combined_err"])
print("electric rel angles", par)
json.dump(out, open("outputs_calib_straight.json", "w"), indent=1)
ok = (out["Weyl"]["matrix_err"] < 6e-5 and out["flux"]["matrix_err"]
      < 6e-5 and max(par.values()) < 1e-7
      and out["richardson_combined_err"] < 1e-6)
print("CALIB_STRAIGHT", "PASS" if ok else "CHECK")
