"""Run 3 experiments, remainder: the first pass (experiments.py) was
killed by a VM restart after the a=1.8 curve row. This script completes
the a = 2.2 / 2.6 / 3.0 rows, the refinement spot-checks, and Part C
(FEM-level additivity), appending to experiments_output.txt's record.
"""
import sys
import numpy as np
sys.path.insert(0, '/home/hatch/workspace/d12/lane_b/sandbox/runs/20261209-dbar-theta-hunt')
import screw as zscrew
import screw_chi as sc
from fem_gen import assemble_G2, lambda1_G2
from scipy.linalg import eigh

G2z = zscrew.G2_ld
G2chi = lambda t: sc.G2_chi_ld(t, 'chi')
G2arch = lambda t: sc.G2_chi_ld(t, 'arch')
G2abs = lambda t: sc.G2_chi_ld(t, 'abs')

print("== B (remainder). lambda_1(a) curves, a = 2.2, 2.6, 3.0 (N=1800) ==", flush=True)
print(f"  {'a':>6} {'chi':>12} {'arch':>12} {'abs':>12} {'zeta':>12}", flush=True)
for a in [2.2, 2.6, 3.0]:
    lc = lambda1_G2(a, 1800, G2chi)
    la = lambda1_G2(a, 1800, G2arch)
    lb = lambda1_G2(a, 1800, G2abs)
    lz = lambda1_G2(a, 1800, G2z)
    print(f"  {a:6.4f} {lc:12.6f} {la:12.6f} {lb:12.6f} {lz:12.6f}", flush=True)

print("  refinement spot-checks (chi):", flush=True)
for a, N in [(1.0, 2400), (2.2, 3600)]:
    print(f"    a={a} N={N}: lambda_1^chi = {lambda1_G2(a, N, G2chi):.6f}", flush=True)

print("\n== C. FEM-level additivity: Q_K vs Q_zeta + Q_chi (a=1.0, N=800) ==", flush=True)
QK, _, _ = assemble_G2(1.0, 800, sc.G2_K_ld)
Qz, _, _ = assemble_G2(1.0, 800, G2z)
Qc, Mc, _ = assemble_G2(1.0, 800, G2chi)
D = QK - (Qz + Qc)
print(f"  max|Q_K - (Q_z + Q_chi)| = {np.max(np.abs(D)):.3e}   "
      f"max|Q_K| = {np.max(np.abs(QK)):.3e}", flush=True)
wK = float(eigh(QK, Mc, eigvals_only=True, subset_by_index=[0, 0])[0])
wS = float(eigh(Qz + Qc, Mc, eigvals_only=True, subset_by_index=[0, 0])[0])
print(f"  lambda_1^K (sec.7 build) = {wK:.8f}   lambda_1 (Q_z+Q_chi) = {wS:.8f}   "
      f"diff = {abs(wK - wS):.2e}", flush=True)
print("DONE", flush=True)
