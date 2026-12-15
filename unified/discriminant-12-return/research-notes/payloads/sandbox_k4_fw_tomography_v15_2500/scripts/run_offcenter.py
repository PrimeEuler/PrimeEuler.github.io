#!/usr/bin/env python3
"""Phase 2 (gate 2582): off-center primary test.
- Curvature extractions (M, B, Ric0) at the off-center event and at
  the origin (symmetry check), t=1.02 and t=1.04, slice-normal
  tetrad of the same metric.
- Transports: three separation orientations + one cross-check plane,
  beta refinement .05-.4, amps 0/.05/.1, tf 1.06/1.04, N24 primary
  with N16/N32 spot checks. Checkpointed via run_field.run_case."""
import json, os, sys, time
import numpy as np
sys.path.insert(0, ".")
import fw
import run_field
from extract import extract_M

HERE = os.path.dirname(os.path.abspath(__file__))
BASE = fw.CENTER + np.array([0.7, -0.5, 0.3])
EXT = os.path.join(HERE, "extractions")
os.makedirs(EXT, exist_ok=True)


def do_extraction(N, amp, nt, t, X, tag):
    fp = os.path.join(EXT, tag + ".json")
    if os.path.exists(fp):
        print(f"[ext] {tag}: checkpoint hit", flush=True)
        return json.load(open(fp))
    prov, meta = run_field.get_provider(N, amp, nt)
    ev = prov.ev
    g, dg, ddg = ev.metric(t, X)
    ginv = np.linalg.inv(g)
    T = fw.slice_normal_tetrad(g, ginv)
    r = extract_M(g, dg, ddg, T)
    out = dict(tag=tag, N=N, amp=amp, nt=nt, t=t, X=list(X),
               M=r["M"].tolist(), B=r["B"].tolist(),
               Ric0=list(r["Ric0"]), identity_resid=r["identity_resid"],
               M_trace=r["M_trace"], B_trace=r["B_trace"],
               Rsc=r["Rsc"], tetrad=T.tolist(),
               parent_row=meta["parent_row"])
    json.dump(out, open(fp, "w"), indent=1)
    print(f"[ext] {tag}: |M|max={np.max(np.abs(r['M'])):.6g} "
          f"|B|max={np.max(np.abs(r['B'])):.6g} "
          f"Ric0={np.round(r['Ric0'], 6).tolist()} "
          f"ident={r['identity_resid']:.3g}", flush=True)
    return out


def main():
    # ---- extractions
    for (N, amp) in [(24, 0.0), (24, 0.05), (24, 0.1), (32, 0.1),
                     (16, 0.1)]:
        do_extraction(N, amp, 25, 1.02, BASE, f"offc_N{N}_a{amp}_t102")
        do_extraction(N, amp, 25, 1.04, BASE, f"offc_N{N}_a{amp}_t104")
    do_extraction(24, 0.1, 25, 1.02, fw.CENTER, "origin_N24_a0.1_t102")
    do_extraction(24, 0.0, 25, 1.02, BASE, "offc_N24_a0.0_t102_dup")
    # ---- transports (run_case checkpoints by name)
    def C(name, N, amp, beta, axes, tf=1.06):
        run_field.run_case(name, N, amp, 25, beta, tf=tf, base=BASE,
                           axes=axes)
    for axes in [(1, 0), (0, 2), (2, 1)]:
        for beta in (0.05, 0.1, 0.2, 0.4):
            for amp in (0.0, 0.1):
                C(f"offc_N24_a{amp}_b{beta}_ax{axes[0]}{axes[1]}",
                  24, amp, beta, axes)
    for beta in (0.05, 0.1, 0.2):
        for amp in (0.0, 0.1):
            C(f"offc_N24_a{amp}_b{beta}_ax01", 24, amp, beta, (0, 1))
    for axes in [(1, 0), (0, 1), (0, 2)]:
        for beta in (0.1, 0.2):
            C(f"offc_N24_a0.05_b{beta}_ax{axes[0]}{axes[1]}",
              24, 0.05, beta, axes)
    for axes in [(1, 0), (0, 1), (0, 2)]:
        for beta in (0.1, 0.2):
            for amp in (0.0, 0.1):
                C(f"offc_N24_a{amp}_b{beta}_ax{axes[0]}{axes[1]}_tf104",
                  24, amp, beta, axes, tf=1.04)
    for N in (16, 32):
        for axes in [(1, 0), (0, 1), (0, 2)]:
            for amp in (0.0, 0.1):
                C(f"offc_N{N}_a{amp}_b0.2_ax{axes[0]}{axes[1]}",
                  N, amp, 0.2, axes)
    print("ALL_OFFCENTER_DONE")


if __name__ == "__main__":
    main()
