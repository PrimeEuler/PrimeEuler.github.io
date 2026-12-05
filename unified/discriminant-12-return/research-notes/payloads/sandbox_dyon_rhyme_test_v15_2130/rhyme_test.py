"""
Rhyme test (Jeremy's line, 2026-10-22): Gemini's review of the v14.731 note
claimed the source pair (M, N) determines the orbit eccentricity via
    1 - e^2 = M^2/(M^2 + N^2)   [its "self-duality" identification].
Test that claim, and its strongest honest relative, in the MIC system
(the flat system whose angular sector is Taub-NUT's, tn_sector.py):

Per unit mass, H = |v|^2/2 - kap/r + s^2/(2 r^2)   (Zwanziger term included:
this is the system mic_sep.py separates), monopole field B = s n/r^2,
Lorentz force (s/r^2)(v x n). Conserved: E, and J = r x v - s n
(force sign fixed by requiring exactly this J; verified numerically below).

Ground truth for e: radial turning points of the integrated orbit,
e = (r_max - r_min)/(r_max + r_min). Candidates:
  (G)  Gemini literal: e fixed by the source pair alone -> same e for all
       orbits at fixed (kap, s). Killed or confirmed by the grid spread.
  (i)  e^2 = 1 + 2 E J^2 / kap^2          (centrifugal sees total J^2)
  (ii) e^2 = 1 + 2 E (J^2 - s^2) / kap^2  (centrifugal sees orbital leg only)
  (iii) pure Casimir share: 1 - e^2 = (J^2 - s^2)/J^2  (no energy factor)
"""
import numpy as np
from scipy.integrate import solve_ivp

kap, s = 1.0, 0.8

def rhs(t, y):
    r, v = y[:3], y[3:]
    rn = np.linalg.norm(r)
    n = r / rn
    a = -kap * n / rn**2 + s**2 * n / rn**3 + (s / rn**2) * np.cross(v, n)
    return np.concatenate([v, a])

def integrals(y):
    r, v = y[:3], y[3:]
    rn = np.linalg.norm(r)
    n = r / rn
    E = 0.5 * v @ v - kap / rn + s**2 / (2 * rn**2)
    J = np.cross(r, v) - s * n
    return E, J

def run_orbit(r0, vt, tilt, tmax=600.0):
    # r = (r0,0,0); v in the y-z plane: J = (-s, -r0*vz, r0*vy),
    # so J^2 - s^2 = (r0*vt)^2 exactly.
    vy, vz = vt * np.cos(tilt), vt * np.sin(tilt)
    y0 = np.array([r0, 0.0, 0.0, 0.0, vy, vz])
    E0, J0 = integrals(y0)
    sol = solve_ivp(rhs, [0, tmax], y0, rtol=1e-11, atol=1e-13,
                    dense_output=True, max_step=0.25)
    ts = np.linspace(0, tmax, 24001)
    Y = sol.sol(ts)
    rr = np.linalg.norm(Y[:3], axis=0)
    vr = np.einsum('ij,ij->j', Y[:3], Y[3:]) / rr     # radial velocity
    # turning points: sign changes of vr, refined on the dense output
    idx = np.where(np.diff(np.sign(vr)) != 0)[0]
    tp = []
    for i in idx:
        lo, hi = ts[i], ts[i + 1]
        for _ in range(60):
            mid = 0.5 * (lo + hi)
            ym = sol.sol(mid)
            rm = np.linalg.norm(ym[:3])
            if np.sign(ym[:3] @ ym[3:] / rm) == np.sign(vr[i]):
                lo = mid
            else:
                hi = mid
        tp.append(np.linalg.norm(sol.sol(0.5 * (lo + hi))[:3]))
    tp = np.array(tp)
    rmin, rmax = tp.min(), tp.max()
    e_turn = (rmax - rmin) / (rmax + rmin)
    # conservation audit along the trajectory
    dE = dJ = 0.0
    for j in range(0, len(ts), 997):
        E1, J1 = integrals(Y[:, j])
        dE = max(dE, abs(E1 - E0))
        dJ = max(dJ, np.linalg.norm(J1 - J0))
    return dict(E=E0, J2=J0 @ J0, e=e_turn, rmin=rmin, rmax=rmax,
                nturn=len(tp), dE=dE, dJ=dJ)

print(f"source fixed: kap={kap}, s={s}  (Gemini (G): same e for every orbit)\n")
print(f"{'vt':>5} {'tilt':>5} {'E':>9} {'J^2':>7} {'e_turn':>8} "
      f"{'e(i)':>8} {'e(ii)':>8} {'share':>7} {'dE':>8} {'dJ':>8}")
rows = []
for vt, tilt in [(0.55, 0.4), (0.65, 0.4), (0.75, 0.4), (0.85, 0.4),
                 (0.75, 0.0), (0.75, 1.1), (0.62, 0.9)]:
    o = run_orbit(1.5, vt, tilt)
    e_i = np.sqrt(max(0.0, 1 + 2 * o['E'] * o['J2'] / kap**2))
    e_ii = np.sqrt(max(0.0, 1 + 2 * o['E'] * (o['J2'] - s**2) / kap**2))
    share = (o['J2'] - s**2) / o['J2']
    rows.append((o, e_i, e_ii, share))
    print(f"{vt:5.2f} {tilt:5.2f} {o['E']:9.4f} {o['J2']:7.3f} {o['e']:8.5f} "
          f"{e_i:8.5f} {e_ii:8.5f} {share:7.3f} {o['dE']:8.1e} {o['dJ']:8.1e}"
          f"   turns={o['nturn']}")

es = np.array([o['e'] for o, *_ in rows])
print(f"\n(G) spread of e at FIXED source: min {es.min():.4f}, max {es.max():.4f}"
      f"  -> source alone fixes e: {np.allclose(es, es[0], atol=1e-3)}")
ei = np.array([abs(o['e'] - a) for o, a, _, _ in rows])
eii = np.array([abs(o['e'] - b) for o, _, b, _ in rows])
sh = np.array([abs((1 - o['e']**2) - c) for o, _, _, c in rows])
print(f"(i)   max |e_turn - e(i)|   = {ei.max():.2e}")
print(f"(ii)  max |e_turn - e(ii)|  = {eii.max():.2e}")
print(f"(iii) max |(1-e^2) - share| = {sh.max():.2e}")
