#!/usr/bin/env python3
"""Step 1 of the v15.2436 sandbox request: curvature/source convergence
at the radar event (origin, t_i = 1.02), A = 0.1.

Per config (N, nt): point-sampled frozen-runner series (v15.2428
pipeline, unchanged), then at the target events:
  - full_A7: FULL curvature operator on the assembled metric
    (Fornberg width-7 time differences) -> tetrad E^R, E, B, Ric, Rsc.
    This is the headline route (NOT the v15.2428 linearized branch).
  - lin_A7: linearized-in-h branch (continuity/cross-check only).
  - eps-diff (step 4 curvature side): centred epsilon-difference
    (eps = 1e-3) of the FULL operator along (g - g_bg); delta E^R and
    delta Ric of the blend observables, i.e. the strict
    amplitude-linearization of the same full-operator observable.
Checkpointed per config; peak RSS recorded per process.
"""
import json, os, resource, sys, time
import numpy as np
sys.path.insert(0, ".")
sys.path.insert(0, "../src")
import runner_core
from curv import (PointCollector, build_metric_series, metric_at, curvature,
                  tetrad, to_tetrad, to_tetrad2, decompose,
                  background_metric, background_gamma, POINTS)

EVENTS = [("origin", 1.0), ("origin", 1.02), ("offcenter", 1.02),
          ("generic", 1.02)]


def full_products(series, j0, t):
    g, dg, ddg = metric_at(series, j0, route="A", width=7)
    cur = curvature(g, dg, ddg)
    e = tetrad(g)
    Rlow_t = to_tetrad(cur["Rlow"], e)
    Ric_t = to_tetrad2(cur["Ric"], e)
    C_t = to_tetrad(cur["C"], e)
    ER, E, B, opt = decompose(Rlow_t, Ric_t, C_t)
    return dict(ER=ER, E=E, B=B, Ric=Ric_t, Rsc=cur["Rsc"],
                opt={k: dict(even=v["even"].tolist(), odd=v["odd"].tolist(),
                             Ric_ll=v["Ric_ll"]) for k, v in opt.items()})


def lin_ER(series, j0, t):
    gb, dgb, ddgb, ginvb = background_metric(t)
    GamBG, Rbg = background_gamma(t)
    g, dg, ddg = metric_at(series, j0, route="A", width=7)
    cur = curvature(g, dg, ddg,
                    linearized_bg=(ginvb, dgb, ddgb, GamBG, Rbg))
    e = tetrad(g)
    ER, E, B, _ = decompose(to_tetrad(cur["Rlow"], e),
                            to_tetrad2(cur["Ric"], e),
                            to_tetrad(cur["C"], e))
    return ER, to_tetrad2(cur["Ric"], e)


def bg_series(ts):
    n = len(ts)
    G = np.zeros((n, 10)); GX = np.zeros((n, 10, 3)); GXX = np.zeros((n, 10, 6))
    for j, t in enumerate(ts):
        a = t / np.sqrt(3.0)
        G[j, 0] = -1.0
        G[j, 4] = G[j, 5] = G[j, 6] = a * a
    return dict(ts=ts, G=G, GX=GX, GXX=GXX)


def blend(series, bgs, eps):
    return dict(ts=series["ts"],
                G=bgs["G"] + eps * (series["G"] - bgs["G"]),
                GX=bgs["GX"] + eps * (series["GX"] - bgs["GX"]),
                GXX=bgs["GXX"] + eps * (series["GXX"] - bgs["GXX"]))


def run_config(tag, N, nt, amp=0.1, tf=1.08):
    path = f"../outputs/step1_{tag}.json"
    if os.path.exists(path):
        print(f"[{tag}] checkpoint hit"); return json.load(open(path))
    grid_out = {}
    col = PointCollector(grid_out)
    t0 = time.time()
    row = runner_core.run(N, nt=nt, tf=tf, amplitude=amp, on_step=col,
                          grid_out=grid_out)
    series_all = build_metric_series(col)
    ts = series_all["origin"]["ts"]
    bgs = bg_series(ts)
    events = {}
    for name, tt in EVENTS:
        j0 = int(np.argmin(np.abs(ts - tt)))
        assert abs(ts[j0] - tt) < 1e-9, (tt, ts[j0])
        ser = series_all[name]
        fp = full_products(ser, j0, tt)
        ERl, Ricl = lin_ER(ser, j0, tt)
        eps = 1e-3
        ERp = full_products(blend(ser, bgs, eps), j0, tt)
        ERm = full_products(blend(ser, bgs, -eps), j0, tt)
        dER = (ERp["ER"] - ERm["ER"]) / (2 * eps)
        dRic = (ERp["Ric"] - ERm["Ric"]) / (2 * eps)
        events[f"{name}@{tt}"] = dict(
            full_A7=dict(ER=fp["ER"].tolist(), E=fp["E"].tolist(),
                         B=fp["B"].tolist(), Ric=fp["Ric"].tolist(),
                         Rsc=fp["Rsc"], opt=fp["opt"]),
            lin_A7=dict(ER=ERl.tolist(), Ric=Ricl.tolist()),
            epsdiff=dict(ER=dER.tolist(), Ric=dRic.tolist(), eps=eps),
            ER_full_minus_epsdiff=float(np.abs(fp["ER"] - dER).max()),
            Ric_full_minus_epsdiff=float(np.abs(fp["Ric"] - dRic).max()))
    d = dict(tag=tag, N=N, nt=nt, tf=tf, amplitude=amp,
             parent_row={k: (float(v) if isinstance(v, float) else v)
                         for k, v in row.items()},
             collector_max_imag=col.max_imag,
             wall_secs=time.time() - t0,
             peak_rss_mb=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 1024.0,
             events=events)
    with open(path, "w") as f:
        json.dump(d, f, indent=1)
    print(f"[{tag}] wrote {path} ({d['wall_secs']:.1f}s, "
          f"peak {d['peak_rss_mb']:.0f} MB)")
    return d


if __name__ == "__main__":
    jobs = {"n24nt25": (24, 25), "n32nt25": (32, 25),
            "n48nt25": (48, 25), "n48nt17": (48, 17),
            "n64nt9": (64, 9), "n64nt13": (64, 13), "n64nt17": (64, 17)}
    for tag in sys.argv[1:]:
        N, nt = jobs[tag]
        run_config(tag, N, nt)
    print("STEP1 DONE")
