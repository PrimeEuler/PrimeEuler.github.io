#!/usr/bin/env python3
"""Stage 3/4: evaluator-driven FW transports (coordinate route).

Cases (origin, xy-plane unless stated): A=0 evaluator control at
N16/24/32; main grid A=.05/.1 at N16/24/32; nt=49 temporal check at
N24; tf=1.04 duration variant; xz-plane axes variant; off-center
point. One JSON per case under results/; existing files are skipped
(checkpoint/resume)."""
import json, os, sys, time
import numpy as np
sys.path.insert(0, ".")
sys.path.insert(0, "/home/hatch/workspace/d12/lane_b/sandbox/runs/"
                   "2026-12-12-v152431-solid-closure/work")
import fw
from evaluator import DiskEvaluator

HERE = os.path.dirname(os.path.abspath(__file__))
OLD = "/home/hatch/workspace/d12/lane_b/sandbox/runs/" \
      "2026-12-12-v152431-solid-closure/outputs"
SNAPS = {
    (16, 0.0, 25): f"{HERE}/snaps/n16_a0",
    (24, 0.0, 25): f"{HERE}/snaps/n24_a0",
    (32, 0.0, 25): f"{HERE}/snaps/n32_a0",
    (16, 0.05, 25): f"{HERE}/snaps/n16_a005",
    (24, 0.05, 25): f"{HERE}/snaps/n24_a005",
    (32, 0.05, 25): f"{HERE}/snaps/n32_a005",
    (16, 0.1, 25): f"{OLD}/snaps_n16",
    (24, 0.1, 25): f"{OLD}/snaps_n24",
    (32, 0.1, 25): f"{OLD}/snaps_n32",
    (24, 0.0, 49): f"{HERE}/snaps/n24_a0_nt49",
    (24, 0.1, 49): f"{HERE}/snaps/n24_a01_nt49",
}
RES = os.path.join(HERE, "results")
os.makedirs(RES, exist_ok=True)
_ev_cache = {}


def get_provider(N, amp, nt):
    key = (N, amp, nt)
    if key not in _ev_cache:
        d = SNAPS[key]
        meta = json.load(open(os.path.join(d, "meta.json")))
        _ev_cache[key] = (fw.EvalProvider(DiskEvaluator(d, meta)), meta)
    return _ev_cache[key]


def run_case(name, N, amp, nt, beta, ti=1.02, tf=1.06, base=None,
             axes=(0, 1)):
    fp = os.path.join(RES, name + ".json")
    if os.path.exists(fp):
        print(f"[case] {name}: checkpoint hit, skipped", flush=True)
        return json.load(open(fp))
    prov, meta = get_provider(N, amp, nt)
    t0 = time.time()
    out = dict(name=name, N=N, amp=amp, nt=nt, beta=beta, ti=ti, tf=tf,
               axes=list(axes),
               base=(fw.CENTER if base is None else np.array(base)).tolist(),
               parent_row=meta["parent_row"])
    Rs = {}; taus = {}; diags = {}
    for sg in (1, -1):
        p = fw.Path(beta, sg, ti=ti, tf=tf, base=base, axes=axes)
        r = fw.transport_coordinate(prov, p)
        Rs[sg] = r["R"]; taus[sg] = r["tau"]; diags[sg] = r["diag"]
    rel = fw.rel_rotation(Rs[-1], Rs[1])
    out.update(R_plus=Rs[1].tolist(), R_minus=Rs[-1].tolist(),
               rel=rel, tau_plus=taus[1], tau_minus=taus[-1],
               clock_pair_diff=taus[1] - taus[-1],
               diag_plus=diags[1], diag_minus=diags[-1],
               wall_s=time.time() - t0)
    json.dump(out, open(fp, "w"), indent=1)
    print(f"[case] {name}: rel_angle={rel['angle_deg']:.9f} deg "
          f"tau+={taus[1]:.9f} wall={out['wall_s']:.1f}s", flush=True)
    return out


def main():
    # A=0 evaluator control + main grid
    for N in (16, 24, 32):
        for amp in (0.0, 0.05, 0.1):
            for beta in (0.2, 0.4):
                run_case(f"origin_N{N}_a{amp}_b{beta}", N, amp, 25, beta)
    # temporal refinement check (nt=49) at N24
    for amp in (0.0, 0.1):
        run_case(f"origin_N24_a{amp}_b0.4_nt49", 24, amp, 49, 0.4)
    # duration variant tf=1.04 (fixed peak speed beta)
    for amp in (0.0, 0.1):
        run_case(f"origin_N24_a{amp}_b0.4_tf104", 24, amp, 25, 0.4,
                 tf=1.04)
    # axes variant: loop in xz-plane
    for amp in (0.0, 0.1):
        run_case(f"xz_N24_a{amp}_b0.4", 24, amp, 25, 0.4, axes=(0, 2))
    # off-center point
    base = fw.CENTER + np.array([0.7, -0.5, 0.3])
    for amp in (0.0, 0.1):
        run_case(f"offc_N24_a{amp}_b0.4", 24, amp, 25, 0.4, base=base)
    print("ALL_FIELD_CASES_DONE")


if __name__ == "__main__":
    main()
