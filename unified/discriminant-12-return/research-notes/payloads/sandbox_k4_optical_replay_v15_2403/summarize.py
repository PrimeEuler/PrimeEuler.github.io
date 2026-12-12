import json
runs = {}
for tag in ("n12","n16","n24","n32","nt17","nt49","amp05"):
    d = json.load(open(f"outputs/optics_{tag}.json"))
    # semantic validation
    pr = d["parent_row"]
    assert max(pr[k] for k in ("max_H00","max_Mlong","max_Mtrans","max_Svector","max_STT")) < 3e-10, tag
    assert pr["max_weak_lapse"] < 0.01 and pr["max_weak_spatial"] < 0.01, tag
    assert d["max_imag_during_eval"] < 1e-14, tag
    for ax in "xyz":
        assert abs(d["axes"][ax]["resid_hom"]) < 1e-18, (tag, ax)
        assert abs(d["axes"][ax]["q_offdiag"]) < 1e-18, (tag, ax)
    runs[tag] = d
    print(f"[{tag}] validated: parent residuals <3e-10, weak<0.01, imag={d['max_imag_during_eval']:.2e}, resid_hom & offdiag <1e-18")

def show(tag, keys=("q_byparts","Z_byparts_final","q_hom","Z_hom_final","resid_full")):
    d = runs[tag]
    print(f"--- {tag} (N={d['N']}, nt={d['nt']}, amp={d['amplitude']}) ---")
    for ax in "xyz":
        a = d["axes"][ax]
        print("  ", ax, " ".join(f"{k}={a[k]:+.6e}" for k in keys),
              f"qdir-qby={a['q_direct_minus_byparts']:+.2e} Zdir-Zby={a['Z_direct_minus_byparts']:+.2e}")

for t in ("n12","n16","n24","n32"): show(t)
for t in ("nt17","n24","nt49"): show(t)
show("amp05")
print("--- factor-four check (amp05 / n24, expect 0.25) ---")
for ax in "xyz":
    for k in ("q_byparts","Z_byparts_final","resid_full"):
        r = runs["amp05"]["axes"][ax][k] / runs["n24"]["axes"][ax][k]
        print(f"  {ax} {k}: ratio={r:.6f}")
print("--- N-convergence of q_byparts (nt=25) ---")
for ax in "xyz":
    print("  ", ax, [f"{runs[t]['axes'][ax]['q_byparts']:+.6e}" for t in ("n12","n16","n24","n32")])
print("--- nt-convergence of q_byparts (N=24) ---")
for ax in "xyz":
    print("  ", ax, [f"{runs[t]['axes'][ax]['q_byparts']:+.6e}" for t in ("nt17","n24","nt49")])
