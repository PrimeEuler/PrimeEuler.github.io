#!/usr/bin/env python3
"""Gate 2540 controls (as run): FLRW shooter vs independent 1D radial
reduction; static harmonic potential vs analytic coefficients.
Static prediction note: the first prediction (-eps/3 per arm) assumed
a HELD mirror; the apparatus mirror is a free geodesic and falls
during the round trip -- the corrected analytic coefficient including
the mirror fall is -4 eps/3 (x arm), +4 eps/3 (y arm), matching the
shooter to ~1e-8 relative. FLRW: Delta tau = 2L exactly (<=7e-15)
on all arms; the 1D reduction agrees to its own discretization error
(1.0e-6 at L=0.01, 1.7e-8 at L=0.0025)."""
import json, sys, time
import numpy as np
sys.path.insert(0, ".")
from radar import radar_arm, provider_FLRW, provider_static, flrw_1d_radar, SQ3

res = {}
a1 = 1.0 / SQ3
tet_bg = (np.array([1., 0, 0, 0]),
          [np.array([0., 1 / a1, 0, 0]), np.array([0., 0, 1 / a1, 0]),
           np.array([0., 0, 0, 1 / a1])])
vertex_bg = np.array([1.0, 0, 0, 0])
for L in (0.01, 0.0025):
    t0 = time.time()
    r = radar_arm(provider_FLRW, vertex_bg, tet_bg, axis=0, sign=+1, L=L,
                  tau_max=0.06, wl_steps=240, nsteps=96)
    r1 = flrw_1d_radar(L, t_i=1.0)
    res[f"flrw_L{L}"] = dict(shooter=r["Delta_tau"], oned=r1["Delta_tau"],
                             diff=abs(r["Delta_tau"] - r1["Delta_tau"]),
                             out_resid=r["out_resid"], ret_resid=r["ret_resid"],
                             null_end=r["null_end"], secs=time.time() - t0)
for ax, sgn, nm in ((1, +1, "y_plus"), (0, -1, "x_minus")):
    r = radar_arm(provider_FLRW, vertex_bg, tet_bg, axis=ax, sign=sgn, L=0.01,
                  tau_max=0.06, wl_steps=240, nsteps=96)
    res[f"flrw_{nm}_L0.01"] = dict(Delta_tau=r["Delta_tau"],
                                   dev_from_2L=r["Delta_tau"] - 0.02)
eps = 1e-3
prov = provider_static(eps)
tet_st = (np.array([1., 0, 0, 0]),
          [np.array([0., 1, 0, 0]), np.array([0., 0, 1, 0]),
           np.array([0., 0, 0, 1])])
vertex_st = np.array([0.0, 0, 0, 0])
for ax, name, pred in ((0, "x", -4 * eps / 3), (1, "y", +4 * eps / 3)):
    for L in (0.01, 0.0025):
        r = radar_arm(prov, vertex_st, tet_st, axis=ax, sign=+1, L=L,
                      tau_max=0.06, wl_steps=240, nsteps=200)
        got = (r["Delta_tau"] - 2 * L) / L ** 3
        res[f"static_{name}_L{L}"] = dict(
            coeff=got, pred=pred, err=abs(got - pred),
            pred_held_mirror=(-eps / 3 if name == "x" else eps / 3),
            out_resid=r["out_resid"], ret_resid=r["ret_resid"])
res["static_prediction_note"] = (
    "first prediction -eps/3 assumed a held mirror; the apparatus mirror "
    "is a free geodesic and falls during the round trip; corrected "
    "analytic coefficient incl. mirror fall: -4 eps/3 (x), +4 eps/3 (y)")
with open("../outputs/g2540_controls.json", "w") as f:
    json.dump(res, f, indent=1, default=float)
print(json.dumps(res, indent=1, default=float))
print("CONTROLS WRITTEN")
