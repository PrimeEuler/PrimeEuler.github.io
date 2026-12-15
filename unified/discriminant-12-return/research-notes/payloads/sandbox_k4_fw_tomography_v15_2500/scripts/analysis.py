#!/usr/bin/env python3
"""Analysis: origin null control, off-center M.A comparison, clock
differences. Reads results/*.json + extractions/*.json, writes
summary.json and prints tables.
A^k (declared local-chart construction): tetrad = slice-normal
tetrad of the FIELD metric at the central event (t_i, X_c);
Delta x^k = (gamma^{1/2} Delta X)^k with gamma at that event;
dt_Fermi = d tau_c of the coordinate-rest central observer,
A^k = int Delta x^k Nfac_c (dt/ds) ds (401-pt trapezoid)."""
import json, os, sys
import numpy as np
from scipy.spatial.transform import Rotation
sys.path.insert(0, ".")
import fw
import run_field

HERE = os.path.dirname(os.path.abspath(__file__))
RES = os.path.join(HERE, "results")
EXT = os.path.join(HERE, "extractions")
BASE = fw.CENTER + np.array([0.7, -0.5, 0.3])


def load(name):
    fp = os.path.join(RES, name + ".json")
    return json.load(open(fp)) if os.path.exists(fp) else None


def resid(Rbg, Rf):
    R = np.array(Rbg).T @ np.array(Rf)
    return Rotation.from_matrix(R).as_rotvec(), R


def area_vec(amp, N, beta, axes, tf, Xc):
    """A^k in the field slice-normal tetrad at (t_i, Xc)."""
    prov, _ = run_field.get_provider(N, amp, 25)
    ti = 1.02
    p = fw.Path(beta, 1, ti=ti, tf=tf, base=Xc, axes=axes)
    g0, _ = prov.metric_g_dg(ti, Xc)
    gam = g0[1:, 1:]
    w, V = np.linalg.eigh(gam)
    gsqrt = (V * np.sqrt(w)) @ V.T
    ss = np.linspace(0, 1, 401)
    A = np.zeros(3)
    prev = None
    vals = []
    for s in ss:
        t = p.t_of_s(s)
        Xp = fw.Path(beta, 1, ti=ti, tf=tf, base=Xc,
                     axes=axes).X_of_s(s)
        Xm = fw.Path(beta, -1, ti=ti, tf=tf, base=Xc,
                     axes=axes).X_of_s(s)
        dX = Xp - Xm
        gc, _ = prov.metric_g_dg(t, Xc)
        Nfac_c = np.sqrt(-gc[0, 0])
        vals.append(gsqrt @ dX * Nfac_c * p.dtds(s))
    A = np.trapz(np.array(vals), ss, axis=0)
    return A


def main():
    S = {}
    # ---------- origin null control + clocks (main grid)
    origin = {}
    for N in (16, 24, 32):
        for beta in (0.2, 0.4):
            bg = load(f"origin_N{N}_a0.0_b{beta}")
            if bg is None:
                continue
            for amp in (0.05, 0.1):
                f = load(f"origin_N{N}_a{amp}_b{beta}")
                if f is None:
                    continue
                rv, R = resid(bg["rel"]["R"], f["rel"]["R"])
                origin[f"N{N}_a{amp}_b{beta}"] = dict(
                    resid_angle_deg=float(np.degrees(
                        np.linalg.norm(rv))),
                    resid_rotvec=list(rv),
                    bg_rel_angle_deg=bg["rel"]["angle_deg"],
                    field_rel_angle_deg=f["rel"]["angle_deg"],
                    clock_field_minus_bg_plus=f["tau_plus"]
                    - bg["tau_plus"],
                    clock_field_minus_bg_minus=f["tau_minus"]
                    - bg["tau_minus"],
                    clock_pair_field=f["clock_pair_diff"],
                    diag_gram_max=max(f["diag_plus"]["gram"],
                                      f["diag_minus"]["gram"]),
                    diag_udots_max=max(f["diag_plus"]["udots"],
                                       f["diag_minus"]["udots"]))
    S["origin_null_control"] = origin
    # nt49 temporal check + tf104 + xz at origin
    misc = {}
    for nm in ["origin_N24_a0.0_b0.4_nt49", "origin_N24_a0.1_b0.4_nt49",
               "origin_N24_a0.0_b0.4_tf104", "origin_N24_a0.1_b0.4_tf104",
               "xz_N24_a0.0_b0.4", "xz_N24_a0.1_b0.4"]:
        c = load(nm)
        if c:
            misc[nm] = dict(rel_angle_deg=c["rel"]["angle_deg"],
                            rel_axis=c["rel"]["axis"],
                            tau_plus=c["tau_plus"],
                            tau_minus=c["tau_minus"])
    S["origin_variants"] = misc
    # ---------- off-center M.A comparison
    ext102 = {}
    for N in (16, 24, 32):
        for amp in (0.0, 0.05, 0.1):
            fp = os.path.join(EXT, f"offc_N{N}_a{amp}_t102.json")
            if os.path.exists(fp):
                ext102[(N, amp)] = json.load(open(fp))
    offc = {}
    cases = []
    for axes in [(1, 0), (0, 1), (0, 2), (2, 1)]:
        for beta in (0.05, 0.1, 0.2, 0.4):
            for tf in (1.06, 1.04):
                cases.append((axes, beta, tf))
    for axes, beta, tf in cases:
        sfx = f"_ax{axes[0]}{axes[1]}" + ("_tf104" if tf != 1.06 else "")
        if axes == (0, 1) and beta == 0.4 and tf == 1.06:
            sfx = ""  # grid-run naming for this one case
        bg = load(f"offc_N24_a0.0_b{beta}{sfx}")
        f = load(f"offc_N24_a0.1_b{beta}{sfx}")
        if bg is None or f is None:
            continue
        rv, R = resid(bg["rel"]["R"], f["rel"]["R"])
        A = area_vec(0.1, 24, beta, axes, tf, BASE)
        key = f"ax{axes[0]}{axes[1]}_b{beta}_tf{tf}"
        e = ext102.get((24, 0.1))
        pred = np.array(e["M"]) @ A if e else None
        offc[key] = dict(
            resid_rotvec=list(rv),
            resid_angle_deg=float(np.degrees(np.linalg.norm(rv))),
            A_vec=list(A), A_norm=float(np.linalg.norm(A)),
            M_dot_A=list(pred) if pred is not None else None,
            resid_minus_MA=(list(rv - pred) if pred is not None
                            else None),
            rel_err_vs_MA=(float(np.linalg.norm(rv - pred)
                                 / np.linalg.norm(pred))
                           if pred is not None else None),
            clock_field_minus_bg_plus=f["tau_plus"] - bg["tau_plus"],
            clock_field_minus_bg_minus=f["tau_minus"]
            - bg["tau_minus"],
            bg_rel_angle_deg=bg["rel"]["angle_deg"],
            field_rel_angle_deg=f["rel"]["angle_deg"])
    S["offcenter_MA"] = offc
    # amp .05 off-center (vs same bg)
    offc05 = {}
    for axes in [(1, 0), (0, 1), (0, 2)]:
        for beta in (0.1, 0.2):
            sfx = f"_ax{axes[0]}{axes[1]}"
            bg = load(f"offc_N24_a0.0_b{beta}{sfx}")
            f = load(f"offc_N24_a0.05_b{beta}{sfx}")
            if bg is None or f is None:
                continue
            rv, R = resid(bg["rel"]["R"], f["rel"]["R"])
            A = area_vec(0.05, 24, beta, axes, 1.06, BASE)
            e = ext102.get((24, 0.05))
            pred = np.array(e["M"]) @ A if e else None
            offc05[f"ax{axes[0]}{axes[1]}_b{beta}"] = dict(
                resid_rotvec=list(rv),
                resid_angle_deg=float(np.degrees(np.linalg.norm(rv))),
                A_vec=list(A),
                M_dot_A=list(pred) if pred is not None else None,
                rel_err_vs_MA=(float(np.linalg.norm(rv - pred)
                                     / np.linalg.norm(pred))
                               if pred is not None else None))
    S["offcenter_MA_amp005"] = offc05
    # grid spot checks off-center beta .2
    grid = {}
    for N in (16, 32):
        for axes in [(1, 0), (0, 1), (0, 2)]:
            sfx = f"_ax{axes[0]}{axes[1]}"
            bg = load(f"offc_N{N}_a0.0_b0.2{sfx}")
            f = load(f"offc_N{N}_a0.1_b0.2{sfx}")
            if bg is None or f is None:
                continue
            rv, R = resid(bg["rel"]["R"], f["rel"]["R"])
            grid[f"N{N}_ax{axes[0]}{axes[1]}"] = dict(
                resid_rotvec=list(rv),
                resid_angle_deg=float(np.degrees(np.linalg.norm(rv))))
    S["offcenter_grid_spot"] = grid
    json.dump(S, open(os.path.join(HERE, "summary.json"), "w"),
              indent=1)
    print(json.dumps(S, indent=1))


if __name__ == "__main__":
    main()
