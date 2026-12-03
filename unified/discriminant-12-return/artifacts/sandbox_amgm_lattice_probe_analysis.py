#!/usr/bin/env python3
import json, math
import numpy as np
from scipy.stats import pearsonr, spearmanr

R = json.load(open("results.json"))
out = {}

def cell_stats(records, key_fn):
    cells = {}
    for r in records:
        cells.setdefault(key_fn(r), []).append(r)
    return cells

def summ(vals):
    v = np.array(vals, float)
    return dict(mean=float(v.mean()), sd=float(v.std(ddof=1)) if len(v) > 1 else 0.0,
                min=float(v.min()), max=float(v.max()), count=len(v))

# ---- per-cell tables
tables = {}
for fam in ("gaussian", "qary"):
    cells = cell_stats(R[fam], lambda r: r["n"])
    tables[fam] = {}
    for n, rs in sorted(cells.items()):
        tables[fam][n] = dict(
            D_spec_pre=summ([r["pre"]["D_spec"] for r in rs]),
            D_gs_pre=summ([r["pre"]["D_gs"] for r in rs]),
            D_star_pre=summ([r["pre"]["D_star"] for r in rs]),
            D_spec_post=summ([r["post"]["D_spec"] for r in rs]),
            D_gs_post=summ([r["post"]["D_gs"] for r in rs]),
            D_star_post=summ([r["post"]["D_star"] for r in rs]),
            rhf=summ([r["post"]["rhf"] for r in rs]),
            delta_eff=summ([r["post"]["rhf"] ** (1.0 / n) for r in rs]),
            eta=summ([r["dual"]["eta"] for r in rs]),
            eta_x_detroot=summ([r["dual"]["eta_x_detroot"] for r in rs]),
            lam1_dual=summ([r["dual"]["lam1_hat"] for r in rs]),
        )
out["tables"] = tables

# ---- MP comparison (gaussian D_spec_pre vs 1.0)
out["mp"] = {n: dict(mean=tables["gaussian"][n]["D_spec_pre"]["mean"],
                     sd=tables["gaussian"][n]["D_spec_pre"]["sd"])
             for n in tables["gaussian"]}

# ---- within-cell z-scored pooled correlations
def zpool(records, cell_key, x_fn, y_fn):
    cells = {}
    for r in records:
        cells.setdefault(cell_key(r), []).append(r)
    xs, ys = [], []
    for rs in cells.values():
        if len(rs) < 4:
            continue
        x = np.array([x_fn(r) for r in rs]); y = np.array([y_fn(r) for r in rs])
        if x.std() == 0 or y.std() == 0:
            continue
        xs.extend(((x - x.mean()) / x.std()).tolist())
        ys.extend(((y - y.mean()) / y.std()).tolist())
    if len(xs) < 8:
        return None
    xs, ys = np.array(xs), np.array(ys)
    return dict(n=len(xs), pearson=float(pearsonr(xs, ys)[0]),
                spearman=float(spearmanr(xs, ys)[0]))

allr = R["gaussian"] + R["qary"]
ck = lambda r: (r["family"], r["n"])
pairs = {
    "D_spec_pre -> rhf":      (lambda r: r["pre"]["D_spec"], lambda r: r["post"]["rhf"]),
    "D_gs_pre -> rhf":        (lambda r: r["pre"]["D_gs"], lambda r: r["post"]["rhf"]),
    "D_spec_post -> rhf":     (lambda r: r["post"]["D_spec"], lambda r: r["post"]["rhf"]),
    "D_gs_post -> rhf":       (lambda r: r["post"]["D_gs"], lambda r: r["post"]["rhf"]),
    "logpot_drop -> rhf":     (lambda r: r["pre"]["log_potential"] - r["post"]["log_potential"],
                               lambda r: r["post"]["rhf"]),
    "D_star_pre -> log eta":  (lambda r: r["pre"]["D_star"], lambda r: math.log(r["dual"]["eta"])),
    "D_star_post -> log eta": (lambda r: r["post"]["D_star"], lambda r: math.log(r["dual"]["eta"])),
    "D_spec_pre -> log eta":  (lambda r: r["pre"]["D_spec"], lambda r: math.log(r["dual"]["eta"])),
    "D_gs_post -> log eta":   (lambda r: r["post"]["D_gs"], lambda r: math.log(r["dual"]["eta"])),
    "D_star_pre -> log lam1d": (lambda r: r["pre"]["D_star"], lambda r: math.log(r["dual"]["lam1_hat"])),
}
out["corr_pooled_all"] = {k: zpool(allr, ck, *v) for k, v in pairs.items()}
out["corr_pooled_gaussian"] = {k: zpool(R["gaussian"], lambda r: r["n"], *v)
                               for k, v in pairs.items()}
out["corr_pooled_qary"] = {k: zpool(R["qary"], lambda r: r["n"], *v)
                           for k, v in pairs.items()}

# qary D_gs_pre identity check: log((q + 1/q)/2)
q = 3329
out["qary_dgs_identity"] = dict(predicted=math.log((q + 1.0 / q) / 2.0),
                                observed=R["qary"][0]["pre"]["D_gs"])

json.dump(out, open("analysis.json", "w"), indent=1, default=float)

# ---- print
for fam in ("gaussian", "qary"):
    print(f"\n== {fam} ==")
    print(f"{'n':>4} {'Dspec_pre':>16} {'Dgs_pre':>16} {'Dstar_pre':>16} {'Dspec_post':>16} "
          f"{'Dgs_post':>16} {'rhf':>14} {'delta_eff':>9} {'eta':>12} {'eta*detr':>10}")
    for n, t in tables[fam].items():
        f = lambda d: f"{d['mean']:.4f}±{d['sd']:.4f}"
        print(f"{n:>4} {f(t['D_spec_pre']):>16} {f(t['D_gs_pre']):>16} {f(t['D_star_pre']):>16} "
              f"{f(t['D_spec_post']):>16} {f(t['D_gs_post']):>16} {f(t['rhf']):>14} "
              f"{t['delta_eff']['mean']:.4f} {f(t['eta']):>12} {t['eta_x_detroot']['mean']:.3f}")
print("\nMP comparison (gaussian D_spec_pre vs D_MP = 1):")
for n, d in out["mp"].items():
    print(f"  n={n}: {d['mean']:.4f} ± {d['sd']:.4f}")
print("\nqary D_gs_pre identity: predicted", out["qary_dgs_identity"]["predicted"],
      "observed", out["qary_dgs_identity"]["observed"])
for name in ("corr_pooled_all", "corr_pooled_gaussian", "corr_pooled_qary"):
    print(f"\n{name}:")
    for k, v in out[name].items():
        if v:
            print(f"  {k:26s} n={v['n']:3d} pearson {v['pearson']:+.3f} spearman {v['spearman']:+.3f}")
        else:
            print(f"  {k:26s} (insufficient variance / cells)")
print("\nvalidation:", json.dumps(R["validation"], indent=1))
print("controls:", json.dumps(R["controls"], indent=1))
