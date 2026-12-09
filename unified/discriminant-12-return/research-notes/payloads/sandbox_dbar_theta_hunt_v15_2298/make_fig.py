"""Figure for the Dbar theta-hunt.
(a) Zeros of W(a, pi; z) at lam=0 (a=0.5, 1.0) against the zeta ordinates.
(b) Pinning audit: distance from gamma_1..gamma_6 to the nearest zero of
    W(a=1, theta; z) vs theta, lam=0 (pinned: <= 1.5e-3 at every theta)
    vs lam=-0.5 control (unpinned: excursions to ~1.0)."""
import numpy as np
import json
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from mpmath import mp, zetazero
import wfun

mp.dps = 25
GAMMAS = [float(zetazero(k).imag) for k in range(1, 9)]
res = json.load(open("sweep_results.json"))
cases = {(c["a"], c["lam"]): c for c in res}

fig, axes = plt.subplots(1, 2, figsize=(11, 4.2))
ax = axes[0]
for i, key in enumerate([(0.5, 0.0), (1.0, 0.0)]):
    z = np.array(cases[key]["theta_pi_zeros"])
    ax.plot(z, np.full_like(z, i, dtype=float), "o", ms=5,
            label=f"W zeros, a={key[0]}, $\\theta=\\pi$, $\\lambda=0$")
ax.plot(GAMMAS, np.full_like(GAMMAS, -0.55), "x", ms=8, mew=2,
        label="$\\gamma_k$ (zeta ordinates)")
ax.set_yticks([-0.55, 0, 1])
ax.set_yticklabels(["$\\gamma$", "a=0.5", "a=1.0"])
ax.set_xlabel("z")
ax.set_title("Zeros of W(a, $\\pi$; z), lam=0, vs zeta ordinates")
ax.legend(fontsize=8)
ax.grid(alpha=0.3)

ax = axes[1]
THETAS = np.linspace(0, 2 * np.pi, 25)[:-1]
for (a, N, lam), style in [((1.0, 1200, 0.0), "o-"), ((1.0, 1200, -0.5), "s--")]:
    c, h, l1 = wfun.solve_vplus(a, N, lam)
    dmax = []
    for th in THETAS:
        z = wfun.real_zeros(c, a, N, th, Z=60.0)
        dmax.append(max(np.min(np.abs(z - g)) for g in GAMMAS[:6]))
    ax.plot(THETAS, dmax, style, ms=4,
            label=f"a=1, lam={lam}: max over k<=6 of dist($\\gamma_k$, nearest zero)")
ax.set_yscale("log")
ax.set_xlabel("$\\theta$")
ax.set_ylabel("distance (log scale)")
ax.set_title("$\\gamma$-pinning at lam=0 vs lam=-0.5 control")
ax.legend(fontsize=8)
ax.grid(alpha=0.3)
plt.tight_layout()
plt.savefig("dbar_theta_hunt.png", dpi=150)
print("wrote dbar_theta_hunt.png")
