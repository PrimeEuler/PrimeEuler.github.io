#!/usr/bin/env python3
"""Gate 2539 verification: disk-backed arbitrary-event evaluator.
Checks: (1) snapshot parent rows vs deposited v15.2405 rows;
(2) node reproduction vs the curv point pipeline (values exact,
derivatives stencil-width-limited); (3) off-node times vs a direct
nt=41 run whose nodes land on the evaluation times; (4) derivative
continuity across stencil switches and FD consistency; (5) tetrad /
null normalization at arbitrary events; (6) memory footprint.
No extrapolation is permitted by construction (evaluator raises)."""
import json, os, resource, sys
import numpy as np
sys.path.insert(0, ".")
sys.path.insert(0, "../src")
import runner_core2
from curv import (PointCollector, build_metric_series, metric_at, curvature,
                  tetrad, POINTS, CENTER)
from evaluator import DiskEvaluator
from snapshots import write_snapshots

PRIOR = "/home/hatch/workspace/d12/lane_b/sandbox/runs/" \
        "2026-12-12-v152426-curvature-handoff/outputs"


def point_series(N, nt, amp):
    grid_out = {}
    col = PointCollector(grid_out)
    def cb(t, phi, psi, Bv, h0, hom, sh, p0, p1, v0, v1):
        col(t, phi, psi, Bv, h0, hom, sh)
    row = runner_core2.run(N, nt=nt, tf=1.08, amplitude=amp, on_step=cb,
                           grid_out=grid_out)
    return build_metric_series(col), row


def ric_of(g, dg, ddg):
    c = curvature(g, dg, ddg)
    return c["Ric"], c["Rsc"]


def main():
    out = {}
    # snapshots n16 (n24 already written by the mode audit)
    meta16 = write_snapshots(16, 25, 0.1, "../outputs/snaps_n16")
    meta24 = json.load(open("../outputs/snaps_n24/meta.json"))
    # (1) parent rows vs deposited
    dep24 = json.load(open(f"{PRIOR}/g2535_n24.json"))["parent_row"]
    dep16 = json.load(open(f"{PRIOR}/g2535_n16.json"))["parent_row"]
    out["parent_row_diff_n24"] = max(
        abs(meta24["parent_row"][k] - dep24[k]) for k in dep24
        if isinstance(dep24[k], float))
    out["parent_row_diff_n16"] = max(
        abs(meta16["parent_row"][k] - dep16[k]) for k in dep16
        if isinstance(dep16[k], float))
    out["snap_disk_bytes"] = {
        d: sum(os.path.getsize(os.path.join(f"../outputs/{d}", f))
               for f in os.listdir(f"../outputs/{d}"))
        for d in ("snaps_n16", "snaps_n24")}
    ev = DiskEvaluator("../outputs/snaps_n24", meta24)
    # (2) node reproduction vs curv pipeline (nt=25 series)
    series25, _ = point_series(24, 25, 0.1)
    ts25 = series25["origin"]["ts"]
    node_checks = {}
    for tt in (1.0, 1.02, 1.04, 1.06):
        j = int(np.argmin(np.abs(ts25 - tt)))
        for name, delta in POINTS.items():
            X = CENTER + delta
            g_e, dg_e, ddg_e = ev.metric(tt, X)
            g_c, dg_c, ddg_c = metric_at(series25[name], j, route="A",
                                         width=7)
            Ric_e, _ = ric_of(g_e, dg_e, ddg_e)
            Ric_c, _ = ric_of(g_c, dg_c, ddg_c)
            node_checks[f"{name}@{tt}"] = dict(
                dg_max=float(np.abs(g_e - g_c).max()),
                dRic_max=float(np.abs(Ric_e - Ric_c).max()))
    out["node_reproduction"] = node_checks
    # (3) off-node vs direct nt=41 run
    series41, _ = point_series(24, 41, 0.1)
    ts41 = series41["origin"]["ts"]
    off = {}
    for tt in (1.01, 1.03, 1.05):
        j = int(np.argmin(np.abs(ts41 - tt)))
        assert abs(ts41[j] - tt) < 1e-12
        for name, delta in POINTS.items():
            X = CENTER + delta
            g_e, dg_e, ddg_e = ev.metric(tt, X)
            g_c, dg_c, ddg_c = metric_at(series41[name], j, route="A",
                                         width=7)
            Ric_e, _ = ric_of(g_e, dg_e, ddg_e)
            Ric_c, _ = ric_of(g_c, dg_c, ddg_c)
            off[f"{name}@{tt}"] = dict(
                dg_max=float(np.abs(g_e - g_c).max()),
                dRic_max=float(np.abs(Ric_e - Ric_c).max()))
    out["offnode_vs_direct_nt41"] = off
    # (4) derivative continuity + FD consistency
    X = CENTER + POINTS["offcenter"]
    cont = {}
    for tb in (1.0133, 1.0333):
        gm, dgm, _ = ev.metric(tb - 1e-6, X)
        gp, dgp, _ = ev.metric(tb + 1e-6, X)
        cont[f"jump@{tb}"] = dict(
            g_jump=float(np.abs(gp - gm).max()),
            dgdt_jump=float(np.abs(dgp[0] - dgm[0]).max()))
    g0, dg0, _ = ev.metric(1.03, X)
    for dt in (1e-3, 1e-4):
        gp, _, _ = ev.metric(1.03 + dt, X)
        gm, _, _ = ev.metric(1.03 - dt, X)
        fd = (gp - gm) / (2 * dt)
        cont[f"fd_consistency_dt{dt}"] = float(np.abs(fd - dg0[0]).max())
    out["derivative_continuity"] = cont
    # (5) tetrad / null normalization at arbitrary events
    norms = {}
    for (tt, name) in [(1.017, "generic"), (1.043, "offcenter"),
                       (1.055, "origin")]:
        X = CENTER + POINTS[name]
        g, dg, ddg = ev.metric(tt, X)
        e = tetrad(g)
        eta = np.diag([-1., 1, 1, 1])
        gram = e @ g @ e.T
        k = e[0] + e[1]
        norms[f"{name}@{tt}"] = dict(
            gram_err=float(np.abs(gram - eta).max()),
            null_norm=float(abs(k @ g @ k)),
            gginv_err=float(np.abs(g @ np.linalg.inv(g)
                                     - np.eye(4)).max()))
    out["normalization"] = norms
    # extrapolation refusal
    try:
        ev.metric(1.09, X)
        out["extrapolation_refused"] = False
    except ValueError:
        out["extrapolation_refused"] = True
    # (6) memory: peak RSS of this process after many evaluations
    for i in range(50):
        ev.metric(1.0 + 0.001 * i, X)
    out["peak_rss_mb"] = resource.getrusage(
        resource.RUSAGE_SELF).ru_maxrss / 1024.0
    out["stencil_nodes_held"] = ev.width
    with open("../outputs/g2539_verification.json", "w") as f:
        json.dump(out, f, indent=1)
    print(json.dumps({k: (v if not isinstance(v, dict) else "...")
                      for k, v in out.items()}, indent=1))
    print("GATE2539 VERIFICATION DONE")


if __name__ == "__main__":
    main()
