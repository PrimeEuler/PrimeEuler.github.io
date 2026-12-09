"""Stage S4: theta sweep for Dbar_{a,theta}.

For each (a, lam): build v_+ once (Kim R8 reduction), then for a grid of
theta in [0, 2pi): locate the real zeros of W in (0, 60], and record
  - count and mean spacing (Paley-Wiener density prediction: a/pi per unit)
  - unfolded spacing variance (lattice ~ 0; GUE ~ 0.178; Poisson = 1)
  - min spacing / mean spacing
Gate (checked once per (a,lam), at theta = pi and theta = 0.7):
argument-principle zero count in [-40,40]x[-2,2] vs real-axis count.
Contact: at theta = pi, compare the lowest zeros of W against the first
Riemann zeta ordinates gamma_k (mpmath), and against the v3 target
xi/(xi+xi') whose zero set is {gamma_k}.
"""
import numpy as np
import json
import wfun
from mpmath import mp, zetazero

mp.dps = 25
ZMAX = 60.0
THETAS = np.linspace(0, 2 * np.pi, 25)[:-1]  # 24 values in [0, 2pi)

GAMMAS = [float(zetazero(k).imag) for k in range(1, 13)]


def spacing_stats(z):
    if len(z) < 4:
        return dict(n=len(z), mean_spacing=np.nan, unfolded_var=np.nan, min_ratio=np.nan)
    d = np.diff(z)
    ms = d.mean()
    s = d / ms
    return dict(n=int(len(z)), mean_spacing=float(ms),
                unfolded_var=float(s.var(ddof=1)), min_ratio=float(d.min() / ms))


def zeta_spacing_var(n):
    g = np.array(GAMMAS[:n + 1])
    d = np.diff(g)
    s = d / d.mean()
    return float(s.var(ddof=1))


def run_case(a, N, lam):
    c, h, l1 = wfun.solve_vplus(a, N, lam)
    out = dict(a=a, N=N, lam=lam, lambda1_fem=float(l1), thetas=[])
    for th in THETAS:
        z = wfun.real_zeros(c, a, N, th, Z=ZMAX)
        st = spacing_stats(z)
        st["theta"] = float(th)
        st["zeros_head"] = [float(v) for v in z[:6]]
        out["thetas"].append(st)
    # theta = pi contact data
    zpi = wfun.real_zeros(c, a, N, np.pi, Z=ZMAX)
    out["theta_pi_zeros"] = [float(v) for v in zpi[:12]]
    out["gammas"] = GAMMAS
    if len(zpi) >= 5:
        out["zeta_var_same_count"] = zeta_spacing_var(min(len(zpi) - 1, 11))
    return out, c


def main():
    results = []
    cases = [(0.5, 1200, 0.0), (1.0, 1200, 0.0), (1.0, 1200, -0.5),
             (2.0, 1200, 0.0), (2.0, 1200, -0.5)]
    for (a, N, lam) in cases:
        print(f"\n=== case a={a} N={N} lam={lam} ===", flush=True)
        out, c = run_case(a, N, lam)
        results.append(out)
        print(f"lambda1_fem = {out['lambda1_fem']:.6e}", flush=True)
        uv = [t["unfolded_var"] for t in out["thetas"] if t["n"] >= 4]
        ms = [t["mean_spacing"] for t in out["thetas"] if t["n"] >= 4]
        nn = [t["n"] for t in out["thetas"] if t["n"] >= 4]
        print(f"zeros in (0,{ZMAX}]: {min(nn)}..{max(nn)}; mean spacing {np.mean(ms):.4f} "
              f"(pi/a = {np.pi/a:.4f}); unfolded var: min {np.min(uv):.4f} "
              f"max {np.max(uv):.4f} mean {np.mean(uv):.4f}", flush=True)
        imax = int(np.argmax(uv))
        print(f"max-var theta = {out['thetas'][imax]['theta']:.3f} rad, var = {uv[imax]:.4f}", flush=True)
        print(f"theta=pi zeros head: {[round(v,3) for v in out['theta_pi_zeros'][:6]]}", flush=True)
        print(f"gammas head:         {[round(v,3) for v in GAMMAS[:6]]}", flush=True)
        if "zeta_var_same_count" in out:
            print(f"zeta unfolded var (same count): {out['zeta_var_same_count']:.4f} (GUE ~0.178)", flush=True)
        # reality gate at theta=pi and theta=0.7
        for th in [np.pi, 0.7]:
            rect = wfun.count_zeros_rectangle(c, a, N, th, Z=40.0, Y=2.0)
            zr = wfun.real_zeros(c, a, N, th, Z=40.0)
            onaxis = 2 * len(zr) + (1 if abs(wfun.F_theta(c, a, N, th, np.array([0.0]))[0]) < 1e-12 else 0)
            print(f"GATE theta={th:.2f}: rectangle count {rect}, real-axis count (|z|<=40) {2*len(zr)} "
                  f"(positive {len(zr)}); match={rect == 2*len(zr)}", flush=True)
    with open("sweep_results.json", "w") as f:
        json.dump(results, f, indent=1)
    print("\nwrote sweep_results.json", flush=True)


if __name__ == "__main__":
    main()
