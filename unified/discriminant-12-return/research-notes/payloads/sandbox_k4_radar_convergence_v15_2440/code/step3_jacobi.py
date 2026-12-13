# Step 3 (v15.2436 request): Jacobi stage at vertex t_i = 1.02,
# adapted from the gate-2536 code (jacobi_ref.py). Changes: rays
# emanate from (1.02, CENTER): chi = sqrt(3) ln(t/1.02),
# lambda = (t^2 - 1.02^2)/2; curvature along rays in BOTH full
# and linearized modes; run nt=81, tf=1.04.
#!/usr/bin/env python3
"""Gate 2536, Jacobi stage: opposite vertex screen bundles on the
frozen v15.1347 metric, integrated from independently evaluated
curvature along background rays (Born evaluation, stated).

Method: RayCollector samples fields + spatial derivatives at the six
background ray points X = CENTER +/- e_k sqrt(3) ln t at every RK
step of a short run (tf = 1.01, nt = 101). Fixed-x time derivatives
are recovered from along-ray field series via
d/dt|_x = d/dt|_ray - v d_k, v = +/-(sqrt(3)/t) along the ray axis.
Curvature (linearized-in-h, background-covariant) at ray events ->
optical O_pm in the slice tetrad at each event (screen legs from the
slice frame; frame rotation enters q at O(L^3), beyond the leading
coefficient extracted by the L-fit). Affine parameter from the
background: lambda = (t^2 - 1)/2, dt/dlambda = 1/t,
O_affine = (dt/dlambda)^2 O_unit. Jacobi D'' = -O D, D(0) = 0,
D'(0) = I by RK4 with O splined in lambda. q(L) at
L = .01, .005, .0025; q(L)/L^2 extrapolated to L -> 0.
The amp = 0 run (identical preparation) is the background
subtraction control: its q must vanish by isotropy.

NOT included (explicit blocker, stated in the ledger return): Fermi
mirror preparation + null-shooting radar. That stage needs the
metric and derivatives at arbitrary (t, x) along adaptively
integrated photon/mirror worldlines -- a spacetime interpolator over
the full Fourier coefficient history. The frozen runner emits state
only on its RK slices; building that interpolator is the
memory-heavy path the handoff warns about. The verified stages
returned instead: local curvature (2534), local free coefficient
T_free (2535), and this finite-length Jacobi integration."""
import json, os, sys, time
import numpy as np
from scipy.interpolate import CubicSpline
sys.path.insert(0, ".")
sys.path.insert(0, "../src")
import runner_core
from curv import (curvature, tetrad, to_tetrad, to_tetrad2, decompose,
                  background_metric, background_gamma, CENTER, SQ3, HSLOT)

NF = 11
SLOT = {(i, j): s for s, (i, j) in enumerate(HSLOT)}

class RayCollector:
    def __init__(self, grid_out):
        self.grid_out = grid_out
        self.ready = False
        self.steps = []
        self.max_imag = 0.0

    def _init(self):
        self.qf = [self.grid_out["q"][j].ravel() for j in range(3)]
        self.ready = True

    def __call__(self, t, phi, psi, Bv, h0, hom_u, sh0):
        if not self.ready:
            self._init()
        fields = [phi.ravel(), psi.ravel()] + [Bv[i].ravel() for i in range(3)] \
            + [h0[a, b].ravel() for (a, b) in HSLOT]
        chi = SQ3 * np.log(t / TI)
        rec = {"t": float(t), "hom_u": float(hom_u),
               "sh": [float(v) for v in sh0], "rays": {}}
        for k in range(3):
            for sgn in (+1, -1):
                X = CENTER.copy(); X[k] += sgn * chi
                phase = np.exp(1j * sum(self.qf[j] * X[j] for j in range(3)))
                F0 = np.empty(NF); F1 = np.empty((NF, 3)); F2 = np.empty((NF, 6))
                for fi, c in enumerate(fields):
                    v0 = np.dot(c, phase); F0[fi] = v0.real
                    self.max_imag = max(self.max_imag, abs(v0.imag))
                    for a in range(3):
                        F1[fi, a] = np.dot(c * (1j * self.qf[a]), phase).real
                    for s, (a, b) in enumerate(HSLOT):
                        F2[fi, s] = np.dot(c * (-self.qf[a] * self.qf[b]), phase).real
                rec["rays"][f"{k}{'+' if sgn > 0 else '-'}"] = (F0, F1, F2)
        self.steps.append(rec)

def sym3(vec6):
    M = np.zeros((3, 3))
    for s, (i, j) in enumerate(HSLOT):
        M[i, j] = M[j, i] = vec6[s]
    return M

def assemble(F0, F1, F2, dF0, dF1, ddF0, t, hom, dthom, ddthom, sh, dtsh, ddtsh):
    """Full (g, dg, ddg) at one ray event from field samples and their
    fixed-x time derivatives (dF0 = d_t F0, dF1 = d_t F1, ddF0 = d_t^2 F0)."""
    a_ = t / SQ3; adot = 1.0 / SQ3
    phi, psi = F0[0], F0[1]
    Bv = F0[2:5]; hh = sym3(F0[5:])
    d_phi = F1[0]; d_psi = F1[1]; d_Bv = F1[2:5]
    d_hh = np.zeros((3, 3, 3))          # [deriv, i, j]
    dd_hh = np.zeros((6, 3, 3))         # [slot, i, j]
    dd_phi = sym3(F2[0]); dd_psi = sym3(F2[1]); dd_Bv = np.array([sym3(F2[2 + i]) for i in range(3)])
    for s, (i, j) in enumerate(HSLOT):
        for a1 in range(3):
            d_hh[a1, i, j] = d_hh[a1, j, i] = F1[5 + s, a1]
        dd_hh[s] = sym3(F2[5 + s])
    dt_phi, dt_psi = dF0[0], dF0[1]
    dt_Bv = dF0[2:5]; dt_hh = sym3(dF0[5:])
    dt_dphi = dF1[0]; dt_dBv = dF1[2:5]
    dt_dhh = np.zeros((3, 3, 3))
    for s, (i, j) in enumerate(HSLOT):
        for a1 in range(3):
            dt_dhh[a1, i, j] = dt_dhh[a1, j, i] = dF1[5 + s, a1]
    ddt_phi, ddt_psi = ddF0[0], ddF0[1]
    ddt_Bv = ddF0[2:5]; ddt_hh = sym3(ddF0[5:])

    def H_of(v_psi, v_hh, v_hom, v_sh):
        H = -2 * v_psi * np.eye(3) + v_hh
        for i in range(3):
            H[i, i] += 2 * v_hom + 2 * v_sh[i]
        return H
    H = H_of(psi, hh, hom, sh)
    dtH = H_of(dt_psi, dt_hh, dthom, dtsh)
    ddtH = H_of(ddt_psi, ddt_hh, ddthom, ddtsh)
    dH = np.array([H_of(d_psi[a1], d_hh[a1], 0.0, np.zeros(3)) for a1 in range(3)])
    dt_dH = np.array([H_of(dF1[1, a1], dt_dhh[a1], 0.0, np.zeros(3)) for a1 in range(3)])
    ddH = np.zeros((3, 3, 3, 3))        # [a, b, i, j]: H_,ab = -2 psi_,ab I + hh_,ab
    for s, (a1, b1) in enumerate(HSLOT):
        M = -2 * dd_psi[a1, b1] * np.eye(3) + dd_hh[s]
        ddH[a1, b1] = ddH[b1, a1] = M

    g = np.zeros((4, 4)); dg = np.zeros((4, 4, 4)); ddg = np.zeros((4, 4, 4, 4))
    g[0, 0] = -1 - 2 * phi
    dg[0, 0, 0] = -2 * dt_phi
    ddg[0, 0, 0, 0] = -2 * ddt_phi
    for a1 in range(3):
        dg[a1 + 1, 0, 0] = -2 * d_phi[a1]
        ddg[0, a1 + 1, 0, 0] = ddg[a1 + 1, 0, 0, 0] = -2 * dt_dphi[a1]
        ddg[a1 + 1, a1 + 1, 0, 0] = -2 * dd_phi[a1, a1]
        for b1 in range(3):
            ddg[a1 + 1, b1 + 1, 0, 0] = -2 * dd_phi[a1, b1]
    for i in range(3):
        g[0, i + 1] = g[i + 1, 0] = -a_ * Bv[i]
        dg[0, 0, i + 1] = dg[0, i + 1, 0] = -adot * Bv[i] - a_ * dt_Bv[i]
        ddg[0, 0, 0, i + 1] = ddg[0, 0, i + 1, 0] = -a_ * ddt_Bv[i] - 2 * adot * dt_Bv[i]
        for a1 in range(3):
            dg[a1 + 1, 0, i + 1] = dg[a1 + 1, i + 1, 0] = -a_ * d_Bv[i, a1]
            val = -adot * d_Bv[i, a1] - a_ * dt_dBv[i, a1]
            ddg[0, a1 + 1, 0, i + 1] = ddg[a1 + 1, 0, 0, i + 1] = val
            ddg[0, a1 + 1, i + 1, 0] = ddg[a1 + 1, 0, i + 1, 0] = val
            for b1 in range(3):
                ddg[a1 + 1, b1 + 1, 0, i + 1] = -a_ * dd_Bv[i, a1, b1]
                ddg[a1 + 1, b1 + 1, i + 1, 0] = -a_ * dd_Bv[i, a1, b1]
    for i in range(3):
        for j in range(3):
            g[i + 1, j + 1] = a_ * a_ * ((1.0 if i == j else 0.0) + H[i, j])
            dg[0, i + 1, j + 1] = 2 * a_ * adot * ((1.0 if i == j else 0.0) + H[i, j]) + a_ * a_ * dtH[i, j]
            ddg[0, 0, i + 1, j + 1] = 2 * adot * adot * ((1.0 if i == j else 0.0) + H[i, j]) \
                + 4 * a_ * adot * dtH[i, j] + a_ * a_ * ddtH[i, j]
            for a1 in range(3):
                dg[a1 + 1, i + 1, j + 1] = a_ * a_ * dH[a1, i, j]
                ddg[0, a1 + 1, i + 1, j + 1] = ddg[a1 + 1, 0, i + 1, j + 1] = \
                    2 * a_ * adot * dH[a1, i, j] + a_ * a_ * dt_dH[a1, i, j]
                for b1 in range(3):
                    ddg[a1 + 1, b1 + 1, i + 1, j + 1] = a_ * a_ * ddH[a1, b1, i, j]
    return g, dg, ddg

TI = 1.02

def ray_optical(col, k, sgn, mode="full"):
    key = f"{k}{'+' if sgn > 0 else '-'}"
    steps = [s for s in col.steps if s["t"] >= TI - 1e-12]
    ts = np.array([s["t"] for s in steps])
    F0s = np.array([s["rays"][key][0] for s in steps])
    F1s = np.array([s["rays"][key][1] for s in steps])
    F2s = np.array([s["rays"][key][2] for s in steps])
    homs = np.array([s["hom_u"] for s in steps])
    shs = np.array([s["sh"] for s in steps])
    v = sgn * SQ3 / ts
    def d_ray(Y):
        return np.gradient(Y, ts, axis=0, edge_order=2)
    dF0 = d_ray(F0s) - v[:, None] * F1s[:, :, k]
    slot_ak = [SLOT[(min(a, k), max(a, k))] for a in range(3)]
    dF1 = d_ray(F1s) - v[:, None, None] * F2s[:, :, slot_ak]
    ddF0 = d_ray(dF0) - v[:, None] * dF1[:, :, k]
    dhom = d_ray(homs); dsh = d_ray(shs)
    ddhom = d_ray(dhom); ddsh = d_ray(dsh)
    lam = (ts ** 2 - TI ** 2) / 2
    Oser = []
    for j in range(len(ts)):
        t = ts[j]
        g, dg, ddg = assemble(F0s[j], F1s[j], F2s[j], dF0[j], dF1[j], ddF0[j],
                              t, homs[j], dhom[j], ddhom[j], shs[j], dsh[j], ddsh[j])
        gb, dgb, ddgb, ginvb = background_metric(t)
        GamBG, Rbg = background_gamma(t)
        if mode == "lin":
            cur = curvature(g, dg, ddg,
                            linearized_bg=(ginvb, dgb, ddgb, GamBG, Rbg))
        else:
            cur = curvature(g, dg, ddg)
        e = tetrad(g)
        ER, E, B, opt = decompose(to_tetrad(cur["Rlow"], e),
                                  to_tetrad2(cur["Ric"], e),
                                  to_tetrad(cur["C"], e))
        Oser.append(opt["xyz"[k]]["plus" if sgn > 0 else "minus"] / t ** 2)
    return lam, np.array(Oser)

def integrate_jacobi(lam, O, Lvals, nsteps=4000):
    spl = [[CubicSpline(lam, O[:, i, j]) for j in range(2)] for i in range(2)]
    def Ofun(l):
        return np.array([[spl[0][0](l), spl[0][1](l)], [spl[1][0](l), spl[1][1](l)]])
    Lmax = max(Lvals)
    ls = np.linspace(0, Lmax, nsteps + 1)
    D = np.zeros((2, 2)); Dp = np.eye(2)
    res = {}
    targets = sorted(Lvals)
    for i in range(nsteps):
        l0, l1 = ls[i], ls[i + 1]; h = l1 - l0
        def acc(l, Dm):
            return -Ofun(l) @ Dm
        k1v = Dp;                 k1a = acc(l0, D)
        k2v = Dp + h / 2 * k1a;   k2a = acc(l0 + h / 2, D + h / 2 * k1v)
        k3v = Dp + h / 2 * k2a;   k3a = acc(l0 + h / 2, D + h / 2 * k2v)
        k4v = Dp + h * k3a;       k4a = acc(l1, D + h * k3v)
        D = D + h * (k1v + 2 * k2v + 2 * k3v + k4v) / 6
        Dp = Dp + h * (k1a + 2 * k2a + 2 * k3a + k4a) / 6
        for L in targets:
            if abs(l1 - L) < h / 2:
                res[L] = D.copy()
    return res

def run_field(tag, N, amp, nt=49, tf=1.03):
    path = f"../outputs/step3_{tag}.json"
    if os.path.exists(path):
        print(f"[{tag}] checkpoint hit"); return json.load(open(path))
    grid_out = {}
    col = RayCollector(grid_out)
    t0 = time.time()
    row = runner_core.run(N, nt=nt, tf=tf, amplitude=amp, on_step=col,
                          grid_out=grid_out)
    Lvals = [0.01, 0.005, 0.0025]
    out = {"tag": tag, "N": N, "nt": nt, "tf": tf, "amplitude": amp,
           "parent_row": {k2: (float(v) if isinstance(v, float) else v)
                          for k2, v in row.items()},
           "collector_max_imag": col.max_imag, "axes": {}}
    for k in range(3):
        for sgn in (+1, -1):
            for mode in ("full", "lin"):
                lam, O = ray_optical(col, k, sgn, mode=mode)
                res = integrate_jacobi(lam, O, Lvals)
                q = {}
                for L in Lvals:
                    D = res[L]
                    q[str(L)] = dict(
                        D=D.tolist(),
                        q=(D[0, 0] - D[1, 1]) / (2 * L),
                        r=(D[0, 1] + D[1, 0]) / (2 * L),
                        q_over_L2=(D[0, 0] - D[1, 1]) / (2 * L ** 3),
                        r_over_L2=(D[0, 1] + D[1, 0]) / (2 * L ** 3))
                out["axes"][f"{'xyz'[k]}_{'plus' if sgn > 0 else 'minus'}_{mode}"] = q
    out["wall_secs"] = time.time() - t0
    with open(path, "w") as f:
        json.dump(out, f, indent=1)
    print(f"[{tag}] wrote {path} ({out['wall_secs']:.1f}s)")
    return out

if __name__ == "__main__":
    jobs = {"bg": (32, 0.0), "field": (32, 0.1)}
    for tag in (sys.argv[1:] or list(jobs)):
        N, amp = jobs[tag]
        run_field(tag, N, amp)
    print("JACOBI RUNS DONE")
