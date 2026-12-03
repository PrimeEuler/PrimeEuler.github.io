#!/usr/bin/env python3
"""AM/GM lattice probe driver. Checkpoints results.json after every instance.
Stages: 0 controls+validation, 1 gaussian, 2 q-ary (incl. dual/smoothing)."""
import json, math, sys, time
import numpy as np
sys.path.insert(0, "/home/hatch/.local/lib/python3.12/site-packages")
sys.path.insert(0, ".")
import amgm_lib as L

OUT = "results.json"
results = {"controls": [], "validation": [], "gaussian": [], "qary": []}

def dump():
    with open(OUT, "w") as f:
        json.dump(results, f, indent=1, default=float)

def slogdet_abs(B):
    sign, ld = np.linalg.slogdet(B.astype(float))
    return ld

def check_instance(rec, B):
    assert rec["D_spec"] >= -1e-9 and rec["D_gs"] >= -1e-9 and rec["D_star"] >= -1e-9, rec
    ld = slogdet_abs(B)
    assert abs(rec["logdet"] - ld) < 1e-5 * rec["n"], (rec["logdet"], ld)

# ---------------------------------------------------------------- stage 0
print("STAGE 0 controls + validation", flush=True)
m = L.measure(7 * np.eye(32))
results["controls"].append(dict(kind="orthogonal", n=32, D_spec=m["D_spec"],
                                D_gs=m["D_gs"], D_star=m["D_star"]))
assert abs(m["D_spec"]) < 1e-12 and abs(m["D_gs"]) < 1e-12
for (n, r) in [(16, 1.05), (16, 1.2), (16, 1.5), (64, 1.1)]:
    B = np.diag(r ** np.arange(n)).astype(float)
    mm = L.measure(B)
    lam = r ** (2 * np.arange(n))
    imposed = float(np.log(lam.mean()) - np.log(lam).mean())
    li = 1.0 / lam
    imposed_star = float(np.log(li.mean()) - np.log(li).mean())
    rec = dict(kind="ladder", n=n, r=r, D_spec=mm["D_spec"], imposed=imposed,
               err_spec=abs(mm["D_spec"] - imposed), D_star=mm["D_star"],
               imposed_star=imposed_star, err_star=abs(mm["D_star"] - imposed_star),
               err_gs=abs(mm["D_gs"] - imposed))
    assert rec["err_spec"] < 1e-9 and rec["err_star"] < 1e-9 and rec["err_gs"] < 1e-9, rec
    results["controls"].append(rec)
dmp, dmp_err = L.mp_dspec()
results["controls"].append(dict(kind="mp_prediction", D_MP=dmp, quad_disagreement=dmp_err))
print(f"  controls OK; MP D = {dmp:.12f} (quad disagreement {dmp_err:.1e})", flush=True)

# validation: exact LLL (delta=3/4) vs fpylll (delta=0.99) at n=16, sigma=3
for seed in (1, 2):
    rng = np.random.default_rng(1000 + seed)
    B = L.gaussian_int_basis(16, 3, rng)
    t0 = time.time()
    Be = L.exact_lll(B)
    t_exact = time.time() - t0
    chk_e = L.exact_lll_check(Be, delta=__import__("fractions").Fraction(3, 4))
    Rf = L.fpylll_reduce(B)
    chk_f = L.exact_lll_check(np.array(Rf, dtype=np.int64))
    me, mf = L.measure(Be), L.measure(Rf)
    results["validation"].append(dict(
        kind="exact_vs_fpylll", n=16, seed=seed, t_exact_s=t_exact,
        b1_exact=me["b1_norm"], b1_fpylll=mf["b1_norm"],
        ratio_b1=mf["b1_norm"] / me["b1_norm"],
        D_spec_exact=me["D_spec"], D_spec_fpylll=mf["D_spec"],
        exact_selfcheck_viol=len(chk_e["size_violations"]) + len(chk_e["lovasz_violations"]),
        fpylll_check_viol=len(chk_f["size_violations"]) + len(chk_f["lovasz_violations"])))
    print(f"  validation seed {seed}: b1 exact {me['b1_norm']:.3f} fpylll {mf['b1_norm']:.3f} "
          f"({t_exact:.1f}s)", flush=True)
dump()

# ---------------------------------------------------------------- helpers
def run_instance(B, family, seed, dual_lam1=None):
    n = B.shape[0]
    pre = L.measure(B); check_instance(pre, B)
    t0 = time.time()
    R = L.fpylll_reduce(B)
    t_red = time.time() - t0
    post = L.measure(R); check_instance(post, R)
    rec = dict(family=family, n=n, seed=seed, red_seconds=t_red,
               pre={k: pre[k] for k in ("D_spec", "D_gs", "D_star", "log_potential", "det_root")},
               post={k: post[k] for k in ("D_spec", "D_gs", "D_star", "log_potential",
                                          "det_root", "b1_norm", "rhf")})
    if dual_lam1 is not None:
        eta = L.smoothing_proxy(dual_lam1, n)
        rec["dual"] = dict(lam1_hat=dual_lam1, eta=eta,
                           eta_x_detroot=eta * post["det_root"])
    return rec

# ---------------------------------------------------------------- stage 1: gaussian
print("STAGE 1 gaussian", flush=True)
plan_g = [(16, 6), (32, 6), (64, 6), (128, 4), (256, 4)]
for n, nseeds in plan_g:
    for s in range(nseeds):
        rng = np.random.default_rng(20_000 + 100 * n + s)
        B = L.gaussian_int_basis(n, 10, rng)
        # dual lam1: float-LLL polish on tied dual for n<=128; tied dual of
        # reduced primal (min row) for n=256.
        if n <= 128:
            lam1d = L.dual_lam1_float(B)
        else:
            R = L.fpylll_reduce(B)
            D = np.linalg.inv(R.astype(float)).T
            lam1d = float(np.sqrt((D ** 2).sum(axis=1)).min())
        rec = run_instance(B, "gaussian", s, dual_lam1=lam1d)
        rec["dual_method"] = "float_lll_on_dual" if n <= 128 else "tied_dual_of_reduced"
        results["gaussian"].append(rec); dump()
        print(f"  gauss n={n} seed={s}: Dpre {rec['pre']['D_spec']:.4f} rhf {rec['post']['rhf']:.4f} "
              f"eta {rec['dual']['eta']:.3f}", flush=True)

# ---------------------------------------------------------------- stage 2: q-ary
print("STAGE 2 q-ary", flush=True)
Q = 3329
plan_q = [(8, 6), (16, 6), (32, 6), (64, 4), (128, 4)]
for k, nseeds in plan_q:
    for s in range(nseeds):
        rng = np.random.default_rng(30_000 + 100 * k + s)
        B, A = L.qary_basis(k, Q, rng)
        lam1d = L.dual_lam1_qary(k, Q, A)
        rec = run_instance(B, "qary", s, dual_lam1=lam1d)
        rec["k"] = k; rec["q"] = Q
        rec["dual"]["eta_over_q"] = rec["dual"]["eta"] / Q
        rec["dual_method"] = "fpylll_on_integer_dual_M_over_q"
        results["qary"].append(rec); dump()
        print(f"  qary k={k} n={2*k} seed={s}: Dpre {rec['pre']['D_spec']:.4f} "
              f"Dgs_pre {rec['pre']['D_gs']:.4f} rhf {rec['post']['rhf']:.4f} "
              f"eta {rec['dual']['eta']:.2f} eta/q {rec['dual']['eta_over_q']:.4f}", flush=True)

dump()
with open("DONE.txt", "w") as f:
    f.write(f"complete {time.strftime('%Y-%m-%d %H:%M:%S')}\n")
print("ALL STAGES COMPLETE", flush=True)
