"""Validate tetrad transformation conventions for M extraction.
Uses extract.SyntheticProvider at x != 0 with random orthonormal
tetrads; checks (a) gate-2580 identity M = B^T + eps Ric0/2,
(b) rotation covariance M -> R^T M R under spatial tetrad rotation,
for extract_M as-is vs a columns-as-vectors transform."""
import sys
import numpy as np
sys.path.insert(0, "/home/hatch/workspace/d12/lane_b/sandbox/runs/fw_k4_v2493")
sys.path.insert(0, "/home/hatch/workspace/d12/lane_b/sandbox/runs/2026-12-12-v152431-solid-closure/work")
from extract import extract_M, SyntheticProvider, EPS
from curv import curvature

rng = np.random.default_rng(7)
Mtrue = rng.normal(size=(3, 3)); Etrue = rng.normal(size=(3, 3)); Etrue = Etrue + Etrue.T
prov = SyntheticProvider(Mtrue, Etrue)
x = np.array([0.31, -0.22, 0.17])
g, dg, ddg = prov.metric_full(0.0, x)
ginv = np.linalg.inv(g)

def random_tetrad(g, ginv):
    # random timelike U near coordinate time axis, then Gram-Schmidt
    U = np.array([1.0, 0.23, -0.11, 0.07]); U = U / np.sqrt(-U @ g @ U)
    cols = [U]
    for i in range(3):
        v = np.eye(4)[i + 1].copy()
        for c in cols:
            v = v - (v @ g @ c) * c * (-1.0 if c is U else 1.0) * (1.0 if c is U else 1.0)
            # careful: subtract projection with sign g(c,c)
        # redo cleanly below
        cols.append(v)
    # clean Gram-Schmidt
    cols = [U]
    basis = [np.eye(4)[i] for i in range(1, 4)]
    for b in basis:
        v = b.copy()
        for c in cols:
            v = v - (v @ g @ c) / (c @ g @ c) * c
        v = v / np.sqrt(v @ g @ v)
        cols.append(v)
    return np.column_stack(cols)

def extract_M_correct(g, dg, ddg, T):
    cur = curvature(g, dg, ddg)
    Rlow, Ric, C = cur["Rlow"], cur["Ric"], cur["C"]
    Rt = np.einsum('ma,nb,rc,sd,mnrs->abcd', T, T, T, T, Rlow)
    Ct = np.einsum('ma,nb,rc,sd,mnrs->abcd', T, T, T, T, C)
    Rict = T.T @ Ric @ T
    M = np.zeros((3, 3)); B = np.zeros((3, 3))
    for k in range(3):
        M[:, k] = -0.5 * np.einsum('iab,ab->i', EPS, Rt[1:, 1:, 0, k + 1])
        B[k, :] = 0.5 * np.einsum('iab,ab->i', EPS, Ct[k + 1, 0, 1:, 1:])
    Ric0 = Rict[0, 1:]
    ident = B.T + 0.5 * np.einsum('ikj,j->ik', EPS, Ric0)
    return dict(M=M, B=B, Ric0=Ric0, identity_resid=float(np.max(np.abs(M - ident))))

T = random_tetrad(g, ginv)
print("orthonormality err:", np.max(np.abs(T.T @ g @ T - np.diag([-1., 1, 1, 1]))))
r_old = extract_M(g, dg, ddg, T)
r_new = extract_M_correct(g, dg, ddg, T)
print("extract_M (as-is)  identity resid:", r_old["identity_resid"])
print("extract_M_correct  identity resid:", r_new["identity_resid"])
print("M difference old-vs-correct:", np.max(np.abs(r_old["M"] - r_new["M"])))
# rotation covariance: rotate spatial legs by R
th = 0.37; R = np.array([[np.cos(th), -np.sin(th), 0], [np.sin(th), np.cos(th), 0], [0, 0, 1.0]])
D = np.diag([1.0, 1, 1, 1]); D[1:, 1:] = R
for name, fn in [("as-is", extract_M), ("correct", extract_M_correct)]:
    rr = fn(g, dg, ddg, T @ D)
    pred = R.T @ (r_old if name == "as-is" else r_new)["M"] @ R
    print(f"{name}: rotation covariance err:", np.max(np.abs(rr["M"] - pred)),
          "| Ric0 cov err:", np.max(np.abs(rr["Ric0"] - R.T @ (r_old if name=='as-is' else r_new)["Ric0"])))
