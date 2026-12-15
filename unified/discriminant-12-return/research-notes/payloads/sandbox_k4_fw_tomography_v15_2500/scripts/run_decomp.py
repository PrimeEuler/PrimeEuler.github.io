#!/usr/bin/env python3
"""Gate 2578 items 5-6 at N24 (origin paths):
- decomposition route (canonical boost-frame equation in the
  slice-normal tetrad) vs coordinate route;
- matched flat Thomas comparator from the actual peculiar velocity
  history (distinguished from same-coordinate background subtraction);
- tetrad-gauge test: smooth spatial rotation R_z(phi(s)),
  phi = (pi/2) sin(2 pi s) (identity at both endpoints): full
  relative rotation invariant, decomposition terms vary."""
import json, os, sys, time
import numpy as np
sys.path.insert(0, ".")
import fw
import run_field

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "decomp")
os.makedirs(OUT, exist_ok=True)


def one(amp, beta):
    tag = f"N24_a{amp}_b{beta}"
    fp = os.path.join(OUT, tag + ".json")
    if os.path.exists(fp):
        print(f"[dec] {tag}: checkpoint hit", flush=True)
        return json.load(open(fp))
    prov, meta = run_field.get_provider(24, amp, 25)
    t0 = time.time()
    p = fw.Path(beta, 1)
    Wdec, nfev = fw.transport_decomposition(prov, p)
    coord = run_field.run_case(f"origin_N24_a{amp}_b{beta}", 24, amp,
                                25, beta)
    Rcoord = np.array(coord["R_plus"])

    def v_of_s(s):
        return fw.omega_split(prov, p, float(s))[3]
    Wflat = fw.transport_flat_matched(v_of_s)

    def rot(s):
        phi = (np.pi / 2) * np.sin(2 * np.pi * s)
        c, sn = np.cos(phi), np.sin(phi)
        return np.array([[c, -sn, 0.0], [sn, c, 0.0], [0.0, 0.0, 1.0]])
    Wgauge, nfev_g = fw.transport_decomposition(prov, p, rot=rot)
    # pointwise Omega difference between gauges (decomposition varies)
    om_diff = 0.0; conn_diff = 0.0
    for s in np.linspace(0.05, 0.95, 19):
        O1, bb1, cb1, _ = fw.omega_split(prov, p, s)
        O2, bb2, cb2, _ = fw.omega_split(prov, p, s, rot=rot)
        om_diff = max(om_diff, float(np.max(np.abs(O1 - O2))))
        conn_diff = max(conn_diff, float(np.max(np.abs(cb1 - cb2))))
    out = dict(tag=tag, amp=amp, beta=beta,
               W_dec=Wdec.tolist(), R_coord=Rcoord.tolist(),
               dec_vs_coord_maxerr=float(np.max(np.abs(Wdec - Rcoord))),
               W_flatmatched=Wflat.tolist(),
               flatmatched_vs_dec_maxerr=float(
                   np.max(np.abs(Wflat - Wdec))),
               flatmatched_vs_coord_angle_deg=fw.axis_angle(
                   Wflat.T @ Rcoord)["angle_deg"],
               W_gauge=Wgauge.tolist(),
               gauge_vs_dec_maxerr=float(np.max(np.abs(Wgauge - Wdec))),
               omega_pointwise_gauge_diff=om_diff,
               conn_block_gauge_diff=conn_diff,
               dec_nfev=nfev, dec_gauge_nfev=nfev_g,
               wall_s=time.time() - t0)
    json.dump(out, open(fp, "w"), indent=1)
    print(f"[dec] {tag}: dec-coord={out['dec_vs_coord_maxerr']:.3g} "
          f"gauge={out['gauge_vs_dec_maxerr']:.3g} "
          f"flatmatch ang={out['flatmatched_vs_coord_angle_deg']:.6f} "
          f"wall={out['wall_s']:.0f}s", flush=True)
    return out


if __name__ == "__main__":
    for amp, beta in [(0.1, 0.4), (0.1, 0.2), (0.0, 0.4), (0.05, 0.4)]:
        one(amp, beta)
    print("ALL_DECOMP_DONE")
