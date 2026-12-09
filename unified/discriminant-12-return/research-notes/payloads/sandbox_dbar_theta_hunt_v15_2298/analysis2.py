"""Stage S4c: completion of analysis.py after a runtime restart killed it
mid-case-4. Computes the missing pieces only: gates + detrended stats for
(a=1.0, lam=-0.5), (a=2.0, lam=0.0), (a=2.0, lam=-0.5). The cases
(a=0.5, lam=0) and (a=1.0, lam=0) were completed pre-restart and are
recorded verbatim in analysis_output.txt."""
import numpy as np
import json
import wfun

CASES = [(1.0, 1200, -0.5), (2.0, 1200, 0.0), (2.0, 1200, -0.5)]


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


summary = {}
for (a, N, lam) in CASES:
    c, h, l1 = wfun.solve_vplus(a, N, lam)
    key = f"a={a},lam={lam}"
    print(f"\n=== {key} (lambda1_fem {l1:.3e}) ===", flush=True)
    for th in [0.7, np.pi]:
        rect = wfun.count_zeros_rectangle(c, a, N, th, Z=40.0, Y=2.0)
        pos = wfun.real_zeros(c, a, N, th, Z=40.0)
        neg = neg_zeros(c, a, N, th, Z=40.0)
        total = len(pos) + len(neg)
        print(f"  GATE theta={th:.2f}: rectangle {rect}; real {len(pos)} pos + "
              f"{len(neg)} neg = {total}; MATCH={rect == total}", flush=True)
    rs, dvs = [], []
    for th in np.linspace(0, 2 * np.pi, 25)[:-1]:
        z = wfun.real_zeros(c, a, N, th, Z=60.0)
        if len(z) >= 6:
            rs.append(r_stat(z))
            dvs.append(detrended_var(z))
    rs, dvs = np.array(rs), np.array(dvs)
    print(f"  r-statistic over theta grid: min {rs.min():.4f} max {rs.max():.4f} mean {rs.mean():.4f}", flush=True)
    print(f"  detrended unfolded var:     min {dvs.min():.4f} max {dvs.max():.4f} mean {dvs.mean():.4f}", flush=True)
    summary[key] = dict(r_min=float(rs.min()), r_max=float(rs.max()), r_mean=float(rs.mean()),
                        dv_min=float(dvs.min()), dv_max=float(dvs.max()), dv_mean=float(dvs.mean()))

with open("analysis_summary_part2.json", "w") as f:
    json.dump(summary, f, indent=1)
print("\nwrote analysis_summary_part2.json", flush=True)
