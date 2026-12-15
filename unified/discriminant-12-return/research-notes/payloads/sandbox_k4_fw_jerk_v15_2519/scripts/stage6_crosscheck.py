#!/usr/bin/env python3
"""Stage 6 (gate 2601 of v15.2518, added while this return was in
flight): derivative-free jerk-correction cross-check.

(a) Theta_jerk via int xi x j dtau (stage 3, uses differentiated a)
    vs int a x dxi/dtau dtau (uses the accelerometer history a(tau)
    directly; equal by parts for common endpoints, gate 2595/2601).
(b) Accelerometer histories on both excursion paths: proper
    acceleration of the +/- beta straight paths projected into the
    central FW triad at the same reference time; pair mean compared
    to the independently evaluated central a (gate 2600/2601 claim:
    mean = central a + O(beta^2))."""
import json, os, sys
import numpy as np
from scipy.interpolate import CubicSpline
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, "/home/hatch/workspace/d12/lane_b/sandbox/runs/fw_k4_v2493")
import lib2598 as L
import fw
import run_field
import stage3_predict as S3

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(HERE, "outputs")
DCHI = S3.DCHI


def main():
    prov, samp, M_spl, j_spl = S3.central_fields(0.1, 25)
    ss = samp["s"]; dtauds = samp["dtauds"]; tau = samp["tau"]
    Y = samp["Y"]
    A_fw = samp["A_fw"]  # central acceleration, FW components
    gs = []
    for n in range(len(ss)):
        g, _ = prov.metric_g_dg(samp["t"][n], samp["X"][n])
        gs.append(g)
    gs = np.array(gs)
    a_spl = [CubicSpline(tau, A_fw[:, i]) for i in range(3)]
    out = dict(per_axis={})
    for k in range(3):
        beta = 0.04
        dX = np.zeros((len(ss), 3))
        dX[:, k] = 2 * (beta * DCHI / np.pi) * np.sin(np.pi * ss) ** 2
        V = np.zeros((len(ss), 4)); V[:, 1:] = dX
        W = np.einsum('nm,nmk->nk', V, gs)
        xi = np.einsum('nk,nki->ni', W, Y)
        # d xi / d tau by spline in tau
        xi_spl = [CubicSpline(tau, xi[:, i]) for i in range(3)]
        dxi = np.array([xi_spl[i](tau, 1) for i in range(3)]).T
        a_tau = np.array([a_spl[i](tau) for i in range(3)]).T
        integ_alt = np.cross(a_tau, dxi) * dtauds[:, None]
        th_alt = np.trapz(integ_alt, ss, axis=0)
        st = json.load(open(os.path.join(OUT, "stage3_prediction.json")))
        th_jerk = np.array(st["prediction_nt25"][f"ax{k}_b{beta}"]["jerk"])
        # (b) accelerometer histories on both paths
        acc = {}
        for sg in (1, -1):
            p = fw.StraightPath(beta, sg, ti=L.TI, tf=L.TF, base=L.BASE,
                                axis=k)
            Aproj = []
            for n in range(len(ss)):
                kin = fw.worldline_kinematics(prov, p, float(ss[n]))
                Aproj.append(kin["A"] @ gs[n] @ Y[n])
            acc[sg] = np.array(Aproj)
        mean_pair = 0.5 * (acc[1] + acc[-1])
        dev = np.max(np.abs(mean_pair - A_fw))
        rel = dev / np.max(np.linalg.norm(A_fw, axis=1))
        out["per_axis"][f"ax{k}"] = dict(
            jerk_int_xi_cross_j=th_jerk.tolist(),
            jerk_int_a_cross_dxi=th_alt.tolist(),
            parts_agreement_maxabs=float(np.max(np.abs(th_alt - th_jerk))),
            accel_pair_mean_vs_central_maxabs=float(dev),
            accel_pair_mean_vs_central_rel=float(rel),
            accel_asym_maxabs=float(np.max(np.abs(acc[1] - acc[-1]))))
        print(f"ax{k}: parts agree {np.max(np.abs(th_alt-th_jerk)):.3e} rad; "
              f"pair-mean a vs central a: max {dev:.3e} (rel {rel:.2e})",
              flush=True)
    json.dump(out, open(os.path.join(OUT, "stage6_crosscheck.json"), "w"),
              indent=1)
    print("STAGE6_DONE")


if __name__ == "__main__":
    main()
