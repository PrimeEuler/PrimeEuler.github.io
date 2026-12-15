#!/usr/bin/env python3
"""Stage 2 (gate 2598): central coordinate-rest worldline at the
off-center event -- FW tetrad from the actual canonical endpoint rest
tetrad, U/A/jerk (two routes, FD convergence), Route-A M along the
worldline in the FW tetrad (+ slice-normal correct/as-is accounting).
Configs: (A=0.1, N24, nt25) primary, (A=0, N24, nt25) control,
(A=0.1, N24, nt49) temporal refinement."""
import json, os, sys, time
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, "/home/hatch/workspace/d12/lane_b/sandbox/runs/fw_k4_v2493")
import lib2598 as L
import fw
import run_field
from extract import extract_M as extract_M_asis

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(HERE, "outputs")
os.makedirs(OUT, exist_ok=True)
NS = 801
NEX = 65


def run_config(amp, nt, tag):
    fp = os.path.join(OUT, f"central_{tag}.json")
    if os.path.exists(fp):
        print(f"[stage2] {tag}: checkpoint hit", flush=True)
        return json.load(open(fp))
    t0 = time.time()
    prov, meta = run_field.get_provider(24, amp, nt)
    ev = prov.ev
    run = L.integrate_central(prov)
    ss = np.linspace(0, 1, NS)
    samp = L.sample_central(prov, run, ss)
    # diagnostics
    gram = 0.0; uds = 0.0; uorth = 0.0
    for n in range(NS):
        kin_g = None
        Y = samp["Y"][n]; U = samp["U"][n]; A = samp["A"][n]
        # recompute g at sample for diagnostics from kinematics store:
        # use provider directly (cheap enough at this count)
        g, _ = prov.metric_g_dg(samp["t"][n], samp["X"][n])
        gram = max(gram, np.max(np.abs(Y.T @ g @ Y - np.eye(3))))
        uds = max(uds, np.max(np.abs(U @ g @ Y)))
        uorth = max(uorth, abs(U @ g @ A))
    diag = dict(gram_max=gram, udots_max=uds, uorth_a_max=uorth,
                tau_f=float(samp["tau"][-1]), nfev=run["nfev"])
    # jerk route 1 with FD convergence + route 2
    r1 = L.jerk_routes(samp)
    conv = {}
    names = list(r1.keys())
    for a, b in zip(names[:-1], names[1:]):
        ja = r1[a]; jb = r1[b]
        # compare on common interior tau grid (a's grid)
        jb_i = np.array([np.interp(ja["tau"], jb["tau"], jb["j"][:, i])
                         for i in range(3)]).T
        conv[f"{a}_vs_{b}"] = float(np.max(np.abs(ja["j"] - jb_i)))
    r2 = L.jerk_route2(prov, run["path"], samp)
    finest = r1[names[-1]]
    r2_on_finest = np.array([np.interp(finest["tau"], r2["tau"],
                                       r2["j"][:, i]) for i in range(3)]).T
    route_agree = float(np.max(np.abs(finest["j"] - r2_on_finest)))
    route_agree_rms = float(np.sqrt(np.mean((finest["j"] - r2_on_finest) ** 2)))
    # jerk averages: sin^2(pi s) weight and plain tau mean (route 1 finest)
    tt = finest["tau"]; jj = finest["j"]
    s_of = np.interp(tt, samp["tau"], samp["s"])
    wsin = np.sin(np.pi * s_of) ** 2
    j_sin2 = np.average(jj, axis=0, weights=wsin)
    j_mean = np.average(jj, axis=0, weights=np.gradient(tt))
    # extraction along the worldline (FW tetrad; slice-normal correct
    # and as-is for accounting)
    ex_s = np.linspace(0, 1, NEX)
    ex = L.sample_central(prov, run, ex_s)
    M_fw = []; M_sn = []; M_asis = []
    id_fw = 0.0; id_sn = 0.0
    for n in range(NEX):
        t = ex["t"][n]; X = ex["X"][n]
        g, dg, ddg = ev.metric(t, X)
        Tfw = np.column_stack([ex["U"][n], ex["Y"][n]])
        r_fw = L.extract_M_correct(g, dg, ddg, Tfw)
        M_fw.append(r_fw["M"]); id_fw = max(id_fw, r_fw["identity_resid"])
        Tsn = fw.slice_normal_tetrad(g, np.linalg.inv(g))
        r_sn = L.extract_M_correct(g, dg, ddg, Tsn)
        M_sn.append(r_sn["M"]); id_sn = max(id_sn, r_sn["identity_resid"])
        M_asis.append(extract_M_asis(g, dg, ddg, Tsn)["M"])
    M_fw = np.array(M_fw); M_sn = np.array(M_sn); M_asis = np.array(M_asis)
    out = dict(tag=tag, amp=amp, nt=nt, N=24, base=L.BASE.tolist(),
               ti=L.TI, tf=L.TF, diag=diag,
               jerk_conv=conv, jerk_route_agree_max=route_agree,
               jerk_route_agree_rms=route_agree_rms,
               jerk_sin2_avg=j_sin2.tolist(), jerk_tau_mean=j_mean.tolist(),
               jerk_finest=dict(tau=finest["tau"].tolist(),
                                j=finest["j"].tolist()),
               A_fw=dict(s=samp["s"].tolist(), tau=samp["tau"].tolist(),
                         A=samp["A_fw"].tolist()),
               A_norm_max=float(np.max(np.linalg.norm(samp["A_fw"], axis=1))),
               ex=dict(s=ex_s.tolist(), tau=ex["tau"].tolist(),
                       M_fw=M_fw.tolist(), M_sn=M_sn.tolist(),
                       M_sn_asis=M_asis.tolist(),
                       id_resid_fw=id_fw, id_resid_sn=id_sn,
                       M_sn_vs_asis_max=float(np.max(np.abs(M_sn - M_asis)))),
               wall_s=time.time() - t0)
    json.dump(out, open(fp, "w"), indent=1)
    print(f"[stage2] {tag}: tau_f={diag['tau_f']:.9f} gram={gram:.2e} "
          f"jerk routes agree max={route_agree:.3e} "
          f"j_sin2={np.round(j_sin2, 6)} wall={out['wall_s']:.0f}s",
          flush=True)
    return out


def main():
    run_config(0.1, 25, "a0.1_nt25")
    run_config(0.0, 25, "a0.0_nt25")
    run_config(0.1, 49, "a0.1_nt49")
    print("STAGE2_DONE")


if __name__ == "__main__":
    main()
