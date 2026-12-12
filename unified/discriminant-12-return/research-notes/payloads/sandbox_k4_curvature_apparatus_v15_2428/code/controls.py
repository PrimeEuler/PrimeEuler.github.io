#!/usr/bin/env python3
"""Gate 2534 controls for curv.py: FLRW background, static harmonic
potential (v15.2400 values), TT plane wave (v15.2424 gate 2531 values).
Analytic metric providers through the SAME curvature code path."""
import sys, json
import numpy as np
sys.path.insert(0, ".")
from curv import (curvature, tetrad, to_tetrad, to_tetrad2, decompose,
                  identity_checks, background_metric, SQ3)

def provider_FLRW(t, x):
    g, dg, ddg, ginv = background_metric(t)
    return g, dg, ddg

def provider_static(eps):
    def f(t, x):
        Phi = eps * (x[0] ** 2 - x[1] ** 2) / 2
        g = np.diag([-1 - 2 * Phi, 1 - 2 * Phi, 1 - 2 * Phi, 1 - 2 * Phi])
        dg = np.zeros((4, 4, 4)); ddg = np.zeros((4, 4, 4, 4))
        dPhi = np.array([eps * x[0], -eps * x[1], 0.0])
        ddPhi = np.diag([eps, -eps, 0.0])
        for i in range(3):
            dg[i + 1, 0, 0] = -2 * dPhi[i]
            for j in range(3):
                dg[i + 1, j + 1, j + 1] = -2 * dPhi[i]
                ddg[i + 1, j + 1, 0, 0] = -2 * ddPhi[i, j]
                for k2 in range(3):
                    ddg[i + 1, j + 1, k2 + 1, k2 + 1] = -2 * ddPhi[i, j] if k2 == 0 else 0.0
        # careful: ddg[alpha,beta,mu,nu]: only spatial derivs of Phi nonzero
        ddg = np.zeros((4, 4, 4, 4))
        for i in range(3):
            for j in range(3):
                ddg[i + 1, j + 1, 0, 0] = -2 * ddPhi[i, j]
                for m in range(3):
                    ddg[i + 1, j + 1, m + 1, m + 1] = -2 * ddPhi[i, j]
        return g, dg, ddg
    return f

def provider_TT(Aw, kw, cross=0.0):
    def f(t, x):
        ph = kw * (x[2] - t)
        c, s = np.cos(ph), np.sin(ph)
        h = np.zeros((3, 3))
        h[0, 0] = Aw * c; h[1, 1] = -Aw * c; h[0, 1] = h[1, 0] = cross * c
        g = np.diag([-1.0, 1.0, 1.0, 1.0])
        for i in range(3):
            for j in range(3):
                g[i + 1, j + 1] += h[i, j]
        dg = np.zeros((4, 4, 4)); ddg = np.zeros((4, 4, 4, 4))
        dh = np.zeros((4, 3, 3))          # dh[alpha, i, j]
        ddh = np.zeros((4, 4, 3, 3))
        base = np.zeros((3, 3)); base[0, 0] = Aw; base[1, 1] = -Aw
        base[0, 1] = base[1, 0] = cross
        dh[0] = base * kw * s             # d_t cos(k(z-t)) = +k sin
        dh[3] = -base * kw * s            # d_z cos(k(z-t)) = -k sin
        ddh[0, 0] = -base * kw * kw * c
        ddh[3, 3] = -base * kw * kw * c
        ddh[0, 3] = ddh[3, 0] = base * kw * kw * c
        for al in range(4):
            for i in range(3):
                for j in range(3):
                    dg[al, i + 1, j + 1] = dh[al, i, j]
                    for be in range(4):
                        ddg[al, be, i + 1, j + 1] = ddh[al, be, i, j]
        return g, dg, ddg
    return f

def analyze(name, provider, t, x, lin_bg=None, extra=None):
    g, dg, ddg = provider(t, x)
    out = curvature(g, dg, ddg, linearized_bg=lin_bg)
    e = tetrad(g)
    Rlow_t = to_tetrad(out["Rlow"], e)
    Ric_t = to_tetrad2(out["Ric"], e)
    C_t = to_tetrad(out["C"], e)
    ER, E, B, opt = decompose(Rlow_t, Ric_t, C_t)
    chk = identity_checks(out["R"], out["Rlow"], out["Ric"], out["C"], g,
                          ginv_trace=(lin_bg[0] if lin_bg is not None else None))
    res = dict(name=name, t=t, x=list(x), Ric_tet=Ric_t.tolist(),
               Rsc=out["Rsc"], ER=ER.tolist(), E=E.tolist(), B=B.tolist(),
               identity=chk,
               max_abs_Rlow=float(np.abs(out["Rlow"]).max()),
               opt={k: dict(trace_plus=v["trace_plus"], trace_minus=v["trace_minus"],
                            Ric_ll=v["Ric_ll"],
                            even=v["even"].tolist(), odd=v["odd"].tolist())
                    for k, v in opt.items()})
    if extra:
        extra(res, out, Rlow_t, Ric_t, C_t)
    return res

results = []
# ---- FLRW control: expect Ric_tet = diag(0, 2/t^2, 2/t^2, 2/t^2), Weyl = 0
for t in (1.0, 1.04):
    r = analyze(f"FLRW t={t}", provider_FLRW, t, np.zeros(3))
    r["expected_Ric_diag"] = [0.0, 2 / t ** 2, 2 / t ** 2, 2 / t ** 2]
    r["Ric_diag_err"] = float(np.abs(np.diag(r["Ric_tet"]) - r["expected_Ric_diag"]).max())
    r["max_abs_Weyl"] = float(np.abs(np.array(r["E"])).max())
    results.append(r)
# ---- static harmonic: expect R_xzxz = 2 eps, R_yzyz = -2 eps (v15.2400),
#      Ricci ~ O(eps^2) full / 0 linearized
eps = 1e-3
eta = (np.diag([-1.0, 1, 1, 1]), np.zeros((4, 4, 4)), np.zeros((4, 4, 4, 4)))
for mode, lb in (("full", None), ("linearized", eta)):
    def ex(res, out, Rlow_t, Ric_t, C_t, mode=mode):
        res["R_xzxz"] = float(Rlow_t[1, 3, 1, 3])
        res["R_yzyz"] = float(Rlow_t[2, 3, 2, 3])
        res["max_abs_Ric"] = float(np.abs(Ric_t).max())
    r = analyze(f"static {mode}", provider_static(eps), 1.0,
                np.array([.3, .4, .2]), lin_bg=lb, extra=ex)
    r["eps"] = eps
    results.append(r)
# ---- TT wave along +z: Ricci=0, Weyl=Riemann; 2531: B_xy = E_x = -E_y,
#      q_+ = 0, q_- = -2 L^2 E_x / 3 (leading; here compare O coefficients)
Aw, kw = 1e-3, 2.0
def exTT(res, out, Rlow_t, Ric_t, C_t):
    res["max_abs_Ric"] = float(np.abs(Ric_t).max())
    res["Bxy_over_Ex"] = float(res["B"][0][1] / res["E"][0][0]) if res["E"][0][0] != 0 else None
    res["Ey_over_Ex"] = float(res["E"][1][1] / res["E"][0][0]) if res["E"][0][0] != 0 else None
    res["ER_minus_E_max"] = float(np.abs(np.array(res["ER"]) - np.array(res["E"])).max())
r = analyze("TT wave", provider_TT(Aw, kw), 1.0, np.array([.1, .2, .3]),
            lin_bg=eta, extra=exTT)
results.append(r)
# TT full (nonlinear) for comparison of O(Aw^2) Ricci leakage
r = analyze("TT wave full", provider_TT(Aw, kw), 1.0, np.array([.1, .2, .3]),
            extra=exTT)
results.append(r)

with open("../outputs/controls.json", "w") as f:
    json.dump(results, f, indent=1)
for r in results:
    line = {k: r[k] for k in r if k in ("name", "Ric_diag_err", "max_abs_Weyl",
            "R_xzxz", "R_yzyz", "max_abs_Ric", "Bxy_over_Ex", "Ey_over_Ex",
            "ER_minus_E_max", "Rsc")}
    line["identity_max"] = max(r["identity"].values())
    print(json.dumps(line))
print("CONTROLS DONE")
