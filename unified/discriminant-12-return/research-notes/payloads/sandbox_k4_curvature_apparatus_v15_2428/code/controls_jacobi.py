#!/usr/bin/env python3
"""Gate 2536 analytic controls for the Jacobi integrator:
static harmonic potential (q_z -> -eps L^2/3 exactly, constant
curvature) and TT wave (gate 2531: q_+ = 0 co-propagating,
q_-/L^2 -> -2 E_x/3 counter-propagating, E_x at the vertex)."""
import json, sys
import numpy as np
sys.path.insert(0, ".")
from curv import curvature, tetrad, to_tetrad, to_tetrad2, decompose
from controls import provider_static, provider_TT
from jacobi import integrate_jacobi

def O_along(provider, events, axis="z"):
    """events: list of (t, xvec). Returns O_pm (unit-energy) per event."""
    out = {"plus": [], "minus": []}
    for (t, x) in events:
        g, dg, ddg = provider(t, x)
        cur = curvature(g, dg, ddg)
        e = tetrad(g)
        ER, E, B, opt = decompose(to_tetrad(cur["Rlow"], e),
                                  to_tetrad2(cur["Ric"], e),
                                  to_tetrad(cur["C"], e))
        out["plus"].append(opt[axis]["plus"])
        out["minus"].append(opt[axis]["minus"])
    return {k: np.array(v) for k, v in out.items()}

def main():
    res = {}
    Lvals = [0.01, 0.005, 0.0025]
    # --- static control: ray along +z from origin, affine lam = z (static)
    eps = 1e-3
    prov = provider_static(eps)
    lam = np.linspace(0, 0.0105, 211)
    events = [(0.0, np.array([0.0, 0.0, l])) for l in lam]
    O = O_along(prov, events)
    for sgn in ("plus", "minus"):
        D = integrate_jacobi(lam, O[sgn], Lvals)
        res[f"static_{sgn}"] = {str(L): dict(
            q_over_L2=(D[L][0, 0] - D[L][1, 1]) / (2 * L ** 3),
            r_over_L2=(D[L][0, 1] + D[L][1, 0]) / (2 * L ** 3)) for L in Lvals}
    res["static_prediction_q_over_L2"] = -eps / 3
    # --- TT control: vertex at origin, t=0; E_x at vertex from provider
    Aw, kw = 1e-3, 2.0
    prov = provider_TT(Aw, kw)
    g, dg, ddg = prov(0.0, np.zeros(3))
    cur = curvature(g, dg, ddg, linearized_bg=(np.diag([-1., 1, 1, 1]),
                                               np.zeros((4, 4, 4)), np.zeros((4, 4, 4, 4))))
    e = tetrad(g)
    ER, E, B, opt = decompose(to_tetrad(cur["Rlow"], e), to_tetrad2(cur["Ric"], e),
                              to_tetrad(cur["C"], e))
    Ex_vertex = E[0, 0]
    lam = np.linspace(0, 0.0105, 421)
    ev_p = [(l, np.array([0.0, 0.0, l])) for l in lam]     # co-propagating
    ev_m = [(l, np.array([0.0, 0.0, -l])) for l in lam]    # counter
    Op = O_along(prov, ev_p)["plus"]
    Om = O_along(prov, ev_m)["minus"]
    Dp = integrate_jacobi(lam, Op, Lvals)
    Dm = integrate_jacobi(lam, Om, Lvals)
    res["tt_plus"] = {str(L): dict(q_over_L2=(Dp[L][0, 0] - Dp[L][1, 1]) / (2 * L ** 3)) for L in Lvals}
    res["tt_minus"] = {str(L): dict(q_over_L2=(Dm[L][0, 0] - Dm[L][1, 1]) / (2 * L ** 3)) for L in Lvals}
    res["tt_prediction_plus"] = 0.0
    res["tt_prediction_minus_q_over_L2"] = -2 * Ex_vertex / 3
    res["tt_Ex_vertex"] = Ex_vertex
    with open("../outputs/g2536_controls.json", "w") as f:
        json.dump(res, f, indent=1)
    print(json.dumps(res, indent=1))

if __name__ == "__main__":
    main()
