#!/usr/bin/env python3
"""Gate 2534 driver: independent curvature of the frozen v15.1347 metric.
Per config (N, nt, amplitude): point-sampled metric series -> curvature
(linearized-in-h and full comparator), tetrad decomposition, identity
and optical-decomposition checks, route A/B and stencil-width errors.
Checkpointed: skips configs whose output JSON already exists."""
import json, os, sys, time
import numpy as np
sys.path.insert(0, ".")
sys.path.insert(0, "../src")
import runner_core
from curv import (PointCollector, build_metric_series, metric_at, curvature,
                  tetrad, to_tetrad, to_tetrad2, decompose, identity_checks,
                  background_metric, background_gamma, POINTS)

TARGET_T = [1.0, 1.02, 1.04, 1.06]
PREV = ("~/workspace/d12/lane_b/sandbox/runs/2026-12-11-v151347-optical-replay/outputs")

def stf2(M):
    return M - 0.5 * np.trace(M) * np.eye(2)

def eval_event(series, name, j0, t):
    """All curvature products at one event; returns dict."""
    out = {}
    gb, dgb, ddgb, ginvb = background_metric(t)
    GamBG, Rbg = background_gamma(t)
    lin_bg = (ginvb, dgb, ddgb, GamBG, Rbg)
    for mode, lb in (("lin", lin_bg), ("full", None)):
        for route, width in (("A7", 7), ("A5", 5), ("B", 7)):
            g, dg, ddg = metric_at(series, j0, route=("B" if route == "B" else "A"),
                                   width=width)
            cur = curvature(g, dg, ddg, linearized_bg=lb)
            e = tetrad(g)
            Rlow_t = to_tetrad(cur["Rlow"], e)
            Ric_t = to_tetrad2(cur["Ric"], e)
            C_t = to_tetrad(cur["C"], e)
            ER, E, B, opt = decompose(Rlow_t, Ric_t, C_t)
            chk = identity_checks(cur["R"], cur["Rlow"], cur["Ric"], cur["C"], g,
                                  ginv_trace=(ginvb if lb is not None else None))
            # optical decomposition identity residuals (gate 2530)
            ores = {}
            for k in range(3):
                a, b = (k + 1) % 3, (k + 2) % 3
                o = opt["xyz"[k]]
                Es = E[np.ix_([a, b], [a, b])]
                ores["xyz"[k]] = dict(
                    trace_plus_resid=abs(o["trace_plus"] - o["Ric_ll"]["plus"]),
                    trace_minus_resid=abs(o["trace_minus"] - o["Ric_ll"]["minus"]),
                    even_stf_resid=float(np.abs(stf2(o["even"]) - 2 * stf2(Es)).max()),
                    odd_diag_resid=float(max(abs(o["odd"][0, 0] + 2 * B[a, b]),
                                             abs(o["odd"][1, 1] - 2 * B[a, b]))),
                    odd_offdiag_resid=float(abs(o["odd"][0, 1] - (B[a, a] - B[b, b]))))
            out[f"{mode}_{route}"] = dict(
                Ric_tet=Ric_t.tolist(), Rsc=cur["Rsc"], ER=ER.tolist(),
                E=E.tolist(), B=B.tolist(), identity=chk, opt_resid=ores,
                max_abs_Rlow=float(np.abs(cur["Rlow"]).max()),
                opt={k: dict(even=v["even"].tolist(), odd=v["odd"].tolist(),
                             Ric_ll=v["Ric_ll"]) for k, v in opt.items()})
    # route / mode differences on Ricci (headline error separation)
    base = np.array(out["lin_A7"]["Ric_tet"])
    out["diff_routeB_lin"] = float(np.abs(np.array(out["lin_B"]["Ric_tet"]) - base).max())
    out["diff_width_lin"] = float(np.abs(np.array(out["lin_A5"]["Ric_tet"]) - base).max())
    out["diff_full_minus_lin"] = float(np.abs(np.array(out["full_A7"]["Ric_tet"]) - base).max())
    out["diff_routeB_full"] = float(np.abs(np.array(out["full_B"]["Ric_tet"])
                                           - np.array(out["full_A7"]["Ric_tet"])).max())
    return out

def run_config(tag, N, nt, amp, tf=1.08):
    path = f"../outputs/g2534_{tag}.json"
    if os.path.exists(path):
        print(f"[{tag}] checkpoint hit"); return json.load(open(path))
    grid_out = {}
    col = PointCollector(grid_out)
    t0 = time.time()
    row = runner_core.run(N, nt=nt, tf=tf, amplitude=amp, on_step=col,
                          grid_out=grid_out)
    series_all = build_metric_series(col)
    ts = series_all["origin"]["ts"]
    jmap = {}
    for tt in TARGET_T:
        j = int(np.argmin(np.abs(ts - tt)))
        assert abs(ts[j] - tt) < 1e-9, (tt, ts[j])
        jmap[tt] = j
    events = {}
    for name in POINTS:
        events[name] = {}
        for tt in TARGET_T:
            events[name][str(tt)] = eval_event(series_all[name], name, jmap[tt], tt)
    # equivalence with frozen v15.2403 parent rows where available
    equiv = None
    prev_map = {("n24", 24, 25, 0.1): "optics_n24.json", ("n32", 32, 25, 0.1): "optics_n32.json",
                ("n16", 16, 25, 0.1): "optics_n16.json", ("n12", 12, 25, 0.1): "optics_n12.json",
                ("nt17", 24, 17, 0.1): "optics_nt17.json", ("nt49", 24, 49, 0.1): "optics_nt49.json",
                ("amp05", 24, 25, 0.05): "optics_amp05.json"}
    fn = prev_map.get((tag, N, nt, amp))
    if fn:
        prev = json.load(open(os.path.expanduser(f"{PREV}/{fn}")))["parent_row"]
        keys = [k for k in prev if isinstance(prev[k], (int, float))]
        equiv = max(abs(float(row[k]) - float(prev[k])) for k in keys)
    d = dict(tag=tag, N=N, nt=nt, tf=tf, amplitude=amp,
             parent_row={k: (float(v) if isinstance(v, float) else v)
                         for k, v in row.items()},
             parent_row_maxdiff_vs_v152403=equiv,
             collector_max_imag=col.max_imag,
             wall_secs=time.time() - t0, events=events)
    with open(path, "w") as f:
        json.dump(d, f, indent=1)
    print(f"[{tag}] wrote {path} ({d['wall_secs']:.1f}s, equiv={equiv})")
    return d

if __name__ == "__main__":
    jobs = {"n24": (24, 25, 0.1), "n32": (32, 25, 0.1), "n48": (48, 25, 0.1), "n48nt17": (48, 17, 0.1),
            "nt17": (24, 17, 0.1), "nt49": (24, 49, 0.1),
            "n32nt49": (32, 49, 0.1), "amp05": (32, 25, 0.05),
            "n64": (64, 17, 0.1)}
    for tag in (sys.argv[1:] or list(jobs)):
        N, nt, amp = jobs[tag]
        run_config(tag, N, nt, amp)
    print("GATE2534 RUNS DONE")
