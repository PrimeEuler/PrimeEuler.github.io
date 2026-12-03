#!/usr/bin/env python3
"""Probe #2 driver: AM/GM defect as a function of cutting-plane tilt.
Stages (argv[1]): checks | duck | sweep | quality | qary | all
Checkpoints into results2.json after every stage and every instance.
Halts (exit 3) on any failed semantic gate."""
import json, math, sys, time
import numpy as np
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, "/home/hatch/.local/lib/python3.12/site-packages")
import amgm_lib as L1
import tilt_lib as T

OUT = HERE / "results2.json"
Q = 3329
SIGMA = 10

state = json.loads(OUT.read_text()) if OUT.exists() else {}


def save():
    OUT.write_text(json.dumps(state, indent=1, default=float))


def gate(cond, msg):
    if not cond:
        print("GATE FAIL:", msg, flush=True)
        save()
        sys.exit(3)


# ------------------------------------------------------------------ checks

def stage_checks():
    rng = np.random.default_rng(42)
    rep = {}
    # 1) SVD path vs direct Gram path, n=16 gaussian
    B = L1.gaussian_int_basis(16, SIGMA, rng).astype(float)
    _, s, Vt = np.linalg.svd(B)
    worst = 0.0
    for _ in range(8):
        u = T.haar_unit(rng, 16)
        d1, _, smin = T.tilt_defect(s, Vt, u)
        d2, _ = T.tilt_defect_direct(B, u)
        worst = max(worst, abs(d1 - d2))
        gate(smin < 1e-8 * s[0], f"smallest tilted singular value {smin}")
        gate(d1 > -1e-9, f"D(u) negative {d1}")
    rep["svd_vs_direct_maxdiff"] = worst
    gate(worst < 1e-8, f"SVD vs direct path diff {worst}")
    # 2) truncation identities at principal directions
    d_top, _, _ = T.tilt_defect(s, Vt, Vt[0])
    d_bot, _, _ = T.tilt_defect(s, Vt, Vt[-1])
    e_top = abs(d_top - T.defect_from_eigs(s[1:] ** 2))
    e_bot = abs(d_bot - T.defect_from_eigs(s[:-1] ** 2))
    rep["trunc_top_err"] = e_top
    rep["trunc_bot_err"] = e_bot
    gate(e_top < 1e-9 and e_bot < 1e-9, f"truncation identity errs {e_top} {e_bot}")
    # 3) basis-dependence scope check + the CORRECT product identity:
    #    prod(nonzero eigs of B P B^T) = det(B)^2 * u^T (B^T B)^{-1} u,
    #    per basis (matrix determinant lemma). D(u) itself is basis-dependent
    #    (recorded as a scope fact, not gated).
    B32 = L1.gaussian_int_basis(32, SIGMA, np.random.default_rng(7))
    Br = L1.fpylll_reduce(B32).astype(float)
    _, s1, Vt1 = np.linalg.svd(B32.astype(float))
    _, s2, Vt2 = np.linalg.svd(Br)
    rng3 = np.random.default_rng(3)
    dD, prod_err = 0.0, 0.0
    for _ in range(8):
        u = T.haar_unit(rng3, 32)
        _, e1, _ = T.tilt_defect(s1, Vt1, u)
        _, e2, _ = T.tilt_defect(s2, Vt2, u)
        dD = max(dD, abs(T.defect_from_eigs(e1) - T.defect_from_eigs(e2)))
        for Bx, ex in ((B32.astype(float), e1), (Br, e2)):
            pred = (abs(np.linalg.det(Bx)) ** 2
                    * float(u @ np.linalg.inv(Bx.T @ Bx) @ u))
            prod_err = max(prod_err,
                           abs(np.log(ex).sum() - np.log(pred)))
    rep["basis_scope_max_dD_raw_vs_reduced"] = dD
    rep["prod_identity_max_logerr"] = prod_err
    gate(prod_err < 1e-7, f"product identity log err {prod_err}")
    state["checks"] = rep
    save()
    print("checks OK:", rep, flush=True)


# ------------------------------------------------------------------ duck

def stage_duck():
    rep = {}
    # (b) D(i) = 0
    rep["D_at_i"] = T.d_of_tau(1j)
    gate(abs(rep["D_at_i"]) < 1e-12, f"D(i) = {rep['D_at_i']}")
    # hexagonal point, analytic prediction (1/2) log(4/3)
    tau_hex = 0.5 + 1j * math.sqrt(3) / 2
    rep["D_hex"] = T.d_of_tau(tau_hex)
    rep["D_hex_pred"] = 0.5 * math.log(4.0 / 3.0)
    gate(abs(rep["D_hex"] - rep["D_hex_pred"]) < 1e-10,
         f"D(hex) {rep['D_hex']} vs pred {rep['D_hex_pred']}")
    rep["D_hex_conj_rep"] = T.d_of_tau(-0.5 + 1j * math.sqrt(3) / 2)
    # (a) SL(2,Z) invariance
    taus = [1.3j, 0.2 + 1.1j, -0.4 + 1.7j, tau_hex, 0.1 + 2.3j]
    mats = [(1, 1, 0, 1), (0, -1, 1, 0), (1, 0, 1, 1), (2, 1, 1, 1),
            (1, -2, 0, 1), (3, 1, 2, 1), (0, -1, 1, 1)]
    worst = 0.0
    for tau in taus:
        d0 = T.d_of_tau(tau)
        for (a, b, c, d) in mats:
            tp = (a * tau + b) / (c * tau + d)
            if tp.imag < 0:
                tp = tp.conjugate()
            worst = max(worst, abs(T.d_of_tau(tp) - d0))
    rep["sl2z_max_dev"] = worst
    gate(worst < 1e-9, f"SL(2,Z) invariance dev {worst}")
    # grid over fundamental domain
    grid = []
    for re in np.linspace(-0.5, 0.5, 41):
        for im in np.linspace(0.55, 2.5, 40):
            tau = re + 1j * im
            if abs(tau) >= 1.0 - 1e-12:
                grid.append((float(re), float(im), T.d_of_tau(tau)))
    vals = np.array([g[2] for g in grid])
    rep["grid_n"] = len(grid)
    rep["grid_D_min"] = float(vals.min())
    rep["grid_D_max"] = float(vals.max())
    argmin = grid[int(vals.argmin())]
    rep["grid_argmin_tau"] = [argmin[0], argmin[1]]
    # boundary arcs: |tau| = 1, angle 60..120 deg
    arc = []
    for deg in np.linspace(60, 120, 25):
        tau = np.exp(1j * math.radians(float(deg)))
        arc.append((float(deg), T.d_of_tau(tau)))
    rep["arc_abs1"] = arc
    # vertical boundaries Re = +-1/2
    vert = []
    for im in np.linspace(math.sqrt(3) / 2, 2.5, 18):
        vert.append((float(im), T.d_of_tau(0.5 + 1j * float(im)),
                     T.d_of_tau(-0.5 + 1j * float(im))))
    rep["vert_half"] = vert
    # cusp samples
    rep["cusp"] = [(float(im), T.d_of_tau(1j * float(im)))
                   for im in (1.0, 1.5, 2.0, 3.0, 5.0, 8.0)]
    state["duck"] = rep
    save()
    print("duck OK: D(i)=%.2e D(hex)=%.12f sl2z=%.2e grid[%.4f, %.4f]" %
          (rep["D_at_i"], rep["D_hex"], worst, rep["grid_D_min"],
           rep["grid_D_max"]), flush=True)


# ------------------------------------------------------------------ sweep

def build_instance(family, n, seed):
    rng = np.random.default_rng(10_000 * n + seed)
    if family == "gaussian":
        B = L1.gaussian_int_basis(n, SIGMA, rng)
        A = None
    else:
        B, A = L1.qary_basis(n // 2, Q, rng)
    return B, A, rng


def dual_shortest_dir(family, B, A):
    n = B.shape[0]
    if family == "qary":
        M = L1.qary_dual_int_basis(n // 2, Q, A)
        R = L1.fpylll_reduce(M)
        norms = [float(np.sqrt(sum(float(x) ** 2 for x in row))) for row in R]
        v = np.array([float(x) for x in R[int(np.argmin(norms))]])
    else:
        D = np.linalg.inv(B.astype(float)).T
        R = L1.float_lll(D)
        norms = np.sqrt((R ** 2).sum(axis=1))
        v = R[int(np.argmin(norms))]
    return v / np.linalg.norm(v)


def sweep_instance(family, n, seed, K):
    B, A, rng = build_instance(family, n, seed)
    Bf = B.astype(float)
    _, s, Vt = np.linalg.svd(Bf)
    untilted = T.defect_from_eigs(s ** 2)
    tilts_rng = np.random.default_rng(555_000 + 10_000 * n + seed)
    Ds = np.empty(K)
    us = []
    for i in range(K):
        u = T.haar_unit(tilts_rng, n)
        us.append(u)
        Ds[i], _, smin = T.tilt_defect(s, Vt, u)
        gate(smin < 1e-7 * s[0], f"{family} n={n} seed={seed} smin {smin}")
        gate(Ds[i] > -1e-9, f"D(u) negative {Ds[i]}")
    imin = int(np.argmin(Ds))
    u_star = us[imin]
    # structured directions
    Bred = L1.fpylll_reduce(B)
    b1 = Bred[0].astype(float)
    b1dir = b1 / np.linalg.norm(b1)
    dualdir = dual_shortest_dir(family, B, A)
    top, bot = Vt[0], Vt[-1]
    structured = {}
    for name, u in [("b1", b1dir), ("dual", dualdir), ("top", top),
                    ("bot", bot)]:
        d, _, _ = T.tilt_defect(s, Vt, u)
        structured[name] = dict(
            D=float(d),
            pct=float(100.0 * (Ds < d).mean()),
            cos_star=float(abs(u_star @ u)))
    # coordinate axes
    axD = []
    for i in range(n):
        e = np.zeros(n); e[i] = 1.0
        d, _, _ = T.tilt_defect(s, Vt, e)
        axD.append(float(d))
    axD = np.array(axD)
    # internal null for |cos(u*, target)|: non-argmin random tilts
    null_idx = [i for i in range(K) if i != imin][:32]
    null_cos = {}
    for name, u in [("b1", b1dir), ("dual", dualdir), ("top", top),
                    ("bot", bot)]:
        null_cos[name] = [float(abs(us[i] @ u)) for i in null_idx]
    # truncation identity re-check on this instance
    dt_, _, _ = T.tilt_defect(s, Vt, top)
    db_, _, _ = T.tilt_defect(s, Vt, bot)
    trunc_err = max(abs(dt_ - T.defect_from_eigs(s[1:] ** 2)),
                    abs(db_ - T.defect_from_eigs(s[:-1] ** 2)))
    gate(trunc_err < 1e-8, f"trunc err {trunc_err} {family} {n} {seed}")
    rec = dict(family=family, n=n, seed=seed, K=K,
               untilted_D=float(untilted),
               tilt_mean=float(Ds.mean()), tilt_sd=float(Ds.std()),
               tilt_min=float(Ds.min()), tilt_max=float(Ds.max()),
               tilt_Ds=[float(x) for x in Ds],
               u_star=[float(x) for x in u_star],
               structured=structured,
               axes=dict(mean=float(axD.mean()), sd=float(axD.std()),
                         min=float(axD.min()), max=float(axD.max()),
                         argmin=int(np.argmin(axD)), argmax=int(np.argmax(axD))),
               null_cos=null_cos, trunc_err=float(trunc_err))
    return rec


def stage_sweep():
    cells = []
    for family in ("gaussian", "qary"):
        for n in (16, 32, 64):
            for seed in (0, 1, 2, 3):
                cells.append((family, n, seed, 256))
        cells.append((family, 128, 0, 128))
    done = {(r["family"], r["n"], r["seed"]) for r in state.get("sweep", [])}
    state.setdefault("sweep", [])
    for (family, n, seed, K) in cells:
        if (family, n, seed) in done:
            continue
        t0 = time.time()
        rec = sweep_instance(family, n, seed, K)
        rec["seconds"] = time.time() - t0
        state["sweep"].append(rec)
        save()
        print(f"sweep {family} n={n} seed={seed}: untilted {rec['untilted_D']:.4f} "
              f"tilt mean {rec['tilt_mean']:.4f} sd {rec['tilt_sd']:.4f} "
              f"min {rec['tilt_min']:.4f} ({rec['seconds']:.1f}s)", flush=True)


# ------------------------------------------------------------------ quality
# Projected-lattice quality rho(u) exists ONLY for rational tilts (the
# projected span is otherwise dense in u-perp; no lattice, no shortest
# vector). Rational tilts are handled by the adapted-basis exact route;
# irrational tilts get a rationality certificate + a rounding-scale drift
# demonstration showing the rationalized surrogate is an artifact.

def dual_exact_frac(family, B, A):
    """Shortest dual vector as an exact Fraction row (ambient)."""
    from fractions import Fraction
    from sympy import Matrix, Rational
    n = B.shape[0]
    if family == "qary":
        M = L1.qary_dual_int_basis(n // 2, Q, A)
        R = L1.fpylll_reduce(M)
        norms = [float(np.sqrt(sum(float(x) ** 2 for x in row))) for row in R]
        r = R[int(np.argmin(norms))]
        return [Fraction(int(x), Q) for x in r]
    Bf = B.astype(float)
    D = np.linalg.inv(Bf).T
    R = L1.float_lll(D)
    norms = np.sqrt((R ** 2).sum(axis=1))
    d = R[int(np.argmin(norms))]
    m = np.round(d @ Bf.T)
    resid = float(np.abs(m @ np.linalg.inv(Bf).T - d).max())
    gate(resid < 1e-6, f"dual combo recovery resid {resid}")
    Bq = Matrix([[Rational(int(x)) for x in row] for row in B])
    dex = Matrix([[int(x) for x in m]]) * Bq.inv().T
    return [Fraction(int(x.p), int(x.q)) for x in dex]


def entry_from_ex(ex):
    """Standard quality entry from an exact projected basis dict.
    det(Lambda_u) = det(L)/||v|| is exact on these routes; the float
    Gram det of the exact basis is recorded against it as an independent
    check (gram_det_rel_diff, gated in stage_quality when the basis is
    float-conditioned).

    Route history (2026-12-02, all diagnosed numerically): the
    nullspace-frame route's (F^T F)^{-1} denominators explode
    combinatorially; HNF of the singular square generator matrix returns
    a wrong basis; rounding projected generators in an orthonormal frame
    destroys the lattice outright (fake det ~1e-150 -- frame coordinates
    are irrational even for rational tilts); the xgcd-completion adapted
    route is exact and fast at n<=16 / q-ary but its completion entries
    grow exponentially and it did not finish the Gaussian n=32 dual in
    >9 min. Production routes: b1 tilt from the reduced basis itself,
    dual tilt from the tied primal basis (tilt_lib)."""
    gram_rel = None
    ref = ex["det_formula"] if ex["det_formula"] is not None \
        else ex["det_proj"]
    if ex["gram_det_float"] > 0:
        gram_rel = float(abs(ex["gram_det_float"] - ref) / ref)
    rho, b1p = T.rho_from_exact_basis(ex)
    return dict(rho=rho, b1_proj=b1p, det_proj=ex["det_proj"],
                gram_det_rel_diff=gram_rel, z=ex["z"],
                vnorm=ex["vnorm"],
                basis_cond=float(np.linalg.cond(ex["basis_float"])))


def fast_inv(Mq):
    """Exact inverse of a sympy Rational matrix via DomainMatrix over
    QQ. Matrix.inv()'s Gauss-Jordan is catastrophically slow on dense
    integer matrices at n=32 (>8 min, killed twice on 2026-12-02);
    the DomainMatrix path took 0.2 s on the same matrix and passed an
    exact B * B^{-1} = I check."""
    from sympy.polys.matrices import DomainMatrix
    return DomainMatrix.from_Matrix(Mq).to_field().inv().to_Matrix()


def dual_reduced_frac(family, B, A):
    """Exact reduced dual basis (rows of Fractions), shortest index,
    and the INTEGER tied primal basis Btie (<Dred_i, Btie_k> = delta).
    Btie is built from integer matrices only: Gaussian Dmat = M B^{-T}
    with M the (unimodular) combo matrix, so Btie = M^{-T} B; q-ary
    Dmat = R/q with R the fpylll-reduced integer dual basis, so
    Btie = q (R^{-1})^T."""
    from fractions import Fraction
    from sympy import Matrix, Rational
    n = B.shape[0]
    Bq = Matrix([[Rational(int(x)) for x in row] for row in B])
    if family == "qary":
        M = L1.qary_dual_int_basis(n // 2, Q, A)
        R = L1.fpylll_reduce(M)
        rows = [[Fraction(int(x), Q) for x in row] for row in R]
        Rq = Matrix([[int(x) for x in row] for row in R])
        Btie = Q * (fast_inv(Rq)).T
    else:
        Bf = B.astype(float)
        D = np.linalg.inv(Bf).T
        R = L1.float_lll(D)
        BinvT = fast_inv(Bq).T
        rows = []
        combos = []
        worst = 0.0
        for r in R:
            m = np.round(r @ Bf.T)
            combos.append([int(x) for x in m])
            worst = max(worst, float(np.abs(m @ D - r).max()))
            dex = Matrix([[int(x) for x in m]]) * BinvT
            rows.append([Fraction(int(x.p), int(x.q)) for x in dex])
        gate(worst < 1e-6, f"dual basis combo recovery resid {worst}")
        Btie = (fast_inv(Matrix(combos))).T * Bq
    assert all(x.q == 1 for x in Btie), "tied basis not integral"
    Btie_i = [[int(x) for x in Btie.row(i)] for i in range(n)]
    norms = [float(np.sqrt(sum(float(x) ** 2 for x in row)))
             for row in rows]
    return rows, int(np.argmin(norms)), Btie_i


def stage_quality():
    from fractions import Fraction
    cells = ([("gaussian", 16, s) for s in (0, 1)]
             + [("qary", 16, s) for s in (0, 1)]
             + [("qary", 32, s) for s in (0, 1)]
             + [("gaussian", 32, s) for s in (0, 1)])
    state.setdefault("quality", [])
    done = {(r["family"], r["n"], r["seed"]) for r in state["quality"]}
    sweep_by = {(r["family"], r["n"], r["seed"]): r for r in state["sweep"]}
    for (family, n, seed) in cells:
        if (family, n, seed) in done:
            continue
        B, A, _ = build_instance(family, n, seed)
        Bf = B.astype(float)
        _, s, Vt = np.linalg.svd(Bf)
        sw = sweep_by[(family, n, seed)]
        Ds = np.array(sw["tilt_Ds"])
        tilts_rng = np.random.default_rng(555_000 + 10_000 * n + seed)
        us = [T.haar_unit(tilts_rng, n) for _ in range(len(Ds))]
        med_i = int(np.argsort(Ds)[len(Ds) // 2])
        Bred = L1.fpylll_reduce(B)
        b1v = Bred[0]
        b1dir = b1v.astype(float) / np.linalg.norm(b1v.astype(float))
        dualdir = dual_shortest_dir(family, B, A)
        cand = dict(u_star=np.array(sw["u_star"]), top=Vt[0], bot=Vt[-1],
                    b1=b1dir, dual=dualdir, median=us[med_i])
        rec = dict(family=family, n=n, seed=seed, rationality={},
                   rational_tilts={}, irrational_demo={})
        for name, u in cand.items():
            rec["rationality"][name] = T.rationality_certificate(B, u)
        # rho at the two rational structured tilts: b1 from the reduced
        # basis itself, dual from the tied primal basis. The float Gram
        # det is gated against the exact det formula when the exact
        # basis is float-conditioned.
        dual_rows, jdual, Btie = dual_reduced_frac(family, B, A)
        for tname in ("b1", "dual"):
            entry = dict(D=sw["structured"][tname]["D"])
            if tname == "b1":
                ex = T.exact_projected_basis_b1(B, Bred)
            else:
                ex = T.exact_projected_basis_dual(Btie, dual_rows, jdual)
            entry["exact"] = entry_from_ex(ex)
            cond = entry["exact"]["basis_cond"]
            gr = entry["exact"]["gram_det_rel_diff"]
            thr = 1e-8 if tname == "b1" else 1e-6
            if cond < 1e5:
                gate(gr is not None and gr < thr,
                     f"{tname} gram det rel diff {gr} "
                     f"(cond {cond:.1e})")
            entry["rho"] = entry["exact"]["rho"]
            rec["rational_tilts"][tname] = entry
            print(f"  quality {family} n={n} seed={seed} tilt {tname}: "
                  f"rho {entry['rho']:.4f}", flush=True)
        # anchor cross-check at u || b1: direct projected basis (float,
        # from the reduced basis) rationalized at 1e12 -- a BASIS, so
        # rounding is sound -- then fpylll. (Probe float_lll here returned
        # a non-shortest first vector, 26.7 vs the exact 24.0; fpylll is
        # the trustworthy reducer.)
        u = b1dir
        Bredf = Bred.astype(float)
        rest = Bredf[1:] - np.outer(Bredf[1:] @ u, u)
        Qb, _ = np.linalg.qr(rest.T)
        Pb = rest @ Qb
        Hi = np.round(Pb * 1e12).astype(np.int64)
        Rd = L1.fpylll_reduce(Hi)
        b1d = min(float(np.sqrt(sum(float(x) ** 2 for x in row))) / 1e12
                  for row in Rd)
        detd = abs(float(np.linalg.det(Pb)))
        rho_direct = b1d / detd ** (1.0 / (n - 1))
        rec["anchor_b1_rho_direct"] = float(rho_direct)
        rec["anchor_rel_diff"] = float(
            abs(rho_direct - rec["rational_tilts"]["b1"]["rho"]) / rho_direct)
        # irrational-tilt demonstration at u*: rounding-scale drift
        ustar = cand["u_star"]
        _, eigs_star, _ = T.tilt_defect(s, Vt, ustar)
        rec["irrational_demo"]["sqrt_prod_eigs"] = float(
            np.sqrt(np.prod(eigs_star)))
        for S_exp in (6, 8, 10):
            pb = T.projected_basis_rationalized(Bf, ustar, S_exp)
            if pb["basis"] is None:
                rec["irrational_demo"][f"S{S_exp}"] = None
                continue
            Hb = pb["basis"]
            Hi = np.round(Hb * 1e8).astype(np.int64)
            R = L1.fpylll_reduce(Hi)
            norms = [float(np.sqrt(sum(float(x) ** 2 for x in row))) / 1e8
                     for row in R]
            rho_s = min(norms) / pb["det_proj"] ** (1.0 / (n - 1))
            rec["irrational_demo"][f"S{S_exp}"] = dict(
                det_proj=pb["det_proj"], rho_surrogate=float(rho_s))
        state["quality"].append(rec)
        save()
        print(f"quality {family} n={n} seed={seed}: "
              f"rho_b1 {rec['rational_tilts']['b1']['rho']:.4f} "
              f"rho_dual {rec['rational_tilts']['dual']['rho']:.4f} "
              f"anchor diff {rec['anchor_rel_diff']:.1e} "
              f"rat_cert u* small="
              f"{rec['rationality']['u_star']['certified_small_rational']} "
              f"b1 small="
              f"{rec['rationality']['b1']['certified_small_rational']}",
              flush=True)


# ------------------------------------------------------------------ qary

def stage_qary():
    state.setdefault("qary", [])
    done = {(r["n"], r["seed"]) for r in state["qary"]}
    for n in (32, 64):
        k = n // 2
        for seed in (0, 1, 2):
            if (n, seed) in done:
                continue
            B, A, _ = build_instance("qary", n, seed)
            _, s, Vt = np.linalg.svd(B.astype(float))
            rng = np.random.default_rng(777_000 + 10_000 * n + seed)
            fams = {}
            def sample(block, count):
                vals = []
                for _ in range(count):
                    u = np.zeros(n)
                    v = T.haar_unit(rng, k)
                    if block == "q":
                        u[:k] = v
                    elif block == "id":
                        u[k:] = v
                    else:
                        th = block
                        w = T.haar_unit(rng, k)
                        u[:k] = math.cos(th) * v
                        u[k:] = math.sin(th) * w
                    d, _, _ = T.tilt_defect(s, Vt, u)
                    vals.append(float(d))
                return vals
            fams["q_block"] = sample("q", 64)
            fams["id_block"] = sample("id", 64)
            for deg in (30, 45, 60):
                fams[f"mix_{deg}"] = sample(math.radians(deg), 32)
            axes = {}
            for i in range(n):
                e = np.zeros(n); e[i] = 1.0
                d, _, _ = T.tilt_defect(s, Vt, e)
                axes[f"e{i}"] = float(d)
            summ = {}
            for name, vals in fams.items():
                v = np.array(vals)
                summ[name] = dict(mean=float(v.mean()), sd=float(v.std()),
                                  min=float(v.min()), max=float(v.max()))
            ax = np.array(list(axes.values()))
            summ["axes_all"] = dict(mean=float(ax.mean()), sd=float(ax.std()),
                                    min=float(ax.min()), max=float(ax.max()))
            summ["axes_q_block"] = dict(
                mean=float(ax[:k].mean()), sd=float(ax[:k].std()),
                min=float(ax[:k].min()), max=float(ax[:k].max()))
            summ["axes_id_block"] = dict(
                mean=float(ax[k:].mean()), sd=float(ax[k:].std()),
                min=float(ax[k:].min()), max=float(ax[k:].max()))
            state["qary"].append(dict(n=n, seed=seed, summary=summ, axes=axes,
                                      fams={k2: v2 for k2, v2 in fams.items()}))
            save()
            print(f"qary n={n} seed={seed}: " +
                  " ".join(f"{k2} sd {v2['sd']:.4f}" for k2, v2 in summ.items()
                           if k2 != "axes_all"), flush=True)


if __name__ == "__main__":
    stage = sys.argv[1] if len(sys.argv) > 1 else "all"
    if stage in ("checks", "all"):
        stage_checks()
    if stage in ("duck", "all"):
        stage_duck()
    if stage in ("sweep", "all"):
        stage_sweep()
    if stage in ("quality", "all"):
        stage_quality()
    if stage in ("qary", "all"):
        stage_qary()
    print("STAGE DONE:", stage, flush=True)
