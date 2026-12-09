"""Validation of the chi_12 screw build:
(1) g_chi (gauge form) == -Phi_12 (v13.258's own formula) at several t.
(2) Head constant: (g_chi(t) - (1/2) t log t)/t -> c1_chi; prediction
    c1_chi = c1_zeta - (log 12)/2 = 0.707546 - 1.242453 = -0.534907
    (same nu = 1/4 Lerch head; only the linear coefficient moves, by
    -(t/2) log 12; the pole contributes no linear term).
(3) G2_chi_ld second difference == g_chi_mp.
"""
import numpy as np
from mpmath import mp, mpf, log as mlog
import screw_chi as sc

mp.dps = 40

print("== (1) gauge g_chi vs -Phi_12 (v13.258) ==")
for t in [0.3, 1.0, 2.0, 4.0, 7.0, 12.0]:
    a = sc.g_chi_mp(t)
    b = -sc.Phi12_v13258(t)
    print(f"t={t:>5}: g_chi={float(a): .12f}  -Phi12={float(b): .12f}  diff={float(abs(a-b)):.2e}")

print("\n== (2) head constant c1_chi ==")
pred = 0.707546 - float(mlog(12)) / 2
for t in [0.05, 0.02, 0.01, 0.005, 0.002]:
    g = sc.g_chi_mp(t)
    tt = mpf(t)
    c1 = (g - mpf('0.5') * tt * mlog(tt)) / tt
    print(f"t={t:>6}: c1_est={float(c1): .8f}   (prediction {pred:.6f})")

print("\n== (3) G2_chi_ld second difference vs g_chi_mp ==")
for t0 in [0.7, 1.5, 3.0, 6.0]:
    h = 1e-3
    ts = np.array([t0 - h, t0, t0 + h], dtype=np.longdouble)
    G = sc.G2_chi_ld(ts, 'chi')
    d2 = float((G[0] - 2 * G[1] + G[2]) / np.longdouble(h) ** 2)
    print(f"t={t0}: G2''={d2: .10f}  g_chi={float(sc.g_chi_mp(t0)): .10f}  diff={abs(d2 - float(sc.g_chi_mp(t0))):.2e}")
