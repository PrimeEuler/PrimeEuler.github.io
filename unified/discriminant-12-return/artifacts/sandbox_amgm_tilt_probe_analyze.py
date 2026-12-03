#!/usr/bin/env python3
"""Analysis pass for probe #2: verdict statistics per question."""
import json, sys
import numpy as np
from pathlib import Path

HERE = Path(__file__).resolve().parent
d = json.loads((HERE / "results2.json").read_text())
p1 = json.loads((HERE.parent / "20261202-amgm-lattice-probe"
                 / "results.json").read_text())

out = {}

# ---- probe #1 cross-instance sd of the un-tilted spectral defect
p1sd = {}
for fam in ("gaussian", "qary"):
    for r in p1[fam]:
        key = (fam, r["n"])
        p1sd.setdefault(key, []).append(r["pre"]["D_spec"])
p1sd = {k: dict(mean=float(np.mean(v)), sd=float(np.std(v)), count=len(v))
        for k, v in p1sd.items()}
out["p1_untilted"] = {f"{k[0]} n={k[1]}": v for k, v in sorted(p1sd.items())}
print("probe1 un-tilted D_spec cross-instance:")
for k, v in sorted(p1sd.items()):
    print(f"  {k}: mean {v['mean']:.4f} sd {v['sd']:.4f} (m={v['count']})")

# ---- Question A: tilt sd vs un-tilted cross-instance sd
print("\nQ-A tilt sweeps (per instance):")
qa = []
for r in d["sweep"]:
    ref = p1sd.get((r["family"], r["n"]), {})
    qa.append(dict(family=r["family"], n=r["n"], seed=r["seed"],
                   untilted=r["untilted_D"], tilt_mean=r["tilt_mean"],
                   tilt_sd=r["tilt_sd"], tilt_min=r["tilt_min"],
                   tilt_max=r["tilt_max"],
                   range=r["tilt_max"] - r["tilt_min"],
                   mean_shift=r["tilt_mean"] - r["untilted_D"],
                   p1_sd=ref.get("sd")))
    print(f"  {r['family']} n={r['n']} s{r['seed']}: untilted "
          f"{r['untilted_D']:.4f} tilt mean {r['tilt_mean']:.4f} "
          f"sd {r['tilt_sd']:.4f} range [{r['tilt_min']:.4f}, "
          f"{r['tilt_max']:.4f}] p1 xsd {ref.get('sd')}")
out["qa"] = qa
print("Q-A aggregate tilt sd by (family, n):")
for fam in ("gaussian", "qary"):
    for n in (16, 32, 64, 128):
        sds = [r["tilt_sd"] for r in d["sweep"]
               if r["family"] == fam and r["n"] == n]
        if sds:
            print(f"  {fam} n={n}: tilt sd mean {np.mean(sds):.4f} "
                  f"(instances {len(sds)}), p1 un-tilted xsd "
                  f"{p1sd[(fam, n)]['sd']:.4f}, ratio "
                  f"{np.mean(sds) / p1sd[(fam, n)]['sd']:.2f}")

# ---- Question B: structured tilts + argmin alignment
print("\nQ-B structured D percentiles (pct of random tilts below):")
for r in d["sweep"]:
    st = r["structured"]
    print(f"  {r['family']} n={r['n']} s{r['seed']}: " +
          " ".join(f"{k} D {v['D']:.4f} pct {v['pct']:.0f} "
                   f"cos* {v['cos_star']:.3f}"
                   for k, v in st.items()))
print("\nQ-B |cos(u*, target)| vs internal null (32 non-argmin tilts):")
qb = []
for r in d["sweep"]:
    for name in ("b1", "dual", "top", "bot"):
        null = np.array(r["null_cos"][name])
        qb.append(dict(family=r["family"], n=r["n"], seed=r["seed"],
                       target=name,
                       cos_star=r["structured"][name]["cos_star"],
                       null_mean=float(null.mean()),
                       null_max=float(null.max()),
                       null_sd=float(null.std()),
                       chance_sd=float(1 / np.sqrt(r["n"])),
                       z=float((r["structured"][name]["cos_star"]
                                - null.mean()) / null.std())))
for name in ("b1", "dual", "top", "bot"):
    sel = [x for x in qb if x["target"] == name]
    zs = [x["z"] for x in sel]
    beats = sum(1 for x in sel if x["cos_star"] > x["null_max"])
    print(f"  {name}: cos* mean {np.mean([x['cos_star'] for x in sel]):.3f} "
          f"null mean {np.mean([x['null_mean'] for x in sel]):.3f} "
          f"z mean {np.mean(zs):+.2f} max {np.max(zs):+.2f} "
          f"beats-null-max {beats}/{len(sel)}")
out["qb"] = qb

# axes summary
print("\nAxes D vs random-tilt distribution:")
for r in d["sweep"]:
    ax = r["axes"]
    print(f"  {r['family']} n={r['n']} s{r['seed']}: axes mean {ax['mean']:.4f} "
          f"sd {ax['sd']:.4f} min {ax['min']:.4f} (tilt mean {r['tilt_mean']:.4f} "
          f"sd {r['tilt_sd']:.4f})")

# ---- Question C: projected quality at rational tilts
print("\nQ-C rho at rational tilts (D from sweep structured):")
qc = []
for r in d["quality"]:
    sw = next(s for s in d["sweep"] if s["family"] == r["family"]
              and s["n"] == r["n"] and s["seed"] == r["seed"])
    rb = r["rational_tilts"]["b1"]
    rd = r["rational_tilts"]["dual"]
    qc.append(dict(family=r["family"], n=r["n"], seed=r["seed"],
                   D_b1=rb["D"], rho_b1=rb["rho"], D_dual=rd["D"],
                   rho_dual=rd["rho"],
                   pct_b1=sw["structured"]["b1"]["pct"],
                   pct_dual=sw["structured"]["dual"]["pct"],
                   anchor_rel_diff=r["anchor_rel_diff"],
                   sqrt_prod_eigs=r["irrational_demo"]["sqrt_prod_eigs"],
                   demo={k: v for k, v in r["irrational_demo"].items()
                         if k.startswith("S")},
                   rationality=r["rationality"]))
    print(f"  {r['family']} n={r['n']} s{r['seed']}: "
          f"b1 D {rb['D']:.4f} (pct {qc[-1]['pct_b1']:.0f}) rho {rb['rho']:.4f} | "
          f"dual D {rd['D']:.4f} (pct {qc[-1]['pct_dual']:.0f}) "
          f"rho {rd['rho']:.4f} | anchor {r['anchor_rel_diff']:.1e}")
out["qc"] = qc
conc = sum(1 for x in qc
           if (x["D_b1"] - x["D_dual"]) * (x["rho_b1"] - x["rho_dual"]) > 0)
print(f"  D-vs-rho ordering concordance across tilts: {conc}/{len(qc)} "
      f"instances agree in sign")
print("\nRationality certificates (lcm D / certified small):")
for x in qc:
    print(f"  {x['family']} n={x['n']} s{x['seed']}: " +
          " ".join(f"{k}={v['lcm_denominator']}/"
                   f"{v['certified_small_rational']}"
                   for k, v in x["rationality"].items()))
print("\nIrrational-tilt rounding drift at u* (det / rho surrogate):")
for x in qc:
    print(f"  {x['family']} n={x['n']} s{x['seed']}: " +
          " ".join(f"{k}: det {v['det_proj']:.3e} rho {v['rho_surrogate']:.3f}"
                   for k, v in x["demo"].items()))

# ---- Q-ary symmetry
print("\nQ-ary block families (mean / sd) vs full-Haar tilt sd:")
for r in d["qary"]:
    sw = [s for s in d["sweep"] if s["family"] == "qary"
          and s["n"] == r["n"] and s["seed"] == r["seed"]]
    haar = sw[0]["tilt_sd"] if sw else None
    print(f"  n={r['n']} s{r['seed']} (Haar sd {haar}):")
    for k, v in r["summary"].items():
        print(f"    {k}: mean {v['mean']:.4f} sd {v['sd']:.4f} "
              f"range [{v['min']:.4f}, {v['max']:.4f}]")

(HERE / "analysis2.json").write_text(json.dumps(out, indent=1, default=float))
print("\nwrote analysis2.json")
