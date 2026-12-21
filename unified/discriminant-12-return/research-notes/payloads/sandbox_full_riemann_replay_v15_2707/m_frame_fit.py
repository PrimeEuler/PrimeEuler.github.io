"""M frame-term fit on production modes at t=1.06 (N=48):
Delta M = M_mine - M_ADM tested against the predicted adapted-frame
structures (psi, h_s, Bv sectors)."""
import sys
import numpy as np

sys.path.insert(0, '.')
from full_riemann import Modes, Source, SQ3
from run_reconstruction import build_t
from test_jets3 import adm_blocks

eps = np.zeros((3, 3, 3))
for i in range(3):
    for j in range(3):
        for k in range(3):
            eps[i, j, k] = ((i - j) * (j - k) * (k - i)) / 2.0

t = 1.06
modes = Modes(48)
src = Source(modes)
R = build_t(modes, src, t, 8)
ch = R['ch']
rng = np.random.default_rng(1234)
idxs = rng.choice(R['Q'].shape[0], size=400, replace=False)
worst_raw = 0.0
worst_fit = 0.0
for ix in idxs:
    q = R['Q'][ix]
    Ea, Ha, Ma = adm_blocks(R['phi_j'][ix], R['psi_j'][ix],
                            R['Bv_j'][ix], R['h_j'][ix], q, t)
    dM = ch['M'][ix] - Ma
    iq = 1j * q
    psi = R['psi_j'][ix][0]
    hs = R['h_j'][ix][1]
    Bv = R['Bv_j'][ix][0]
    S1 = np.einsum('jkl,k,il->ij', eps, iq, np.eye(3)) * psi
    S2 = np.einsum('jkl,k,il->ij', eps, iq, hs)
    DBv = np.outer(iq, Bv) + np.outer(Bv, iq)
    S3 = np.einsum('jkl,k,il->ij', eps, iq, DBv)
    pred = (2 * SQ3 / t ** 2) * S1 + (SQ3 / t ** 2) * S2 \
        + (3.0 / t ** 2) * S3 / 3.0
    # note: S3 already carries one iq from DBv; structures as fitted
    worst_raw = max(worst_raw, float(np.max(np.abs(dM))))
    worst_fit = max(worst_fit, float(np.max(np.abs(dM - pred))))
print(f"400 modes: max |M_mine - M_ADM| raw = {worst_raw:.3e}")
print(f"           after predicted frame terms = {worst_fit:.3e}")
# also fit the three coefficients freely
Arows = []
yrows = []
for ix in idxs:
    q = R['Q'][ix]
    Ea, Ha, Ma = adm_blocks(R['phi_j'][ix], R['psi_j'][ix],
                            R['Bv_j'][ix], R['h_j'][ix], q, t)
    dM = ch['M'][ix] - Ma
    iq = 1j * q
    psi = R['psi_j'][ix][0]
    hs = R['h_j'][ix][1]
    Bv = R['Bv_j'][ix][0]
    S1 = np.einsum('jkl,k,il->ij', eps, iq, np.eye(3)) * psi
    S2 = np.einsum('jkl,k,il->ij', eps, iq, hs)
    DBv = np.outer(iq, Bv) + np.outer(Bv, iq)
    S3 = np.einsum('jkl,k,il->ij', eps, iq, DBv)
    Arows.append(np.stack([S1.ravel(), S2.ravel(), S3.ravel()], axis=1))
    yrows.append(dM.ravel())
A = np.concatenate(Arows)
y = np.concatenate(yrows)
coef, *_ = np.linalg.lstsq(A, y, rcond=None)
print("free coefficients (x/t^2 units absorbed):", coef,
      " predicted: 2sqrt3=%.4f, sqrt3=%.4f, 1.0 (S3 as built)"
      % (2 * SQ3, SQ3))
print("free-fit residual max:",
      float(np.max(np.abs(y - A @ coef))))
