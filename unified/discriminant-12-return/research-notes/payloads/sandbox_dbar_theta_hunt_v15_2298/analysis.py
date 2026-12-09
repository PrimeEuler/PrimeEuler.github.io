"""Stage S4b: analysis pass over sweep_results.json.
 (1) Reality-gate repair: the sweep compared the rectangle count against
     2x(positive zeros), assuming a symmetric zero set. For theta not in
     {0, pi} the Dbar_{a,theta} spectrum is NOT symmetric under z -> -z
     (reflection maps theta -> -theta), so the correct comparison counts
     negative-side zeros separately. Recompute here.
 (2) Detrended spacing statistics: adjacent-spacing ratio
     r_k = min(d_k, d_{k+1}) / max(d_k, d_{k+1}) (unfolding-free;
     lattice -> 1, GUE ~ 0.53-0.60, Poisson ~ 0.5) and locally-detrended
     unfolded variance (spacing / 5-point centred running mean).
 (3) theta = pi, lam = 0 contact table vs the zeta ordinates.
"""
import numpy as np
import json
import wfun
from mpmath import mp, zetazero

mp.dps = 25
GAMMAS = [float(zetazero(k).imag) for k in range(1, 13)]
CASES = [(0.5, 1200, 0.0), (1.0, 1200, 0.0), (1.0, 1200, -0.5),
         (2.0, 1200, 0.0), (2.0, 1200, -0.5)]


def neg_zeros(c, a, N, theta, Z=40.0, ngrid=12001):
    zr = np.linspace(-Z, -1e-9, ngrid)
    F = wfun.F_theta(c, a, N, theta, zr)
    out = []
    for i in range(len(zr) - 1):
        if F[i] * F[i + 1] < 0:
            lo, hi = zr[i], zr[i + 1]
            flo = F[i]
            for _ in range(60):
                mid = 0.5 * (lo + hi)
                fm = wfun.F_theta(c, a, N, theta, np.array([mid]))[0]
                if flo * fm <= 0:
                    hi = mid
                else:
                    lo, flo = mid, fm
            out.append(0.5 * (lo + hi))
    return np.array(out)


def r_stat(z):
    d = np.diff(z)
    if len(d) < 2:
        return np.nan
    r = np.minimum(d[:-1], d[1:]) / np.maximum(d[:-1], d[1:])
    return float(r.mean())


def detrended_var(z):
    d = np.diff(z)
    if len(d) < 6:
        return np.nan
    loc = np.array([d[max(0, i - 2):i + 3].mean() for i in range(len(d))])
    s = d / loc
    return float(s.var(ddof=1))


print("gamma r-statistic (first 12 gaps):", round(r_stat(np.array(GAMMAS)), 4))
print("gamma detrended var:", round(detrended_var(np.array(GAMMAS)), 4))

summary = {}
for (a, N, lam) in CASES:
    c, h, l1 = wfun.solve_vplus(a, N, lam)
    key = f"a={a},lam={lam}"
    print(f"\n=== {key} (lambda1_fem {l1:.3e}) ===")
    # gate repair at theta = 0.7 and pi
    for th in [0.7, np.pi]:
        rect = wfun.count_zeros_rectangle(c, a, N, th, Z=40.0, Y=2.0)
        pos = wfun.real_zeros(c, a, N, th, Z=40.0)
        neg = neg_zeros(c, a, N, th, Z=40.0)
        f0 = abs(wfun.F_theta(c, a, N, th, np.array([0.0]))[0])
        total = len(pos) + len(neg)
        print(f"  GATE theta={th:.2f}: rectangle {rect}; real zeros in [-40,40]: "
              f"{len(pos)} positive + {len(neg)} negative = {total}; "
              f"F(0)={f0:.2e}; MATCH={rect == total}")
    # detrended stats over the theta grid (zeros in (0,60])
    rs, dvs = [], []
    for th in np.linspace(0, 2 * np.pi, 25)[:-1]:
        z = wfun.real_zeros(c, a, N, th, Z=60.0)
        if len(z) >= 6:
            rs.append(r_stat(z))
            dvs.append(detrended_var(z))
    rs, dvs = np.array(rs), np.array(dvs)
    print(f"  r-statistic over theta grid: min {rs.min():.4f} max {rs.max():.4f} mean {rs.mean():.4f}")
    print(f"  detrended unfolded var:     min {dvs.min():.4f} max {dvs.max():.4f} mean {dvs.mean():.4f}")
    summary[key] = dict(r_min=float(rs.min()), r_max=float(rs.max()), r_mean=float(rs.mean()),
                        dv_min=float(dvs.min()), dv_max=float(dvs.max()), dv_mean=float(dvs.mean()))
    if lam == 0.0 and a in (0.5, 1.0):
        zpi = wfun.real_zeros(c, a, N, np.pi, Z=60.0)
        print(f"  theta=pi zeros (full precision): {[round(v, 4) for v in zpi[:8]]}")
        print(f"  gammas:                          {GAMMAS[:8]}")
        summary[key]["theta_pi_zeros"] = [float(v) for v in zpi[:8]]

with open("analysis_summary.json", "w") as f:
    json.dump(summary, f, indent=1)
print("\nwrote analysis_summary.json")
