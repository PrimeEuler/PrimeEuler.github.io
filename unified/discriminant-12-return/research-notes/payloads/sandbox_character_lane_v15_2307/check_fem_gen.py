"""Gate for fem_gen: reproduce Run 1's validated zeta numbers with
Run 1's own G2 (dbar-theta-hunt/screw.py G2_ld) before trusting the
assembly on the chi/K channels.
Run 1 targets (validate_fem_output.txt): lambda_1(0.05)=0.979950,
lambda_1(0.10)=0.456361 (N=1200); mu_1=0.22975, d_1=3.39115;
lambda_1(0.35, N=2000)=1.177356e-03.
"""
import sys
import numpy as np
sys.path.insert(0, '/home/hatch/workspace/d12/lane_b/sandbox/runs/20261209-dbar-theta-hunt')
import screw as zscrew
from fem_gen import lambda1_G2

GAMMA = 0.5772156649015328606
l05 = lambda1_G2(0.05, 1200, zscrew.G2_ld)
l10 = lambda1_G2(0.10, 1200, zscrew.G2_ld)
y05, y10 = l05 - np.log(20.0), l10 - np.log(10.0)
d1 = (y10 - y05) / 0.05
b1 = y05 - d1 * 0.05
mu1 = b1 + np.log(2 * np.pi) + GAMMA
l035 = lambda1_G2(0.35, 2000, zscrew.G2_ld)
print(f"lambda_1(0.05) = {l05:.6f}   (Run 1: 0.979950)")
print(f"lambda_1(0.10) = {l10:.6f}   (Run 1: 0.456361)")
print(f"d_1 = {d1:.5f}   (Run 1: 3.39115)   mu_1 = {mu1:.5f}   (Run 1: 0.22975)")
print(f"lambda_1(0.35) = {l035:.6e}   (Run 1: 1.177356e-03)")
ok = abs(l05 - 0.979950) < 2e-6 and abs(l10 - 0.456361) < 2e-6 and abs(l035 - 1.177356e-3) < 1e-8
print("FEM_GEN GATE:", "PASS" if ok else "FAIL")
