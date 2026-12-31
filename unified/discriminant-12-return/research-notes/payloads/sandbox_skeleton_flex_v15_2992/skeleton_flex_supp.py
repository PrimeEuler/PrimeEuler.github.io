#!/usr/bin/env python3
"""
Supplementary checks for the skeleton flex test (same construction, imported
from skeleton_flex_test.py). NOT part of the specified protocol — three extras:

  S1. Direct verification of the mirror operator Pi: Pi^2 = I on random fields;
      Pi fixes the T-translation, negates the X-translation and the rotation;
      Pi maps an exact null vector of R to another null vector (||R Pi v|| ~ 0).
  S2. Per-mode anatomy of the antisymmetric flexes at N = 144: for each
      antisymmetric flex (orthonormal eigenvector basis of A = W^T Pi W),
      its participation ratio (effective number of joints carrying the mode),
      its largest-displacement joint and that joint's class.
  S3. Equilibrated load variant. The specified protocol (uniform load on a
      FREE frame) cannot equilibrate: the load is itself a rigid translation
      direction, residual = 100% of ||load||, member forces ~ 0. The single
      obstruction is the T-translation (the uniform load does zero work on
      every other rigid mode and on every flex — flexes are antisymmetric,
      so their T-displacements cancel in mirror pairs). Pinning the apex
      joint (1,1) removes exactly that obstruction. S3 solves R^T f = load
      exactly on the free joints with (1,1) pinned, both orientations, and
      reports the compression breakdown by member class. Member forces are
      the minimum-norm representative; the frame has a large self-stress
      space (dim ker R^T = 97 / 346 / 736), so individual forces are not
      unique — class shares are statements about this representative.

Writes supplementary.json into the skeleton-flex-test folder.
"""

import json
import os
import sys

import numpy as np

sys.path.insert(0, os.path.expanduser("~/workspace/d12"))
from skeleton_flex_test import (OUT_DIR, apply_mirror, build_frame,
                                primes_upto, rigidity_matrix)

FORCE_RTOL = 1e-7


def flex_basis(N, is_prime):
    joints, index, pos, members = build_frame(N, is_prime)
    R = rigidity_matrix(pos, members)
    _, s, Vh = np.linalg.svd(R, full_matrices=False)
    rank = int(np.sum(s > 1e-8 * s[0]))
    V = Vh[rank:].T
    J = len(joints)
    tT = np.zeros(2 * J); tT[0::2] = 1.0
    tX = np.zeros(2 * J); tX[1::2] = 1.0
    rot = np.zeros(2 * J); rot[0::2] = -pos[:, 1]; rot[1::2] = pos[:, 0]
    Qr, _ = np.linalg.qr(np.column_stack([tT, tX, rot]))
    Wres = V - Qr @ (V.T @ Qr).T
    Uw, sw, _ = np.linalg.svd(Wres, full_matrices=False)
    W = Uw[:, sw > 0.5]
    return joints, index, pos, members, R, W, (tT, tX, rot)


def s1_mirror_checks(is_prime):
    joints, index, pos, members, R, W, rigs = flex_basis(60, is_prime)
    J = len(joints)
    rng = np.random.default_rng(20261231)
    v = rng.standard_normal((2 * J, 4))
    pi2_err = float(np.max(np.abs(apply_mirror(apply_mirror(v, joints, index),
                                               joints, index) - v)))
    signs = {}
    for name, r in zip(("tT", "tX", "rot"), rigs):
        pr = apply_mirror(r.reshape(-1, 1), joints, index).ravel()
        signs[name] = {
            "plus_err": float(np.linalg.norm(pr - r) / np.linalg.norm(r)),
            "minus_err": float(np.linalg.norm(pr + r) / np.linalg.norm(r)),
        }
    # Pi maps nullspace to nullspace: take first residual flex column.
    w = W[:, [0]]
    rw = float(np.linalg.norm(R @ w))
    rpiw = float(np.linalg.norm(R @ apply_mirror(w, joints, index)))
    return {"Pi_squared_max_err": pi2_err, "rigid_mode_images": signs,
            "flex_image_residuals": {"||R w||": rw, "||R Pi w||": rpiw}}


def s2_mode_anatomy(is_prime):
    N = 144
    joints, index, pos, members, R, W, _ = flex_basis(N, is_prime)
    J = len(joints)
    PiW = apply_mirror(W, joints, index)
    A = W.T @ PiW
    A = 0.5 * (A + A.T)
    evals, evecs = np.linalg.eigh(A)
    Wa = W @ evecs[:, evals < -1.0 + 1e-6]
    modes = []
    for k in range(Wa.shape[1]):
        u = Wa[:, k].reshape(J, 2)
        p = np.sum(u ** 2, axis=1)              # per-joint energy, sums to 1
        pr = float(1.0 / np.sum(p ** 2))        # participation ratio
        i = int(np.argmax(p))
        a, b = joints[i]
        n = a * b
        modes.append({
            "mode": k, "participation_ratio": pr,
            "top_joint": [a, b], "top_n": n,
            "top_n_class": ("prime" if is_prime[n]
                            else ("square" if a == b else "composite")),
            "top_joint_energy": float(p[i]),
        })
    prime_topped = sum(1 for m in modes if m["top_n_class"] == "prime")
    return {"N": N, "n_antisym_modes": Wa.shape[1], "modes": modes,
            "modes_topped_by_prime_joint": prime_topped,
            "median_participation_ratio": float(
                np.median([m["participation_ratio"] for m in modes]))}


def s3_pinned_load(N, is_prime):
    joints, index, pos, members = build_frame(N, is_prime)
    J = len(joints)
    M = len(members)
    R = rigidity_matrix(pos, members)
    classes = [c for (_, _, c, _) in members]
    apex = index[(1, 1)]
    free_rows = np.array([r for r in range(2 * J)
                          if r // 2 != apex])
    A = R.T[free_rows, :]                        # (2J-2, M)
    out = {}
    for name, sign in (("A_hanging_minusT", -1), ("B_flipped_plusT", 1)):
        L = np.zeros(2 * J); L[0::2] = float(sign)
        f, *_ = np.linalg.lstsq(A, L[free_rows], rcond=None)
        resid = float(np.linalg.norm(A @ f - L[free_rows]))
        reaction = (R.T @ f - L)[2 * apex:2 * apex + 2]
        fmax = float(np.max(np.abs(f)))
        thr = FORCE_RTOL * max(fmax, 1.0)
        comp = f < -thr
        comp_abs = np.where(comp, -f, 0.0)
        total_comp = float(np.sum(comp_abs))
        tens_abs = np.where(f > thr, f, 0.0)
        by_class = {}
        for c in ("mesh", "prime-hyperbola", "composite-hyperbola"):
            sel = np.array([cc == c for cc in classes])
            by_class[c] = {
                "compression_carried": float(np.sum(comp_abs[sel])),
                "compression_share": (float(np.sum(comp_abs[sel]) / total_comp)
                                      if total_comp > 0 else 0.0),
                "tension_carried": float(np.sum(tens_abs[sel])),
                "member_share": float(np.sum(sel) / M),
            }
        order = np.argsort(f)
        i, j, c, n = members[int(order[0])]
        top10 = [members[int(k)] for k in order[:10]]
        out[name] = {
            "equilibrium_residual_norm_free": resid,
            "equilibrium_residual_relative_free": resid / float(
                np.linalg.norm(L[free_rows])),
            "apex_reaction_T_X": [float(reaction[0]), float(reaction[1])],
            "max_abs_force": fmax,
            "total_compression": total_comp,
            "by_class": by_class,
            "most_compressed_member": {
                "endpoints": [joints[i], joints[j]], "class": c, "n": n,
                "force": float(f[int(order[0])])},
            "prime_in_top10_most_compressed": bool(
                any(cc == "prime-hyperbola" for (_, _, cc, _) in top10)),
            "top10_most_compressed_classes": [cc for (_, _, cc, _) in top10],
        }
    return out


def prime_joint_baseline(N, is_prime):
    joints, _, _, _ = build_frame(N, is_prime)
    pj = sum(1 for (a, b) in joints if is_prime[a * b])
    return {"prime_joints": pj, "total_joints": len(joints),
            "prime_joint_share": pj / len(joints)}


def main():
    is_prime = primes_upto(252)
    supp = {"S1_mirror_verification_N60": s1_mirror_checks(is_prime),
            "S2_mode_anatomy": s2_mode_anatomy(is_prime),
            "S3_pinned_loads": {},
            "prime_joint_baseline": {}}
    for N in (60, 144, 252):
        supp["S3_pinned_loads"][str(N)] = s3_pinned_load(N, is_prime)
        supp["prime_joint_baseline"][str(N)] = prime_joint_baseline(N, is_prime)
        print(f"S3 done for N={N}")
    with open(os.path.join(OUT_DIR, "supplementary.json"), "w") as fh:
        json.dump(supp, fh, indent=2)
    print(json.dumps(supp["S1_mirror_verification_N60"], indent=2))
    s2 = supp["S2_mode_anatomy"]
    print(f"S2: {s2['n_antisym_modes']} antisym modes at N=144, "
          f"{s2['modes_topped_by_prime_joint']} topped by a prime joint, "
          f"median participation ratio {s2['median_participation_ratio']:.2f}")
    for N in ("60", "144", "252"):
        b = supp["prime_joint_baseline"][N]
        print(f"N={N}: prime joints {b['prime_joints']}/{b['total_joints']} "
              f"= {b['prime_joint_share']:.4f}")
        for name, lr in supp["S3_pinned_loads"][N].items():
            ch = lr["by_class"]["composite-hyperbola"]
            ph = lr["by_class"]["prime-hyperbola"]
            print(f"  {name}: rel resid {lr['equilibrium_residual_relative_free']:.3g}, "
                  f"reaction {lr['apex_reaction_T_X']}, "
                  f"comp-share composite-hyp {ch['compression_share']:.4f} "
                  f"(member share {ch['member_share']:.4f}), "
                  f"prime-hyp {ph['compression_share']:.4f}, "
                  f"most compressed {lr['most_compressed_member']['class']} "
                  f"f={lr['most_compressed_member']['force']:.4g}, "
                  f"prime in top10: {lr['prime_in_top10_most_compressed']}")


if __name__ == "__main__":
    main()
