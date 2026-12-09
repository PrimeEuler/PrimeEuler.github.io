"""Stage S4d: theta-motion audit. The near-gamma control in make_fig.py
showed every theta has a zero within ~1e-4 of gamma_1..3 at (a=1, lam=0),
contradicting a theta=pi-specific reading. Quantify: per-case, track each
zero's displacement across the theta grid, and the distance from each
gamma_k to the nearest W zero as a function of theta."""
import numpy as np
import wfun
from mpmath import mp, zetazero

mp.dps = 25
GAMMAS = [float(zetazero(k).imag) for k in range(1, 9)]
THETAS = np.linspace(0, 2 * np.pi, 25)[:-1]

for (a, N, lam) in [(0.5, 1200, 0.0), (1.0, 1200, 0.0), (1.0, 1200, -0.5)]:
    c, h, l1 = wfun.solve_vplus(a, N, lam)
    print(f"\n=== a={a} lam={lam} (lambda1_fem {l1:.3e}) ===", flush=True)
    sets = [wfun.real_zeros(c, a, N, th, Z=60.0) for th in THETAS]
    nmin = min(len(s) for s in sets)
    Z = np.array([s[:nmin] for s in sets])
    disp = Z.max(axis=0) - Z.min(axis=0)
    print(f"zeros tracked: {nmin}; displacement across theta: "
          f"median {np.median(disp):.4f}, max {disp.max():.4f}, first-6 {np.round(disp[:6], 4)}")
    print("distance from gamma_k to nearest W zero, min/max over theta:")
    for k, g in enumerate(GAMMAS[:6], 1):
        ds = [np.min(np.abs(s - g)) for s in sets]
        print(f"  gamma_{k} = {g:.4f}: min {min(ds):.5f}  max {max(ds):.5f}")
    z0 = sets[0]
    zpi = sets[12]
    print(f"theta=0   zeros head: {np.round(z0[:8], 4)}")
    print(f"theta=pi  zeros head: {np.round(zpi[:8], 4)}")
