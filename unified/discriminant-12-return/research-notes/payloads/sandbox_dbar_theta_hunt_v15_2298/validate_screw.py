"""Stage S1 validation of screw.py against published checks:
 (a) small-t series: g(t) = (1/2) t log t + c1 t + c2 t^2 + O(t^3),
     c1 = (gamma + log(2pi) - 1)/2 = A = 0.707546..., c2 = -7/8
     (Kim et al. v3 small-t data; Suzuki (2.2)).
 (b) g_fast vs g_mp agreement.
 (c) G2_fast'' == g (finite differences vs g_mp).
 (d) threefold cancellation at t = 12: Kim report pole ~ -1605.73,
     prime sum ~ +1577.75, total g(12) ~ -0.029.
"""
import numpy as np
from mpmath import mp, mpf, log as mlog
import screw

mp.dps = 40
gamma = 0.577215664901532860606512090082402431
c1_target = (gamma + np.log(2 * np.pi) - 1) / 2
print(f"c1 target (gamma+log(2pi)-1)/2 = {c1_target:.12f}  (Suzuki A = 0.707546...)")

print("\n(a) small-t series from g_mp:")
for t in [1e-2, 1e-3, 1e-4]:
    gv = float(screw.g_mp(mpf(t)))
    c1_est = (gv - 0.5 * t * np.log(t)) / t
    c2_est = (gv - 0.5 * t * np.log(t) - c1_target * t) / t ** 2
    print(f"  t={t:g}: g={gv:.10e}  c1_est={c1_est:.8f}  c2_est={c2_est:.6f} (target -0.875)")

print("\n(b) g_fast vs g_mp:")
for t in [0.05, 0.3, 0.7, 1.5, 3.0, 6.0, 12.0]:
    a = float(screw.g_mp(mpf(t)))
    b = float(screw.g_fast(np.array([t]))[0])
    print(f"  t={t:g}: mp={a:.12e} fast={b:.12e} diff={abs(a-b):.3e}")

print("\n(c) G2_fast'' vs g_mp (central differences):")
for t in [0.4, 1.0, 2.5, 5.0]:
    h = 1e-3
    d2 = (screw.G2_fast(np.array([t + h]))[0] - 2 * screw.G2_fast(np.array([t]))[0]
          + screw.G2_fast(np.array([t - h]))[0]) / h ** 2
    gv = float(screw.g_mp(mpf(t)))
    print(f"  t={t:g}: G2''={d2:.10e}  g={gv:.10e}  diff={abs(d2-gv):.3e}")

print("\n(d) t=12 decomposition (mp):")
t = mpf(12)
pole = float(-4 * (mp.e ** 6 + mp.e ** -6 - 2))
lin = float(-(t / 2) * (screw.PSI14 - mlog(mp.pi)))
ler = float(-(mpf(1) / 4) * (screw.ZETA2_14 - mp.e ** -6 * __import__('mpmath').lerchphi(mp.e ** -24, 2, mpf(1) / 4)))
tot = float(screw.g_mp(t))
prime = tot - pole - lin - ler
print(f"  pole={pole:.2f}  linear={lin:.2f}  lerch={ler:.2f}  prime_sum={prime:.2f}  total g(12)={tot:.4f}")
print("  (Kim: archimedean -1605.73, prime +1577.75, total -0.029; grouping of lin/lerch differs)")
