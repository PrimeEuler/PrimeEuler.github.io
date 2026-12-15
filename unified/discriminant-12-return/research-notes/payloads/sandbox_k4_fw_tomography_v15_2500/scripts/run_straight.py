#!/usr/bin/env python3
"""Gate 2586: straight excursions in the frozen K4 field.
Off-center (generic event, t_i=1.02) primary: 3 axes, beta ladder
.08/.04/.02, amps 0/.1 (+.05 spot), tf 1.06 (+1.04 duration variant),
N24 (+N32 spot). Origin: parity-null check (R_rel should be ~I in
the field itself if the frozen field is inversion-symmetric about
the box center). Checkpointed JSON per case in results/."""
import json, os, sys, time
import numpy as np
sys.path.insert(0, ".")
import fw
import run_field

HERE = os.path.dirname(os.path.abspath(__file__))
RES = os.path.join(HERE, "results")
BASE = fw.CENTER + np.array([0.7, -0.5, 0.3])


def run_case(name, N, amp, nt, beta, axis, ti=1.02, tf=1.06,
             base=None):
    fp = os.path.join(RES, name + ".json")
    if os.path.exists(fp):
        print(f"[case] {name}: checkpoint hit, skipped", flush=True)
        return json.load(open(fp))
    prov, meta = run_field.get_provider(N, amp, nt)
    t0 = time.time()
    Rs = {}; taus = {}; diags = {}
    for sg in (1, -1):
        p = fw.StraightPath(beta, sg, ti=ti, tf=tf, base=base,
                            axis=axis)
        r = fw.transport_coordinate(prov, p)
        Rs[sg] = r["R"]; taus[sg] = r["tau"]; diags[sg] = r["diag"]
    rel = fw.rel_rotation(Rs[-1], Rs[1])
    out = dict(name=name, path_type="straight", N=N, amp=amp, nt=nt,
               beta=beta, axis=axis, ti=ti, tf=tf,
               base=(fw.CENTER if base is None else np.array(base)
                     ).tolist(),
               parent_row=meta["parent_row"],
               R_plus=Rs[1].tolist(), R_minus=Rs[-1].tolist(),
               rel=rel, tau_plus=taus[1], tau_minus=taus[-1],
               clock_pair_diff=taus[1] - taus[-1],
               diag_plus=diags[1], diag_minus=diags[-1],
               wall_s=time.time() - t0)
    json.dump(out, open(fp, "w"), indent=1)
    print(f"[case] {name}: rel_angle={rel['angle_deg']:.9f} deg "
          f"wall={out['wall_s']:.1f}s", flush=True)
    return out


def main():
    # off-center primary
    for axis in (0, 1, 2):
        for beta in (0.08, 0.04, 0.02):
            for amp in (0.0, 0.1):
                run_case(f"st_offc_N24_a{amp}_b{beta}_ax{axis}",
                         24, amp, 25, beta, axis, base=BASE)
    for axis in (0, 1, 2):
        run_case(f"st_offc_N24_a0.05_b0.04_ax{axis}", 24, 0.05, 25,
                 0.04, axis, base=BASE)
        for amp in (0.0, 0.1):
            run_case(f"st_offc_N24_a{amp}_b0.04_ax{axis}_tf104",
                     24, amp, 25, 0.04, axis, tf=1.04, base=BASE)
            run_case(f"st_offc_N32_a{amp}_b0.04_ax{axis}",
                     32, amp, 25, 0.04, axis, base=BASE)
    # origin parity-null check
    for axis in (0, 1, 2):
        for amp in (0.0, 0.1):
            run_case(f"st_origin_N24_a{amp}_b0.04_ax{axis}",
                     24, amp, 25, 0.04, axis)
    print("ALL_STRAIGHT_DONE")


if __name__ == "__main__":
    main()
