"""Stage S4e: mechanism check for the theta-pinning. If the zeros of W
pinned near gamma_k at lam=0 are zeros of V_+ itself, then
|V_+(gamma_k)| / median|V_+| must be ~0 there, and not in the lam=-0.5
controls. (W = (z-i)V_+ + e^{i theta}(z+i)V_- and V_-(z) = conj(V_+(z))
for real z, so V_+(gamma) ~ 0 forces W(gamma) ~ 0 for every theta.)"""
import numpy as np
import wfun
from mpmath import mp, zetazero

mp.dps = 25
GAMMAS = [float(zetazero(k).imag) for k in range(1, 9)]

for (a, N, lam) in [(0.5, 1200, 0.0), (1.0, 1200, 0.0), (1.0, 1200, -0.5), (2.0, 1200, -0.5)]:
    c, h, l1 = wfun.solve_vplus(a, N, lam)
    zg = np.linspace(0.5, 60, 4000)
    med = np.median(np.abs(wfun.Vplus(c, a, N, zg)))
    Vk = np.abs(wfun.Vplus(c, a, N, np.array(GAMMAS)))
    print(f"a={a} lam={lam}: |V+(gamma_k)|/median|V+| = " +
          ", ".join(f"{v/med:.2e}" for v in Vk), flush=True)
