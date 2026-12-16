#!/usr/bin/env python3
"""Stage 2 (gate 2638 handoff item 1): fresh full-matrix archive.

For one (N, nt, amplitude) job: run the FROZEN producer (runner_core,
unchanged), collect point series at origin/offcenter/generic exactly as
v15.2441 step1, and at t=1.02 extract in the ONE calibrated tetrad
(curv.tetrad: unit slice normal, then Gram-Schmidt x,y,z):
  E^R, K (direct double-dual AND via the gate-2635 identity),
  M (gate-2580 mixed block, v15.2519-corrected transform convention),
  Ric (4x4), Weyl electric E, magnetic B (both conventions), full
  Weyl C_t and full Rlow_t, optical even/odd matrices, tetrad itself.
Checkpointed: one JSON per job; existing output = skip.
Usage: stage2_archive.py N nt amp outname
"""
import json
import os
import resource
import sys
import time

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
RUN = os.path.dirname(HERE)
RAD = "/home/hatch/workspace/d12/lane_b/sandbox/runs/" \
      "2026-12-12-v152436-radar-convergence"
sys.path.insert(0, os.path.join(RAD, "src"))
sys.path.insert(0, os.path.join(RAD, "work"))
import runner_core  # noqa: E402
from curv import (EPS, POINTS, PointCollector, build_metric_series,  # noqa: E402
                  curvature, decompose, identity_checks, metric_at,
                  tetrad, to_tetrad, to_tetrad2)

T_EV = 1.02
K0 = 1.0 / T_EV**2


def stf(A):
    return A - np.trace(A) / 3.0 * np.eye(3)


def extended_products(series, j0):
    g, dg, ddg = metric_at(series, j0, route="A", width=7)
    cur = curvature(g, dg, ddg)
    e = tetrad(g)
    Rlow_t = to_tetrad(cur["Rlow"], e)
    Ric_t = to_tetrad2(cur["Ric"], e)
    C_t = to_tetrad(cur["C"], e)
    ER, E, B, opt = decompose(Rlow_t, Ric_t, C_t)
    # K: direct double-dual of the spatial Riemann block
    Rsp = Rlow_t[1:, 1:, 1:, 1:]
    K = 0.25 * np.einsum('iab,jcd,abcd->ij', EPS, EPS, Rsp)
    # K via gate-2635 identity
    Ric_sp = Ric_t[1:, 1:]
    trER = float(np.trace(ER))
    trK_id = (float(np.trace(Ric_sp)) + trER) / 2.0
    K_id = trK_id * np.eye(3) - Ric_sp - ER
    # M: gate-2580 mixed block, corrected (columns) transform convention
    M = -0.5 * np.einsum('iab,abk->ik', EPS, Rlow_t[1:, 1:, 0, 1:])
    B_ext = 0.5 * np.einsum('iab,kab->ki', EPS, C_t[1:, 0, 1:, 1:])
    Ric0 = Ric_t[0, 1:]
    M_ident = B_ext.T + 0.5 * np.einsum('ikj,j->ik', EPS, Ric0)
    # algebraic identity checks on the coordinate tensors
    ginv = np.linalg.inv(g)
    Rmix = np.einsum('am,mnrs->anrs', ginv, cur["Rlow"])
    chk = identity_checks(Rmix, cur["Rlow"], cur["Ric"], cur["C"], g)
    trK = float(np.trace(K))
    dK = K - K0 * np.eye(3)
    nER, ndK = np.linalg.norm(ER), np.linalg.norm(dK)
    opt_tr = {}
    for axn in "xyz":
        o = opt[axn]
        opt_tr[axn] = float(np.trace(np.array(o["even"])))
    out = dict(
        tetrad=e.tolist(),
        ER=ER.tolist(), K=K.tolist(), K_identity=K_id.tolist(),
        M=M.tolist(), B=B.tolist(), B_extract=B_ext.tolist(),
        Ric=Ric_t.tolist(), E=E.tolist(),
        Weyl_C=C_t.tolist(), Rlow=Rlow_t.tolist(),
        Rsc=float(cur["Rsc"]),
        opt={k: dict(even=v["even"].tolist(), odd=v["odd"].tolist(),
                     Ric_ll=v["Ric_ll"],
                     trace_plus=v["trace_plus"],
                     trace_minus=v["trace_minus"])
             for k, v in opt.items()},
        checks=dict(
            K_direct_minus_identity=float(np.max(np.abs(K - K_id))),
            M_identity_resid=float(np.max(np.abs(M - M_ident))),
            trER_minus_Ric00=trER - float(Ric_t[0, 0]),
            trK_direct_minus_identity=trK - trK_id,
            opt_identity_max=float(max(
                abs(opt_tr[a] - (float(Ric_t[0, 0])
                                 + float(Ric_t[i + 1, i + 1])))
                for i, a in enumerate("xyz"))),
            **chk),
        scalars=dict(
            trER=trER, trK=trK, Q=-trER / trK if trK != 0 else None,
            trRic_sp=float(np.trace(Ric_sp)),
            D_balance=float(np.linalg.norm(stf(Ric_sp))
                            / (2 * np.linalg.norm(E))),
            W_norm=float(np.linalg.norm(E)),
            STFP_norm=float(np.linalg.norm(stf(Ric_sp))),
            cosine_minusER_dK=float(np.sum(-ER * dK) / (nER * ndK))
            if nER > 0 and ndK > 0 else None,
            opt_trO_even=opt_tr,
            offdiag_max=dict(
                ER=float(np.max(np.abs(ER - np.diag(np.diag(ER))))),
                K=float(np.max(np.abs(K - np.diag(np.diag(K))))),
                M=float(np.max(np.abs(M - np.diag(np.diag(M))))),
                Ric_sp=float(np.max(np.abs(
                    Ric_sp - np.diag(np.diag(Ric_sp))))),
                Ric_0i=float(np.max(np.abs(Ric0))),
                E=float(np.max(np.abs(E - np.diag(np.diag(E))))),
                B=float(np.max(np.abs(B - np.diag(np.diag(B)))))),
        ))
    return out


def main():
    N, nt, amp, outname = int(sys.argv[1]), int(sys.argv[2]), \
        float(sys.argv[3]), sys.argv[4]
    path = os.path.join(RUN, "outputs", outname)
    if os.path.exists(path):
        print(f"[{outname}] checkpoint hit", flush=True)
        return
    grid_out = {}
    col = PointCollector(grid_out)
    t0 = time.time()
    row = runner_core.run(N, nt=nt, tf=1.08, amplitude=amp,
                          on_step=col, grid_out=grid_out)
    series_all = build_metric_series(col)
    ts = series_all["origin"]["ts"]
    j0 = int(np.argmin(np.abs(ts - T_EV)))
    assert abs(ts[j0] - T_EV) < 1e-9, (T_EV, ts[j0])
    events = {}
    for name in POINTS:
        events[name] = extended_products(series_all[name], j0)
    d = dict(tag=outname, N=N, nt=nt, tf=1.08, amplitude=amp, t_event=T_EV,
             parent_row={k: (float(v) if isinstance(v, float) else v)
                         for k, v in row.items()},
             collector_max_imag=col.max_imag,
             wall_secs=time.time() - t0,
             peak_rss_mb=resource.getrusage(
                 resource.RUSAGE_SELF).ru_maxrss / 1024.0,
             events=events)
    with open(path, "w") as f:
        json.dump(d, f, indent=1)
    print(f"[{outname}] wrote ({d['wall_secs']:.1f}s, "
          f"peak {d['peak_rss_mb']:.0f} MB)", flush=True)


if __name__ == "__main__":
    main()
