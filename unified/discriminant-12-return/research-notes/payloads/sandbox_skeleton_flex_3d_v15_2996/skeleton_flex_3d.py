#!/usr/bin/env python3
"""
Skeleton flex test, 3D variant — Sandbox probe for the Discriminant-12 Return
(Cone) project. Companion to skeleton_flex_test.py (the 2D (T,X) section);
same conventions wherever they carry over.

CONTEXT (Jeremy, 2026-12-31): the 2D run found the frame rigid against every
mirror-symmetric flex, with all soft modes antisymmetric and concentrated on
the prime edge joints. Jeremy confirmed he was picturing the 3D cone all
along, asked what changes when the parabolic links are tied in (Variant B:
the full 3D lift, branches tied), and added a load picture: with the cone
open-end down, "it all wants to fall to the 0 point" (the apex).

This run builds the 3D frame and asks:
  (1) Flex/symmetry: with the symmetry group now Z2 x Z2 (fold mirror
      X -> -X and branch mirror Y -> -Y), how does the flex space split into
      the 4 sectors? Headline: is the fully symmetric sector (fold+, branch+)
      still exactly zero?
  (2) Do the flexes still live on the prime joints, per sector? Are the modes
      localised at prime edge joints or extended/circulating? Do they move
      joints tangentially (along the cone) or normally (off it)?
  (3) Apex-fall load test: force at every joint directed at the apex
      (F_i = -p_i/|p_i|), and the reversed load. Free frame cannot
      equilibrate; per the labelled supplementary convention of the 2D run,
      the two apex-most joints (1,1,+) and (1,1,-) are pinned. Does the
      member-force magnitude concentrate toward the apex (lowest third of
      heights)? How do tension/compression shares split by member class?

This tests the mechanical frame of the construction below — infinitesimal
(linearised) flexes, finite N, labelled pinning convention for the loads.
It is NOT a test of RH.

CONSTRUCTION (exactly as specified):
  - Joint: an ordered factor pair (a,b), a>=1, b>=1, ab<=N, with a branch
    sign eps in {+1,-1}. Position in (X, Y, T):
        X = (b-a)/2,   Y = eps*sqrt(a*b),   T = (a+b)/2,
    so X^2 + Y^2 = T^2 (the cone), the fold a=b is X=0, and |Y| = sqrt(n)
    is the hyperbola level. Exact integer form: (b-a)^2 + 4ab = (a+b)^2.
  - Members (deduped):
      1. Row chains:    fixed a, fixed eps, consecutive b.
      2. Column chains: fixed b, fixed eps, consecutive a.
      3. Branch ties:   (a,b,+) - (a,b,-) for every (a,b).
      4. Hyperbola chains: fixed n = ab, fixed eps, joints ordered by a
         ascending, consecutive pairs.
    Classes: hyperbola member with n prime -> "prime-hyperbola"; n composite
    -> "composite-hyperbola"; row/column -> "parabola-mesh"; tie ->
    "branch-tie". Stated rule: hyperbola class wins on overlap. (As in 2D the
    families turn out pairwise disjoint as joint pairs — mesh changes one of
    (a,b) within a branch, hyperbola members change both, ties change only
    eps — the script counts overwrites so the report can state whether the
    rule fired.)

METHOD (mirrors the 2D run):
  - Rigidity matrix R (members x 3*joints), unit direction rows.
  - Flex space = right nullspace of R by SVD at relative tolerance TOL_REL;
    singular values bracketing the cutoff are reported.
  - The 6 rigid-body modes (3 translations, 3 rotations) are identified by
    projection onto the analytic rigid modes and projected out.
  - Symmetrizers: A_f = W^T Pi_f W, A_b = W^T Pi_b W on an orthonormal
    residual-flex basis W. Pi_f: (a,b,eps)->(b,a,eps), displacement signs
    (-1,+1,+1) in (X,Y,T). Pi_b: (a,b,eps)->(a,b,-eps), signs (+1,-1,+1).
    Sector (sf, sb) dimension = trace of the projector
    (I + sf A_f)(I + sb A_b)/4 (rounded); sector bases by orthonormalising
    W @ projector. Checks: A_f^2 = A_b^2 = I and [A_f, A_b] = 0 on the flex
    space, invariance residuals ||Pi W - W A||.
  - Envelope: per-joint sqrt of summed squared displacements over an
    orthonormal basis (basis-independent; sums of squares = sector dim).
    Participation ratio of a mode: PR = 1 / sum_i p_i^2 with p_i the
    per-joint energy (sum p_i = 1) — the effective number of joints, as in
    the 2D supplement.
  - Normal/tangential split: cone unit normal at joint i is
    n_i = (X_i, Y_i, -T_i) / (sqrt(2) T_i) (gradient of X^2+Y^2-T^2,
    using X^2+Y^2 = T^2). Normal energy fraction = sum (u . n_i)^2 / total.
  - Load test: L_i = -p_i/|p_i| (apex-fall) and its negative (reversed).
    Pin (1,1,+) and (1,1,-), all 3 DOFs each. Solve R_u^T f = L_u on the
    free DOFs by least squares (minimum-norm f), R_u = R with pinned DOF
    columns removed. Sign convention as in 2D: f > 0 tension, f < 0
    compression. If the relative equilibrium residual exceeds LOAD_RTOL,
    the pinning is reported insufficient and the minimal extra pin is added
    (joint of largest displacement in the load-coupled pinned-frame flex,
    stated in the output), repeating as needed. Reversed load reuses the
    same pin set (f negates exactly, by linearity).
  - Sanity: exact integer cone identity per joint; float identity to
    1e-12; member endpoints; mirror operators squared/commuted exactly on
    random fields and on the flex space; analytic rigid modes in ker R;
    at N=144 the flex dimension is recomputed independently (pivoted QR
    rank and an SVD tolerance sweep).

Run:  ~/workspace/.venv-dxf/bin/python ~/workspace/d12/skeleton_flex_3d.py [N ...]
Default N values: 60 144. Results are merged into results.json in the
skeleton-flex-test-3d goal folder after each N.
"""

import json
import os
import sys

import numpy as np
from scipy import linalg as sla

OUT_DIR = os.path.expanduser(
    "~/workspace/goals/discriminant-12-return-research-project/"
    "files/skeleton-flex-test-3d"
)
TOL_REL = 1e-8        # relative SVD cutoff for rank / nullspace
EIG_TOL = 1e-6        # tolerance for sector projector traces / eigenvalues
FORCE_RTOL = 1e-7     # relative threshold: |f| below this * max|f| counts as zero
LOAD_RTOL = 1e-6      # relative equilibrium residual above this => pins insufficient
PROJ_TOL = 0.5        # singular-value threshold when orthonormalising projections

CLASS_NAMES = ("parabola-mesh", "prime-hyperbola", "composite-hyperbola",
               "branch-tie")


# ---------------------------------------------------------------- construction

def primes_upto(n):
    sieve = bytearray(b"\x01") * (n + 1)
    sieve[0:2] = b"\x00\x00"
    for p in range(2, int(n ** 0.5) + 1):
        if sieve[p]:
            sieve[p * p::p] = b"\x00" * len(sieve[p * p::p])
    return sieve


def build_frame3d(N, is_prime):
    """Return joints, index, positions (X, Y, T), members for the 3D frame."""
    pairs = [(a, b) for a in range(1, N + 1) for b in range(1, N // a + 1)]
    joints = [(a, b, eps) for (a, b) in pairs for eps in (1, -1)]
    index = {p: i for i, p in enumerate(joints)}

    # Sanity: exact integer cone identity (b-a)^2 + 4ab == (a+b)^2 per pair,
    # and the float identity X^2 + Y^2 == T^2 to 1e-12 relative.
    for (a, b) in pairs:
        assert (b - a) ** 2 + 4 * a * b == (a + b) ** 2, (a, b)
    pos = np.array([((b - a) / 2.0, eps * np.sqrt(a * b), (a + b) / 2.0)
                    for (a, b, eps) in joints])
    cone_resid = np.abs(pos[:, 0] ** 2 + pos[:, 1] ** 2 - pos[:, 2] ** 2)
    cone_resid_rel = float(np.max(cone_resid / pos[:, 2] ** 2))
    assert cone_resid_rel < 1e-12, cone_resid_rel

    cls = {}   # (i, j), i < j -> class label
    m_n = {}   # (i, j)        -> hyperbola n, or None
    overwrite_count = 0

    def add(i, j, label, n=None):
        nonlocal overwrite_count
        key = (i, j) if i < j else (j, i)
        if key in cls:
            overwrite_count += 1
        cls[key] = label
        m_n[key] = n

    # 1+2. Row and column chains (fixed eps).
    for (a, b, eps) in joints:
        i = index[(a, b, eps)]
        for q in ((a, b + 1, eps), (a + 1, b, eps)):
            if q in index:
                add(i, index[q], "parabola-mesh")
    # 3. Branch ties.
    for (a, b) in pairs:
        add(index[(a, b, 1)], index[(a, b, -1)], "branch-tie")
    # 4. Hyperbola chains (fixed n, fixed eps; overwrite per the stated rule).
    for n in range(2, N + 1):
        label = "prime-hyperbola" if is_prime[n] else "composite-hyperbola"
        chain_a = [a for a in range(1, n + 1) if n % a == 0]
        for eps in (1, -1):
            chain = [(a, n // a, eps) for a in chain_a]
            for p, q in zip(chain, chain[1:]):
                add(index[p], index[q], label, n)

    members = [(i, j, cls[(i, j)], m_n[(i, j)]) for (i, j) in sorted(cls)]
    J = len(joints)
    for (i, j, _, _) in members:
        assert 0 <= i < J and 0 <= j < J and i != j
    return joints, index, pos, members, overwrite_count, cone_resid_rel


def rigidity_matrix3d(pos, members):
    J = len(pos)
    R = np.zeros((len(members), 3 * J))
    for e, (i, j, _, _) in enumerate(members):
        d = pos[j] - pos[i]
        L = np.linalg.norm(d)
        assert L > 0
        u = d / L
        R[e, 3 * i:3 * i + 3] = -u
        R[e, 3 * j:3 * j + 3] = u
    return R


# ------------------------------------------------------------------- mirrors

def apply_mirror3d(V, joints, index, kind):
    """Apply a mirror operator Pi to each column of V (shape (3J, k)).

    kind='fold':   (a,b,eps)->(b,a,eps),  signs (-1,+1,+1) on (X,Y,T).
    kind='branch': (a,b,eps)->(a,b,-eps), signs (+1,-1,+1).
    (Pi u)_{M(i)} = S u_i.
    """
    J = len(joints)
    if kind == "fold":
        perm = np.array([index[(b, a, eps)] for (a, b, eps) in joints])
        signs = np.array([-1.0, 1.0, 1.0])
    elif kind == "branch":
        perm = np.array([index[(a, b, -eps)] for (a, b, eps) in joints])
        signs = np.array([1.0, -1.0, 1.0])
    else:
        raise ValueError(kind)
    blocks = V.reshape(J, 3, -1)
    mirrored = blocks * signs[None, :, None]
    out = np.empty_like(blocks)
    out[perm] = mirrored
    return out.reshape(3 * J, -1)


def rigid_modes3d(pos):
    """The 6 analytic rigid-body modes, columns of a (3J, 6) array."""
    J = len(pos)
    X, Y, T = pos[:, 0], pos[:, 1], pos[:, 2]
    cols = []
    for c in range(3):                       # translations
        v = np.zeros((J, 3)); v[:, c] = 1.0
        cols.append(v.ravel())
    rotX = np.column_stack([np.zeros(J), -T, Y]).ravel()    # omega = e_X
    rotY = np.column_stack([T, np.zeros(J), -X]).ravel()    # omega = e_Y
    rotT = np.column_stack([-Y, X, np.zeros(J)]).ravel()    # omega = e_T
    cols += [rotX, rotY, rotT]
    return np.column_stack(cols)


# ------------------------------------------------------------------- analysis

def sector_basis(W, P):
    """Orthonormal basis for the range of W @ P (P a numerical projector)."""
    B = W @ P
    if B.shape[1] == 0:
        return B[:, :0]
    U, sv, _ = np.linalg.svd(B, full_matrices=False)
    return U[:, sv > PROJ_TOL]


def envelope(basis, J):
    """Per-joint envelope: sqrt of summed squared displacements over basis."""
    if basis.shape[1] == 0:
        return np.zeros(J)
    disp = basis.reshape(J, 3, basis.shape[1])
    return np.sqrt(np.sum(disp ** 2, axis=(1, 2)))


def joint_classes(joints, is_prime):
    n_arr = np.array([a * b for (a, b, _) in joints])
    prime = np.array([bool(is_prime[n]) for n in n_arr])
    return n_arr, prime


def mode_anatomy(modes, sectors_of_modes, joints, is_prime, normals):
    """Per-mode anatomy for an orthonormal set of modes with sector labels."""
    J = len(joints)
    n_arr, prime = joint_classes(joints, is_prime)
    out = []
    for k in range(modes.shape[1]):
        u = modes[:, k].reshape(J, 3)
        p = np.sum(u ** 2, axis=1)                    # per-joint energy, sums to 1
        pr = float(1.0 / np.sum(p ** 2))
        i = int(np.argmax(p))
        a, b, eps = joints[i]
        nrm = float(np.sum((u * normals).sum(axis=1) ** 2))
        out.append({
            "mode": k,
            "sector": sectors_of_modes[k],
            "participation_ratio": pr,
            "top_joint": [a, b, eps],
            "top_n": int(n_arr[i]),
            "top_n_class": ("prime" if prime[i] else
                            ("square" if a == b else "composite")),
            "top_joint_energy": float(p[i]),
            "normal_energy_fraction": nrm,
        })
    return out


def analyse(N, is_prime, second_method=False):
    joints, index, pos, members, overwrites, cone_resid_rel = \
        build_frame3d(N, is_prime)
    J = len(joints)
    M = len(members)
    classes = [c for (_, _, c, _) in members]
    class_counts = {c: classes.count(c) for c in CLASS_NAMES}
    n_arr, prime_joint = joint_classes(joints, is_prime)

    R = rigidity_matrix3d(pos, members)
    # full_matrices=True is essential: in 3D, members < 3J, and the economy
    # Vh would silently drop 3J - M right-null directions.
    _, s, Vh = np.linalg.svd(R, full_matrices=True)
    smax = s[0]
    rank = int(np.sum(s > TOL_REL * smax))
    null_dim = 3 * J - rank
    V = Vh[rank:].T
    bracket = {
        "sigma_at_rank_minus1": float(s[rank - 1]) if rank >= 1 else None,
        "sigma_at_rank": float(s[rank]) if rank < len(s) else None,
        "sigma_max": float(smax),
        "tol_rel": TOL_REL,
    }

    # Rigid modes: verify each is (numerically) in ker R, then project out.
    Qr_full = rigid_modes3d(pos)
    rigid_ker_resid = float(np.max(np.linalg.norm(R @ Qr_full, axis=0) /
                                   np.linalg.norm(Qr_full, axis=0)))
    Qr, _ = np.linalg.qr(Qr_full)
    proj = V.T @ Qr
    proj_svals = np.linalg.svd(proj, compute_uv=False)
    rigid_in_null = int(np.sum(proj_svals > 0.5))
    Wres = V - Qr @ proj.T
    Uw, sw, _ = np.linalg.svd(Wres, full_matrices=False)
    flex_dim = int(np.sum(sw > 0.5))
    W = Uw[:, :flex_dim]

    # Cone unit normals (for the normal/tangential split).
    normals = np.column_stack([pos[:, 0], pos[:, 1], -pos[:, 2]])
    normals = normals / (np.sqrt(2.0) * pos[:, 2])[:, None]

    # ---- symmetry sectors
    sectors = {}
    sector_info = {"flex_dim": flex_dim}
    if flex_dim > 0:
        PiF_W = apply_mirror3d(W, joints, index, "fold")
        PiB_W = apply_mirror3d(W, joints, index, "branch")
        A_f = W.T @ PiF_W; A_f = 0.5 * (A_f + A_f.T)
        A_b = W.T @ PiB_W; A_b = 0.5 * (A_b + A_b.T)
        sector_info.update({
            "invariance_residual_fold": float(np.linalg.norm(PiF_W - W @ A_f)),
            "invariance_residual_branch": float(np.linalg.norm(PiB_W - W @ A_b)),
            "Afold_sq_residual": float(np.linalg.norm(A_f @ A_f - np.eye(flex_dim))),
            "Abranch_sq_residual": float(np.linalg.norm(A_b @ A_b - np.eye(flex_dim))),
            "commutator_residual": float(np.linalg.norm(A_f @ A_b - A_b @ A_f)),
        })
        I = np.eye(flex_dim)
        for sf in (1, -1):
            for sb in (1, -1):
                P = ((I + sf * A_f) / 2.0) @ ((I + sb * A_b) / 2.0)
                tr = float(np.trace(P))
                B = sector_basis(W, P)
                key = f"fold{'+' if sf > 0 else '-'}__branch{'+' if sb > 0 else '-'}"
                sectors[key] = B
                env = envelope(B, J)
                sector_info[key] = {
                    "projector_trace": tr,
                    "dim": int(B.shape[1]),
                    "prime_joint_energy_share": (
                        float(np.sum(env[prime_joint] ** 2) / np.sum(env ** 2))
                        if B.shape[1] else None),
                    "normal_energy_fraction": (
                        float(np.sum((B.reshape(J, 3, -1) * normals[:, :, None])
                                     .sum(axis=1) ** 2)) / B.shape[1]
                        if B.shape[1] else None),
                }
        # Simultaneous eigenbasis of (A_f, A_b) for per-mode anatomy.
        evals_f, evecs_f = np.linalg.eigh(A_f)
        modes_list, mode_sectors = [], []
        for sf in (1, -1):
            sel = np.where(evals_f > 0 if sf > 0 else evals_f < 0)[0]
            if len(sel) == 0:
                continue
            Bsub = evecs_f[:, sel]
            Ab_sub = Bsub.T @ A_b @ Bsub
            Ab_sub = 0.5 * (Ab_sub + Ab_sub.T)
            evals_b, evecs_b = np.linalg.eigh(Ab_sub)
            joint_modes = Bsub @ evecs_b
            for k in range(joint_modes.shape[1]):
                sb = 1 if evals_b[k] > 0 else -1
                modes_list.append(W @ joint_modes[:, k])
                mode_sectors.append(
                    f"fold{'+' if sf > 0 else '-'}__branch{'+' if sb > 0 else '-'}")
        modes = np.column_stack(modes_list) if modes_list else np.zeros((3 * J, 0))
        anatomy = mode_anatomy(modes, mode_sectors, joints, is_prime, normals)
    else:
        anatomy = []

    # ---- envelopes
    env_all = envelope(W, J)
    top_order = np.argsort(-env_all)
    top10 = []
    for i in top_order[:10]:
        a, b, eps = joints[i]
        top10.append({
            "joint": [a, b, eps], "n": int(n_arr[i]),
            "n_class": ("prime" if prime_joint[i] else
                        ("square" if a == b else "composite")),
            "on_fold": bool(a == b),
            "envelope": float(env_all[i]),
        })

    # Per-sector anatomy aggregates.
    anatomy_by_sector = {}
    for a_rec in anatomy:
        anatomy_by_sector.setdefault(a_rec["sector"], []).append(a_rec)
    sector_anatomy = {}
    for key, recs in anatomy_by_sector.items():
        prs = [r["participation_ratio"] for r in recs]
        sector_anatomy[key] = {
            "n_modes": len(recs),
            "median_participation_ratio": float(np.median(prs)),
            "min_participation_ratio": float(np.min(prs)),
            "max_participation_ratio": float(np.max(prs)),
            "modes_topped_by_prime_joint": int(
                sum(1 for r in recs if r["top_n_class"] == "prime")),
            "mean_normal_energy_fraction": float(np.mean(
                [r["normal_energy_fraction"] for r in recs])),
        }
    most_localised = sorted(anatomy, key=lambda r: r["participation_ratio"])[:5]

    result = {
        "N": N,
        "n_joints": J,
        "n_pairs": J // 2,
        "n_members": M,
        "member_class_counts": class_counts,
        "hyperbola_overwrites_mesh_or_tie": overwrites,
        "cone_identity_max_rel_residual": cone_resid_rel,
        "rank_R": rank,
        "self_stress_dim": M - rank,
        "null_dim_total": null_dim,
        "rigid_modes_in_nullspace": rigid_in_null,
        "rigid_mode_ker_residual_max": rigid_ker_resid,
        "residual_flex_dim": flex_dim,
        "singular_value_bracket": bracket,
        "prime_joint_count": int(np.sum(prime_joint)),
        "prime_joint_share": float(np.mean(prime_joint)),
        "overall_prime_energy_share": (
            float(np.sum(env_all[prime_joint] ** 2) / np.sum(env_all ** 2))
            if flex_dim else None),
        "overall_normal_energy_fraction": (
            float(np.sum((W.reshape(J, 3, -1) * normals[:, :, None])
                          .sum(axis=1) ** 2)) / flex_dim if flex_dim else None),
        "sectors": sector_info,
        "sector_anatomy": sector_anatomy,
        "most_localised_modes": most_localised,
        "top10_envelope_joints": top10,
        "mode_anatomy": anatomy,
    }

    # ---- load test (apex-fall and reversed), apex joints pinned
    result["loads"] = load_test(R, pos, joints, index, members, classes)

    if second_method:
        _, Rq, _ = sla.qr(R, pivoting=True)
        d = np.abs(np.diag(Rq))
        rank_qr = int(np.sum(d > TOL_REL * d[0]))
        sweep = {}
        for tol in (1e-6, 1e-8, 1e-10):
            rk = int(np.sum(s > tol * smax))
            sweep[str(tol)] = {"rank": rk, "null_dim": 3 * J - rk}
        result["second_method"] = {
            "qr_pivoting_rank": rank_qr,
            "qr_flex_dim_after_rigid": (3 * J - rank_qr) - rigid_in_null,
            "svd_tolerance_sweep": sweep,
            "agrees_with_primary": bool(
                (3 * J - rank_qr) - rigid_in_null == flex_dim),
        }
    return result


def load_test(R, pos, joints, index, members, classes):
    J = len(joints)
    M = len(members)
    pnorm = np.linalg.norm(pos, axis=1)
    apex_dir = (pos / pnorm[:, None]).ravel()          # unit vectors apex->joint
    loads_vec = {"apex_fall": -apex_dir, "reversed": apex_dir}

    pinned = [index[(1, 1, 1)], index[(1, 1, -1)]]
    extra_pins = []

    def solve(L, pinned_joints):
        pinned_dofs = np.array([3 * j + c for j in pinned_joints
                                for c in range(3)])
        free = np.array([r for r in range(3 * J)
                         if r not in set(pinned_dofs.tolist())])
        A = R.T[free, :]
        f, *_ = np.linalg.lstsq(A, L[free], rcond=None)
        resid = float(np.linalg.norm(A @ f - L[free]))
        rel = resid / float(np.linalg.norm(L[free]))
        return f, rel, free

    # Pin-sufficiency loop on the apex-fall load: if the pinned frame still
    # has a flex doing work against the load, pin its peak joint (stated).
    L = loads_vec["apex_fall"]
    f, rel, free = solve(L, pinned)
    attempts = [{"pins": [joints[j] for j in pinned],
                 "relative_residual": rel}]
    while rel > LOAD_RTOL and len(extra_pins) < 4:
        # Worst pinned-frame flex: right null vector of R_u with max |L.w|.
        Ru = R[:, free]
        _, sv, Vh = np.linalg.svd(Ru, full_matrices=True)
        rk = int(np.sum(sv > TOL_REL * sv[0]))
        nullb = Vh[rk:].T
        if nullb.shape[1] == 0:
            break
        work = nullb.T @ L[free]
        k = int(np.argmax(np.abs(work)))
        w = nullb[:, k].reshape(-1, 3)
        peak_free_joint = int(np.argmax(np.sum(w ** 2, axis=1)))
        peak_joint = int(free[3 * peak_free_joint] // 3)
        if peak_joint in pinned or peak_joint in extra_pins:
            break
        extra_pins.append(peak_joint)
        pinned = pinned + extra_pins
        f, rel, free = solve(L, pinned)
        attempts.append({"pins": [joints[j] for j in pinned],
                         "relative_residual": rel})

    all_pins = pinned
    out = {"pinned_joints": [list(joints[j]) for j in all_pins],
           "extra_pins_added": [list(joints[j]) for j in extra_pins],
           "pin_attempts": attempts,
           "equilibrium_relative_residual": rel}

    # Member heights (midpoint T) for the apex-concentration measure.
    mid_T = np.array([(pos[i, 2] + pos[j, 2]) / 2.0
                      for (i, j, _, _) in members])
    Tmin, Tmax = float(mid_T.min()), float(mid_T.max())
    cutoff = Tmin + (Tmax - Tmin) / 3.0
    low_sel = mid_T <= cutoff

    def analyse_forces(f, name):
        fmax = float(np.max(np.abs(f))) if M else 0.0
        thr = FORCE_RTOL * max(fmax, 1.0)
        comp_abs = np.where(f < -thr, -f, 0.0)
        tens_abs = np.where(f > thr, f, 0.0)
        total_comp = float(np.sum(comp_abs))
        total_tens = float(np.sum(tens_abs))
        by_class = {}
        for c in CLASS_NAMES:
            sel = np.array([cc == c for cc in classes])
            by_class[c] = {
                "compression_carried": float(np.sum(comp_abs[sel])),
                "compression_share": (float(np.sum(comp_abs[sel]) / total_comp)
                                      if total_comp > 0 else 0.0),
                "tension_carried": float(np.sum(tens_abs[sel])),
                "tension_share": (float(np.sum(tens_abs[sel]) / total_tens)
                                  if total_tens > 0 else 0.0),
                "member_count": int(np.sum(sel)),
                "member_share": float(np.sum(sel) / M),
            }
        order = np.argsort(f)
        i0, j0, c0, n0 = members[int(order[0])]
        top10 = [members[int(k)] for k in order[:10]]
        absf = np.abs(f)
        return {
            "max_abs_force": fmax,
            "total_compression": total_comp,
            "total_tension": total_tens,
            "by_class": by_class,
            "most_compressed_member": {
                "endpoints": [list(joints[i0]), list(joints[j0])],
                "class": c0, "n": n0, "force": float(f[int(order[0])])},
            "prime_in_top10_most_compressed": bool(
                any(cc == "prime-hyperbola" for (_, _, cc, _) in top10)),
            "top10_most_compressed_classes": [cc for (_, _, cc, _) in top10],
            "low_third_height": {
                "cutoff_midpoint_T": cutoff,
                "member_share": float(np.mean(low_sel)),
                "abs_force_share": float(np.sum(absf[low_sel]) / np.sum(absf)),
                "compression_share": (float(np.sum(comp_abs[low_sel]) / total_comp)
                                      if total_comp > 0 else 0.0),
                "tension_share": (float(np.sum(tens_abs[low_sel]) / total_tens)
                                  if total_tens > 0 else 0.0),
            },
        }

    out["apex_fall"] = analyse_forces(f, "apex_fall")
    out["reversed"] = analyse_forces(-f, "reversed")
    return out


# ------------------------------------------------------------------ mirror S1

def mirror_verification(is_prime):
    """Direct checks of the two mirror operators at N = 60 (cf. 2D S1)."""
    joints, index, pos, members, _, _ = build_frame3d(60, is_prime)
    J = len(joints)
    R = rigidity_matrix3d(pos, members)
    rng = np.random.default_rng(20261231)
    v = rng.standard_normal((3 * J, 4))
    res = {}
    for kind in ("fold", "branch"):
        vv = apply_mirror3d(apply_mirror3d(v, joints, index, kind),
                            joints, index, kind)
        res[f"Pi_{kind}_squared_max_err"] = float(np.max(np.abs(vv - v)))
    fb = apply_mirror3d(apply_mirror3d(v, joints, index, "fold"),
                        joints, index, "branch")
    bf = apply_mirror3d(apply_mirror3d(v, joints, index, "branch"),
                        joints, index, "fold")
    res["Pi_commutator_max_err"] = float(np.max(np.abs(fb - bf)))
    # Images of the rigid modes under each mirror (sign patterns).
    Q = rigid_modes3d(pos)
    names = ["tX", "tY", "tT", "rotX", "rotY", "rotT"]
    signs = {}
    for kind in ("fold", "branch"):
        signs[kind] = {}
        for c, nm in enumerate(names):
            r = Q[:, [c]]
            pr = apply_mirror3d(r, joints, index, kind)
            signs[kind][nm] = {
                "plus_err": float(np.linalg.norm(pr - r) / np.linalg.norm(r)),
                "minus_err": float(np.linalg.norm(pr + r) / np.linalg.norm(r)),
            }
    res["rigid_mode_images"] = signs
    # Mirrors map ker R to ker R: use an exact null vector via SVD.
    _, s, Vh = np.linalg.svd(R, full_matrices=False)
    rank = int(np.sum(s > TOL_REL * s[0]))
    w = Vh[rank:rank + 1].T
    res["flex_image_residuals"] = {
        "||R w||": float(np.linalg.norm(R @ w)),
        "||R Pi_fold w||": float(np.linalg.norm(
            R @ apply_mirror3d(w, joints, index, "fold"))),
        "||R Pi_branch w||": float(np.linalg.norm(
            R @ apply_mirror3d(w, joints, index, "branch"))),
    }
    return res


# ----------------------------------------------------------------------- main

def main():
    os.makedirs(OUT_DIR, exist_ok=True)
    n_values = [int(x) for x in sys.argv[1:]] or [60, 144]
    is_prime = primes_upto(max(n_values + [252]))

    out_path = os.path.join(OUT_DIR, "results.json")
    data = {"tolerances": {"svd_tol_rel": TOL_REL, "eig_tol": EIG_TOL,
                           "force_rtol": FORCE_RTOL, "load_rtol": LOAD_RTOL},
            "results": {}}
    if os.path.exists(out_path):
        with open(out_path) as fh:
            data = json.load(fh)

    if "mirror_verification_N60" not in data:
        data["mirror_verification_N60"] = mirror_verification(is_prime)
        print("mirror verification (N=60) done")

    for N in n_values:
        r = analyse(N, is_prime, second_method=(N == 144))
        data["results"][str(N)] = r
        with open(out_path, "w") as fh:
            json.dump(data, fh, indent=2)
        print(f"=== N = {N} ===")
        print(f"  joints = {r['n_joints']} ({r['n_pairs']} pairs x2 branches), "
              f"members = {r['n_members']} {r['member_class_counts']}")
        print(f"  hyperbola overwrites: {r['hyperbola_overwrites_mesh_or_tie']}; "
              f"cone identity max rel resid = "
              f"{r['cone_identity_max_rel_residual']:.3g}")
        print(f"  rank(R) = {r['rank_R']}, null dim = {r['null_dim_total']}, "
              f"rigid in null = {r['rigid_modes_in_nullspace']} "
              f"(ker resid {r['rigid_mode_ker_residual_max']:.3g}), "
              f"residual flex dim = {r['residual_flex_dim']}")
        sb = r["singular_value_bracket"]
        print(f"  sigma bracket: last kept = {sb['sigma_at_rank_minus1']:.6g}, "
              f"first dropped = {sb['sigma_at_rank']:.6g}")
        si = r["sectors"]
        if r["residual_flex_dim"] > 0:
            for key in ("fold+__branch+", "fold+__branch-",
                        "fold-__branch+", "fold-__branch-"):
                if key in si:
                    print(f"  sector {key}: dim = {si[key]['dim']} "
                          f"(trace {si[key]['projector_trace']:.6f}), "
                          f"prime energy share = "
                          f"{si[key]['prime_joint_energy_share']}, "
                          f"normal fraction = {si[key]['normal_energy_fraction']}")
            print(f"  A_f^2 resid = {si['Afold_sq_residual']:.3g}, "
                  f"A_b^2 resid = {si['Abranch_sq_residual']:.3g}, "
                  f"commutator = {si['commutator_residual']:.3g}, "
                  f"invariance = {si['invariance_residual_fold']:.3g} / "
                  f"{si['invariance_residual_branch']:.3g}")
        print(f"  prime joints: {r['prime_joint_count']}/{r['n_joints']} "
              f"= {r['prime_joint_share']:.4f}; overall prime energy share = "
              f"{r['overall_prime_energy_share']}; overall normal fraction = "
              f"{r['overall_normal_energy_fraction']}")
        for key, sa in r["sector_anatomy"].items():
            print(f"  anatomy {key}: {sa['n_modes']} modes, median PR = "
                  f"{sa['median_participation_ratio']:.1f}, prime-topped = "
                  f"{sa['modes_topped_by_prime_joint']}, mean normal frac = "
                  f"{sa['mean_normal_energy_fraction']:.4f}")
        ld = r["loads"]
        print(f"  loads: pins = {ld['pinned_joints']}, extra pins = "
              f"{ld['extra_pins_added']}, rel resid = "
              f"{ld['equilibrium_relative_residual']:.3g}")
        for name in ("apex_fall", "reversed"):
            lr = ld[name]
            bc = lr["by_class"]
            low = lr["low_third_height"]
            print(f"  load {name}: max|f| = {lr['max_abs_force']:.4g}; "
                  f"compression shares: composite-hyp "
                  f"{bc['composite-hyperbola']['compression_share']:.4f}, "
                  f"prime-hyp {bc['prime-hyperbola']['compression_share']:.4f}, "
                  f"mesh {bc['parabola-mesh']['compression_share']:.4f}, "
                  f"tie {bc['branch-tie']['compression_share']:.4f}; "
                  f"most compressed = {lr['most_compressed_member']['class']} "
                  f"f={lr['most_compressed_member']['force']:.4g}; "
                  f"prime in top-10: {lr['prime_in_top10_most_compressed']}; "
                  f"low-third |f| share = {low['abs_force_share']:.4f} "
                  f"(member share {low['member_share']:.4f})")
        if "second_method" in r:
            sm = r["second_method"]
            print(f"  second method (QR): flex dim = "
                  f"{sm['qr_flex_dim_after_rigid']}, agrees = "
                  f"{sm['agrees_with_primary']}; sweep = "
                  f"{sm['svd_tolerance_sweep']}")
        print()
    print(f"results.json written to {OUT_DIR}")


if __name__ == "__main__":
    main()
