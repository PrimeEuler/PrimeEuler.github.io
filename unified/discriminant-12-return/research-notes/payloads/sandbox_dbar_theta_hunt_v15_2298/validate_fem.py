"""Stage S2 (corrected): FEM validation. fem.assemble now uses longdouble
rho (the float64 second difference of G2 cancels catastrophically for
h <~ 1.25e-4 -- that, plus dropping the O(a) aperture term with Kim's
anomalously large d_1 = +3.38227, explained the first pass's failures;
lambda_1(a=0.35) was already correct in pass 1).

Targets:
 - mu_1 via two-point aperture fit lambda_1(a) = log(1/a) + b_1 + d_1 a,
   mu_1 = b_1 + log(2pi) + gamma.  Kim: mu_1 = 0.2347, d_1 = +3.38227.
 - R1 law at a=0.1, k=6..12: lambda_k = log(1/a) + log(k-1/2) - 2 log 2 + O(a)
   (d_k ~ 1e-5 for k>=8 per Kim, so ~1e-3 agreement expected).
 - lambda_1(0.35) ~ 1.198e-3 (VIDRAFT gauge / Kim R7 threshold crossing).
"""
import numpy as np
from scipy.linalg import eigh
import fem

GAMMA = 0.5772156649015328606

def lam(a, N, k=1):
    Q, M, _ = fem.assemble(a, N)
    return eigh(Q, M, eigvals_only=True, subset_by_index=[0, k - 1])

print("== aperture fit for mu_1, d_1 (N=1200) ==", flush=True)
l05 = lam(0.05, 1200)[0]
l10 = lam(0.10, 1200)[0]
d1 = ((l05 - np.log(20)) - (l10 - np.log(10))) / (0.05 - 0.10)
b1 = (l10 - np.log(10)) - d1 * 0.10
mu1 = b1 + np.log(2 * np.pi) + GAMMA
print(f"  lambda_1(0.05) = {l05:.6f}, lambda_1(0.10) = {l10:.6f}", flush=True)
print(f"  fit: b_1 = {b1:.5f}, d_1 = {d1:.5f} (Kim d_1 = 3.38227)", flush=True)
print(f"  mu_1 = {mu1:.5f}   (Kim 0.2347)", flush=True)

print("\n== R1 law at a=0.1 (N=1600) ==", flush=True)
lk = lam(0.1, 1600, 12)
for k in range(6, 13):
    pred = np.log(10) + np.log(k - 0.5) - 2 * np.log(2)
    print(f"  k={k}: FEM {lk[k-1]:.6f}  R1 {pred:.6f}  diff {lk[k-1]-pred:+.2e}", flush=True)

print("\n== lambda_1(0.35) (N=2000) ==", flush=True)
print(f"  {lam(0.35, 2000)[0]:.6e}   (gauge/Kim ~1.198e-3)", flush=True)

print("\n== refinement stability of lambda_1(0.1): N=800,1600,3200 ==", flush=True)
for N in [800, 1600, 3200]:
    print(f"  N={N}: {lam(0.1, N)[0]:.6f}", flush=True)
