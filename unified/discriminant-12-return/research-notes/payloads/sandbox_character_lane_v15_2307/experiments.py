"""Run 3 operator experiments (character lane chi_12), corrected assembly.

All operator numbers use fem_gen (Run 1's validated P1 assembly,
D^T R D / h^2, consistent mass; gate: check_fem_gen.py reproduces
Run 1's zeta values exactly). The earlier fem_chi.py Toeplitz/lumped
assembly does not discretize A_a and is not used here.

A. Archimedean offset law: mu_1 aperture fits (Run 1 protocol: two-point
   fit lambda_1(a) = log(1/a) + b_1 + d_1 a at a = 0.05, 0.10;
   mu_1 = b_1 + log(2pi) + gamma) for zeta, chi, K.
   Prediction: mu_1^chi - mu_1^zeta = log 12 (Kim R1: B_0 = log q - 2log2,
   q = 12 vs q = 1). At a <= 0.10 the chi ramp is empty (first atom at
   log 5), so this is a pure archimedean comparison.
B. lambda_1(a) curves, modes chi / arch / abs, zeta reference.
   First chi atom (prime 5, weight chi(5) log5/sqrt5 = -log5/sqrt5)
   enters the kernel range at 2a = log 5, a = 0.8047.
C. FEM-level Dedekind additivity (v13.258 sec.8): Q_K assembled from
   sec.7's OWN G2_K vs Q_zeta + Q_chi; max matrix deviation and
   lambda_1^K from both builds.
"""
import sys
import json
import numpy as np

sys.path.insert(0, '/home/hatch/workspace/d12/lane_b/sandbox/runs/20261209-dbar-theta-hunt')
import screw as zscrew          # Run 1 zeta build (G2_ld, g_mp)
import screw_chi as sc
from fem_gen import assemble_G2, lambda1_G2

GAMMA = 0.5772156649015328606
LOG12 = np.log(12.0)

G2z = zscrew.G2_ld
G2chi = lambda t: sc.G2_chi_ld(t, 'chi')
G2arch = lambda t: sc.G2_chi_ld(t, 'arch')
G2abs = lambda t: sc.G2_chi_ld(t, 'abs')
G2K = sc.G2_K_ld


def aperture_mu1(G2fn, N):
    l05 = lambda1_G2(0.05, N, G2fn)
    l10 = lambda1_G2(0.10, N, G2fn)
    y05 = l05 - np.log(1 / 0.05)
    y10 = l10 - np.log(1 / 0.10)
    d1 = (y10 - y05) / 0.05
    b1 = y05 - d1 * 0.05
    return b1 + np.log(2 * np.pi) + GAMMA, d1, l05, l10


print("== A. aperture mu_1 fits (fem_gen, N=1200) ==", flush=True)
res = {}
for name, fn in [('zeta', G2z), ('chi', G2chi), ('K', G2K)]:
    mu, d1, l05, l10 = aperture_mu1(fn, 1200)
    res[name] = mu
    print(f"  {name:>4}: lambda1(0.05)={l05:.6f} lambda1(0.10)={l10:.6f} "
          f"d_1={d1:+.5f} mu_1={mu:.5f}", flush=True)
print(f"  mu_1^chi - mu_1^zeta = {res['chi'] - res['zeta']:.5f}   "
      f"log 12 = {LOG12:.5f}   diff = {res['chi'] - res['zeta'] - LOG12:+.5f}", flush=True)
print(f"  mu_1^K - mu_1^zeta   = {res['K'] - res['zeta']:.5f}   "
      f"(log sqrt(12) = {0.5 * LOG12:.5f}; conductor of zeta_K is 12, "
      f"degree 2)", flush=True)

print("\n== B. lambda_1(a) curves ==", flush=True)
agrid = [0.1, 0.2, 0.35, 0.5, 0.7, 0.8047, 0.9, 1.0, 1.2, 1.5, 1.8, 2.2, 2.6, 3.0]
print(f"  {'a':>6} {'chi':>12} {'arch':>12} {'abs':>12} {'zeta':>12}", flush=True)
rows = []
for a in agrid:
    N = 1200 if a <= 1.6 else 1800
    lc = lambda1_G2(a, N, G2chi)
    la = lambda1_G2(a, N, G2arch)
    lb = lambda1_G2(a, N, G2abs)
    lz = lambda1_G2(a, N, G2z)
    rows.append((a, lc, la, lb, lz))
    print(f"  {a:6.4f} {lc:12.6f} {la:12.6f} {lb:12.6f} {lz:12.6f}", flush=True)
print("  refinement spot-checks (chi):", flush=True)
for a, N in [(1.0, 2400), (2.2, 3600)]:
    print(f"    a={a} N={N}: lambda_1^chi = {lambda1_G2(a, N, G2chi):.6f}", flush=True)

print("\n== C. FEM-level additivity: Q_K vs Q_zeta + Q_chi (a=1.0, N=800) ==", flush=True)
QK, _, _ = assemble_G2(1.0, 800, G2K)
Qz, _, _ = assemble_G2(1.0, 800, G2z)
Qc, Mc, _ = assemble_G2(1.0, 800, G2chi)
D = QK - (Qz + Qc)
print(f"  max|Q_K - (Q_z + Q_chi)| = {np.max(np.abs(D)):.3e}   "
      f"max|Q_K| = {np.max(np.abs(QK)):.3e}", flush=True)
from scipy.linalg import eigh
wK = float(eigh(QK, Mc, eigvals_only=True, subset_by_index=[0, 0])[0])
wS = float(eigh(Qz + Qc, Mc, eigvals_only=True, subset_by_index=[0, 0])[0])
print(f"  lambda_1^K (sec.7 build) = {wK:.8f}   lambda_1 (Q_z+Q_chi) = {wS:.8f}   "
      f"diff = {abs(wK - wS):.2e}", flush=True)

with open('experiments_output.json', 'w') as f:
    json.dump({'mu1': res, 'log12': LOG12, 'curve': rows}, f, indent=1)
print("\nwrote experiments_output.json")
