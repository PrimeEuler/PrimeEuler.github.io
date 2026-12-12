#!/usr/bin/env python3
"""Assemble RESULTS tables for the v15.2426 return from raw outputs."""
import json, os
import numpy as np

OUT = "../outputs"
def load(name):
    p = os.path.join(OUT, name)
    return json.load(open(p)) if os.path.exists(p) else None

S = {}

# ---------- Gate 2534 ----------
g34 = {}
for tag in ("n16", "n24", "n32", "n48", "n64", "nt17", "nt49", "n32nt49", "amp05"):
    d = load(f"g2534_{tag}.json")
    if d:
        g34[tag] = d
S["gate2534_configs"] = {tag: dict(N=d["N"], nt=d["nt"], tf=d["tf"],
                                  amplitude=d["amplitude"], wall_secs=d["wall_secs"],
                                  parent_row_maxdiff_vs_v152403=d["parent_row_maxdiff_vs_v152403"],
                                  collector_max_imag=d["collector_max_imag"])
                         for tag, d in g34.items()}

def ident_stats(d, mode):
    mx_id, mx_tr, mx_ev, mx_od, mx_oo = 0, 0, 0, 0, 0
    mx_routeB, mx_width, mx_fl = 0, 0, 0
    for pt in d["events"].values():
        for ev in pt.values():
            e = ev[mode]
            mx_id = max(mx_id, max(e["identity"].values()))
            for ax in e["opt_resid"].values():
                mx_tr = max(mx_tr, ax["trace_plus_resid"], ax["trace_minus_resid"])
                mx_ev = max(mx_ev, ax["even_stf_resid"])
                mx_od = max(mx_od, ax["odd_diag_resid"])
                mx_oo = max(mx_oo, ax["odd_offdiag_resid"])
            mx_routeB = max(mx_routeB, ev[f"diff_routeB_{'lin' if mode.startswith('lin') else 'full'}"])
            mx_width = max(mx_width, ev["diff_width_lin"] if mode.startswith('lin') else 0.0)
            mx_fl = max(mx_fl, ev["diff_full_minus_lin"])
    return dict(identity_max=mx_id, traceO_max=mx_tr, evenSTF_max=mx_ev,
                odd_diag_unccorrected_max=mx_od, odd_offdiag_max=mx_oo,
                routeB_diff_max=mx_routeB, width_diff_max=mx_width,
                full_minus_lin_max=mx_fl)

S["gate2534_identity_floors"] = {}
for tag, d in g34.items():
    S["gate2534_identity_floors"][tag] = {
        "full_A7": ident_stats(d, "full_A7"), "lin_A7": ident_stats(d, "lin_A7")}

# corrected odd identity from stored full-mode tensors
def corrected_odd(d):
    mx = 0.0
    for pt in d["events"].values():
        for ev in pt.values():
            e = ev["full_A7"]
            Ric = np.array(e["Ric_tet"]); B = np.array(e["B"])
            for ai, k in enumerate("xyz"):
                odd = np.array(e["opt"][k]["odd"])
                a, b = (ai + 1) % 3, (ai + 2) % 3
                mx = max(mx, abs(odd[0, 0] + 2 * B[a, b] - Ric[0, ai + 1]),
                         abs(odd[1, 1] - 2 * B[a, b] - Ric[0, ai + 1]))
    return mx
S["gate2534_corrected_odd_identity_max"] = {tag: corrected_odd(d) for tag, d in g34.items()}

# representative tensors: N32 offcenter t=1
d32 = g34.get("n32")
if d32:
    ev = d32["events"]["offcenter"]["1.0"]["lin_A7"]
    S["representative_offcenter_t1_N32"] = dict(
        Ric_tet=ev["Ric_tet"], ER=ev["ER"], E=ev["E"], B=ev["B"],
        opt={k: ev["opt"][k] for k in "xyz"})
# error separation
def ric_off(d):
    return np.array(d["events"]["offcenter"]["1.0"]["lin_A7"]["Ric_tet"])
if all(t in g34 for t in ("n24", "nt17", "nt49")):
    S["temporal_error_N24_offcenter_t1"] = dict(
        nt17_vs_nt25=float(np.abs(ric_off(g34["nt17"]) - ric_off(g34["n24"])).max()),
        nt49_vs_nt25=float(np.abs(ric_off(g34["nt49"]) - ric_off(g34["n24"])).max()))
if all(t in g34 for t in ("n32", "n32nt49")):
    S["temporal_error_N32_offcenter_t1"] = dict(
        nt49_vs_nt25=float(np.abs(ric_off(g34["n32nt49"]) - ric_off(g34["n32"])).max()))
if all(t in g34 for t in ("n24", "n32")):
    S["spatial_change_offcenter_t1"] = dict(
        N24_vs_N32=float(np.abs(ric_off(g34["n24"]) - ric_off(g34["n32"])).max()))
    if "n48" in g34:
        S["spatial_change_offcenter_t1"]["N32_vs_N48"] = float(
            np.abs(ric_off(g34["n32"]) - ric_off(g34["n48"])).max())

S["controls"] = load("controls.json")

# ---------- Gate 2535 ----------
bench = {16: -0.001556802875821, 24: -0.012667024317565, 32: -0.018020015777317,
         48: -0.020950244455599, 64: -0.021295654439038}
S["gate2535_benchmark_source_retained_Qz"] = {str(k): v for k, v in bench.items()}
g35 = {}
for tag in ("n16", "n24", "n32", "n48", "n64", "amp05", "nt49"):
    d = load(f"g2535_{tag}.json")
    if d:
        g35[tag] = d
S["gate2535_Q_offcenter_t1"] = {}
for tag, d in g35.items():
    ev = d["events"]["offcenter"]["1.0"]
    S["gate2535_Q_offcenter_t1"][tag] = dict(
        N=d["N"], nt=d["nt"], amplitude=d["amplitude"],
        Q_metric=ev["Q_metric"], Q_coeff=ev["Q_coeff"], Q_source=ev["Q_source"],
        coeff_minus_metric={k: ev["Q_coeff"][k] - ev["Q_metric"][k] for k in "xyz"},
        metric_minus_source={k: ev["Q_metric"][k] - ev["Q_source"][k] for k in "xyz"},
        metric_minus_benchmark_z=(ev["Q_metric"]["z"] - bench[d["N"]]) if d["N"] in bench else None,
        closure_metric=ev["closure_metric"], closure_source=ev["closure_source"],
        max_abs_einstein_resid_full=ev["max_abs_einstein_resid"],
        einstein_resid_diag=[ev["einstein_resid"][i][i] for i in range(4)])
if "n32" in g35:
    d = g35["n32"]
    S["gate2535_Q_N32_all_events"] = {
        pt: {tt: dict(Q_metric=ev["Q_metric"], Q_source=ev["Q_source"],
                      metric_minus_source={k: ev["Q_metric"][k] - ev["Q_source"][k] for k in "xyz"},
                      einstein_resid_diag=[ev["einstein_resid"][i][i] for i in range(4)])
             for tt, ev in evs.items()}
        for pt, evs in d["events"].items()}
    S["gate2535_representative_tensors_N32_offcenter_t1"] = dict(
        G_tet=d["events"]["offcenter"]["1.0"]["G_tet"],
        T_tet=d["events"]["offcenter"]["1.0"]["T_tet"],
        Ric_tet=d["events"]["offcenter"]["1.0"]["Ric_tet"])
if "amp05" in g35 and "n32" in g35:
    qa = g35["amp05"]["events"]["offcenter"]["1.0"]["Q_metric"]
    q1 = g35["n32"]["events"]["offcenter"]["1.0"]["Q_metric"]
    S["gate2535_factor_four_check"] = {k: (q1[k] / qa[k] if qa[k] != 0 else None) for k in "xyz"}

# ---------- Gate 2536 ----------
S["gate2536_controls"] = load("g2536_controls.json")
bg = load("g2536_bg.json"); fd = load("g2536_field.json")
if bg and fd:
    tab = {}
    for ax, q in fd["axes"].items():
        row = {}
        for L, v in q.items():
            b = bg["axes"][ax][L]
            row[L] = dict(field_q_over_L2=v["q_over_L2"], bg_q_over_L2=b["q_over_L2"],
                          subtracted=(v["q"] - b["q"]) / float(L) ** 2,
                          field_r_over_L2=v["r_over_L2"], bg_r_over_L2=b["r_over_L2"])
        tab[ax] = row
    S["gate2536_field_vs_bg"] = tab
    # local prediction at the vertex (origin, t=1) from gate 2535 coeff route:
    # recompute from g2535 n32 origin event via stored Q? Q at origin stored in
    # gate2535_Q_N32_all_events; Jacobi leading coefficient equals Q_metric there
    # (isotropic background cancels); report side by side in RESULTS text.
    S["gate2536_vertex_local_Q_N32"] = {
        tt: g35["n32"]["events"]["origin"][tt]["Q_metric"] for tt in ("1.0",)}
    # Jacobi leading coefficient equals q_even = -(E_aa - E_bb)/6 at the
    # vertex (derivation in RESULTS): pull E from the gate-2534 N32 output.
    ev0 = g34["n32"]["events"]["origin"]["1.0"]["lin_A7"]
    E0 = ev0["E"]
    S["gate2536_vertex_q_even_N32"] = {
        k: -(E0[a][a] - E0[b][b]) / 6 for k, (a, b) in
        zip("xyz", [(1, 2), (2, 0), (0, 1)])}

with open("../outputs/SUMMARY.json", "w") as f:
    json.dump(S, f, indent=1)
print("SUMMARY written;", len(json.dumps(S)), "bytes")
