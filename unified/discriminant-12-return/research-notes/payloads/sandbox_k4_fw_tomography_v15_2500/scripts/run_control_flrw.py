#!/usr/bin/env python3
"""Stage 2 control: analytic coasting FLRW through the GENERAL
coordinate route + decomposition route. Must reproduce gate 2577
relative angles (beta=.2: 10.120758558452167 deg; beta=.4:
43.83039036459447 deg), the 2576 cancellation [B^-1 C B]_sp = 0,
and W_dec == R_coord, W_flatmatched == W_dec."""
import json, sys
import numpy as np
sys.path.insert(0, ".")
import fw

prov = fw.FLRWProvider()
EXPECT = {0.2: 10.120758558452167, 0.4: 43.83039036459447}
out = {}
for beta in (0.2, 0.4):
    res = {}
    for sg in (1, -1):
        p = fw.Path(beta, sg)
        r = fw.transport_coordinate(prov, p)
        res[sg] = r
    rel = fw.rel_rotation(res[-1]["R"], res[1]["R"])
    # decomposition route, sign +1
    p = fw.Path(beta, 1)
    Wdec, nfev = fw.transport_decomposition(prov, p)
    Rcoord = res[1]["R"]
    # cancellation: max |conn block| over samples
    cmax = 0.0
    for s in np.linspace(0.02, 0.98, 25):
        Om, bb, cb, v = fw.omega_split(prov, p, s)
        cmax = max(cmax, float(np.max(np.abs(cb))))
    # matched flat comparator driven by FLRW v(s) history
    def v_of_s(s, p=p):
        return fw.omega_split(prov, p, float(s))[3]
    Wflat = fw.transport_flat_matched(v_of_s)
    entry = dict(
        rel_angle_deg=rel["angle_deg"],
        rel_signed_z_deg=rel["signed_z_deg"],
        expected_deg=EXPECT[beta],
        rel_err_deg=abs(rel["angle_deg"] - EXPECT[beta]),
        tau_plus=res[1]["tau"], tau_minus=res[-1]["tau"],
        tau_pair_diff=abs(res[1]["tau"] - res[-1]["tau"]),
        diag_plus=res[1]["diag"], diag_minus=res[-1]["diag"],
        Wdec_vs_Rcoord_maxerr=float(np.max(np.abs(Wdec - Rcoord))),
        conn_block_max=cmax,
        Wflat_vs_Wdec_maxerr=float(np.max(np.abs(Wflat - Wdec))),
        dec_nfev=nfev)
    out[str(beta)] = entry
    print(json.dumps(entry, indent=1), flush=True)
json.dump(out, open("outputs_control_flrw.json", "w"), indent=1)
ok = all(out[str(b)]["rel_err_deg"] < 1e-6
         and out[str(b)]["Wdec_vs_Rcoord_maxerr"] < 1e-7
         and out[str(b)]["conn_block_max"] < 1e-7
         and out[str(b)]["Wflat_vs_Wdec_maxerr"] < 1e-7
         for b in (0.2, 0.4))
print("CONTROL_FLRW", "PASS" if ok else "FAIL")
