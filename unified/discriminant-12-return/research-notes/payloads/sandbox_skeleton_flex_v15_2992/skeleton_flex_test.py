#!/usr/bin/env python3
"""
Skeleton flex test — Sandbox probe for the Discriminant-12 Return (Cone) project.

CLAIM UNDER TEST (Jeremy, 2026-12-31): the cone is a skeleton of lattice joints
connected by the family of conics; tip-up / open-down it holds symmetric; flipped
it deforms and collapses "in a decomposing way, based on the skeleton"; primes are
the hyperbola folds with the minimum 2 points of freedom (d(n) = 2).

Falsifiable core tested here, on the explicit finite pin-jointed frame built below:
  (a) Does the frame admit an ANTI-symmetric infinitesimal flex (a deformation mode
      breaking the mirror symmetry X -> -X), after rigid-body modes are removed?
  (b) Under flipped (+T, compression-side) loading, does compression concentrate
      on composite-hyperbola members / initiate at interior joints of composites
      rather than on prime-hyperbola members?

This tests the mechanical frame built from the construction below — infinitesimal
(linearized) flexes, 2D (T,X) section only, finite N. It is NOT a test of RH.

CONSTRUCTION (exactly as specified):
  - Joint: an ORDERED factor pair (a,b), a>=1, b>=1, a*b <= N.
    Doubled coordinates T2 = a+b, X2 = b-a  (T2^2 - X2^2 = 4ab exactly);
    float position (T, X) = (T2/2, X2/2). T is the AM of (a,b), X the
    half-difference; fold at X = 0 iff a = b.
  - Members (deduped):
      1. Row:    (a,b)-(a,b+1)   when both joints exist.
      2. Column: (a,b)-(a+1,b)   when both joints exist.
      3. Hyperbola: for fixed n, all joints with a*b = n ordered by a ascending,
         consecutive pairs connected.
    Classification: a hyperbola member with n prime -> "prime-hyperbola";
    n composite -> "composite-hyperbola"; otherwise "mesh".
    (If a member were both mesh and hyperbola class, hyperbola class wins.
     In fact the two families are disjoint as joint pairs — hyperbola members
     change both coordinates, mesh members change exactly one — but the rule
     is implemented anyway.)

METHOD:
  - Rigidity matrix R (members x 2*joints), standard bar-framework rows
    (unit direction cosines): (R u)_e = e_hat . (u_j - u_i) = elongation rate.
  - Flex space = right nullspace of R via SVD, relative tolerance TOL_REL
    (singular values <= TOL_REL * sigma_max counted as zero); the singular
    values bracketing the cutoff are reported so the gap is visible.
  - Rigid-body modes (2 translations, 1 rotation about the origin) are
    identified by projection onto the analytic rigid modes and projected out;
    the residual flex dimension is reported.
  - Symmetry: mirror M swaps (a,b) -> (b,a) (X -> -X) and acts on displacement
    fields by u_{M(i)} = S u_i, S = diag(1,-1) in (T,X). The matrix
    A = W^T Pi W on an orthonormal residual-flex basis W has eigenvalues in
    [-1,1] (exactly +-1 if the flex space is Pi-invariant, which it is when
    the frame is mirror-symmetric — verified numerically). Eigenvalues within
    EIG_TOL of +1 / -1 count as symmetric / antisymmetric flex dimensions.
  - Load test: uniform load (-1,0) at every joint (orientation A, "hanging",
    load in -T) and (+1,0) (orientation B, "flipped"). Solve R^T f = load in
    the least-squares (minimum-norm) sense. Sign convention: with R rows as
    above, joint equilibrium is -R^T tau + L = 0 for bar tensions tau, so
    solving R^T f = L gives f = tau: f_e > 0 is TENSION, f_e < 0 COMPRESSION.
    (Orientation B is exactly -A by linearity; both are reported anyway.)
  - Sanity: exact integer identity per joint; member endpoint existence;
    at N=144 the flex dimension is recomputed independently (pivoted QR rank,
    and SVD at two other tolerances) and agreement is checked.

Run:  ~/workspace/.venv-dxf/bin/python ~/workspace/d12/skeleton_flex_test.py
Writes results.json next to the report in the goal files folder and prints
all headline numbers.
"""

import json
import os

import numpy as np
from scipy import linalg as sla

OUT_DIR = os.path.expanduser(
    "~/workspace/goals/discriminant-12-return-research-project/"
    "files/skeleton-flex-test"
)
N_VALUES = [60, 144, 252]
TOL_REL = 1e-8        # relative SVD cutoff for rank / nullspace
EIG_TOL = 1e-6        # eigenvalue tolerance for symmetry classification
FORCE_RTOL = 1e-7     # relative threshold: |f| below this * max|f| counts as zero


# ---------------------------------------------------------------- construction

def primes_upto(n):
    sieve = bytearray(b"\x01") * (n + 1)
    sieve[0:2] = b"\x00\x00"
    for p in range(2, int(n ** 0.5) + 1):
        if sieve[p]:
            sieve[p * p::p] = b"\x00" * len(sieve[p * p::p])
    return sieve


def build_frame(N, is_prime):
    """Return joints, positions, members for the frame at size N."""
    joints = [(a, b) for a in range(1, N + 1) for b in range(1, N // a + 1)]
    index = {p: i for i, p in enumerate(joints)}

    # Exact-integer sanity: T2^2 - X2^2 == 4ab for every joint.
    for (a, b) in joints:
        T2, X2 = a + b, b - a
        assert T2 * T2 - X2 * X2 == 4 * a * b, (a, b)

    pos = np.array([((a + b) / 2.0, (b - a) / 2.0) for (a, b) in joints])

    cls = {}   # (i, j) with i < j  ->  class label
    m_n = {}   # (i, j)             ->  hyperbola n, or None for mesh members

    # Mesh members first (hyperbola class overwrites, per the stated rule).
    for (a, b) in joints:
        i = index[(a, b)]
        for q in ((a, b + 1), (a + 1, b)):
            if q in index:
                j = index[q]
                key = (i, j) if i < j else (j, i)
                cls[key] = "mesh"
                m_n[key] = None

    # Hyperbola members: fixed n, joints ordered by a ascending, consecutive.
    for n in range(2, N + 1):
        chain = [(a, n // a) for a in range(1, n + 1) if n % a == 0]
        label = "prime-hyperbola" if is_prime[n] else "composite-hyperbola"
        for p, q in zip(chain, chain[1:]):
            i, j = index[p], index[q]
            key = (i, j) if i < j else (j, i)
            cls[key] = label
            m_n[key] = n

    members = [(i, j, cls[(i, j)], m_n[(i, j)]) for (i, j) in sorted(cls)]
    # Endpoint-existence sanity (by construction, but asserted explicitly).
    J = len(joints)
    for (i, j, _, _) in members:
        assert 0 <= i < J and 0 <= j < J and i != j
    return joints, index, pos, members


def rigidity_matrix(pos, members):
    J = len(pos)
    R = np.zeros((len(members), 2 * J))
    for e, (i, j, _, _) in enumerate(members):
        d = pos[j] - pos[i]
        L = np.hypot(d[0], d[1])
        assert L > 0
        u = d / L
        R[e, 2 * i:2 * i + 2] = -u
        R[e, 2 * j:2 * j + 2] = u
    return R


# ------------------------------------------------------------------- analysis

def apply_mirror(V, joints, index):
    """Apply the mirror operator Pi to each column of V (shape (2J, k)).

    (Pi u)_{M(i)} = S u_i with S = diag(1, -1) in (T, X); M swaps (a,b)->(b,a).
    """
    J = len(joints)
    perm = np.array([index[(b, a)] for (a, b) in joints])
    W = np.empty_like(V)
    blocks = V.reshape(J, 2, -1)              # blocks[i] = u_i, shape (2, k)
    mirrored = blocks.copy()
    mirrored[:, 1, :] *= -1.0                 # S = diag(1, -1)
    out = np.empty_like(blocks)
    out[perm] = mirrored                      # out[M(i)] = S u_i
    return out.reshape(2 * J, -1)


def analyse(N, is_prime, second_method=False):
    joints, index, pos, members = build_frame(N, is_prime)
    J = len(joints)
    M = len(members)
    classes = [c for (_, _, c, _) in members]
    class_counts = {c: classes.count(c) for c in
                    ("mesh", "prime-hyperbola", "composite-hyperbola")}

    R = rigidity_matrix(pos, members)
    # Economy SVD: M > 2J here, so Vh is (2J, 2J) and carries the full nullspace.
    _, s, Vh = np.linalg.svd(R, full_matrices=False)
    smax = s[0]
    rank = int(np.sum(s > TOL_REL * smax))
    null_dim = 2 * J - rank
    V = Vh[rank:].T                            # (2J, null_dim) orthonormal flex basis
    bracket = {
        "sigma_at_rank_minus1": float(s[rank - 1]) if rank >= 1 else None,
        "sigma_at_rank": float(s[rank]) if rank < len(s) else None,
        "sigma_max": float(smax),
        "tol_rel": TOL_REL,
    }

    # Analytic rigid-body modes: translations and rotation about the origin.
    tT = np.zeros((2 * J,)); tT[0::2] = 1.0
    tX = np.zeros((2 * J,)); tX[1::2] = 1.0
    rot = np.zeros((2 * J,))
    rot[0::2] = -pos[:, 1]                     # u_T = -X
    rot[1::2] = pos[:, 0]                      # u_X =  T
    Qr, _ = np.linalg.qr(np.column_stack([tT, tX, rot]))
    proj = V.T @ Qr                            # (null_dim, 3)
    proj_svals = np.linalg.svd(proj, compute_uv=False)
    rigid_in_null = int(np.sum(proj_svals > 0.5))
    Wres = V - Qr @ proj.T                     # residual flex candidate vectors
    Uw, sw, _ = np.linalg.svd(Wres, full_matrices=False)
    flex_dim = int(np.sum(sw > 0.5))
    W = Uw[:, :flex_dim]                       # orthonormal residual flex basis

    # Symmetry decomposition of the residual flex space.
    if flex_dim > 0:
        PiW = apply_mirror(W, joints, index)
        A = W.T @ PiW
        A = 0.5 * (A + A.T)
        evals = np.linalg.eigvalsh(A)
        invari_resid = float(np.linalg.norm(PiW - W @ A))
        sym_dim = int(np.sum(evals > 1.0 - EIG_TOL))
        anti_dim = int(np.sum(evals < -1.0 + EIG_TOL))
        mid = int(flex_dim - sym_dim - anti_dim)
    else:
        evals = np.zeros(0)
        invari_resid = 0.0
        sym_dim = anti_dim = mid = 0

    # Characterise the antisymmetric flexes (basis-independent envelope).
    anti_info = None
    if anti_dim > 0:
        evecs = np.linalg.eigh(A)[1]
        Wa = W @ evecs[:, evals < -1.0 + EIG_TOL]     # (2J, anti_dim)
        disp = Wa.reshape(J, 2, anti_dim)
        env = np.sqrt(np.sum(disp ** 2, axis=(1, 2)))  # per-joint envelope
        joint_n = np.array([a * b for (a, b) in joints])
        prime_joint = np.array([bool(is_prime[n]) for n in joint_n])
        order = np.argsort(-env)
        top = []
        for i in order[:10]:
            a, b = joints[i]
            top.append({
                "joint": [a, b], "n": int(joint_n[i]),
                "n_class": ("prime" if is_prime[joint_n[i]]
                            else ("square" if a == b else "composite")),
                "on_fold": bool(a == b),
                "envelope": float(env[i]),
            })
        anti_info = {
            "prime_joint_energy_share": float(
                np.sum(env[prime_joint] ** 2) / np.sum(env ** 2)),
            "max_envelope_joint": top[0],
            "top10_joints": top,
        }

    # Load test. f solves R^T f = load (least squares, min-norm); f>0 tension.
    def load_run(sign):
        L = np.zeros(2 * J)
        L[0::2] = float(sign)   # sign=-1: load ( -1, 0 ) = -T; +1: +T
        f, *_ = np.linalg.lstsq(R.T, L, rcond=None)
        resid = float(np.linalg.norm(R.T @ f - L))
        rel = resid / float(np.linalg.norm(L))
        fmax = float(np.max(np.abs(f))) if M else 0.0
        thr = FORCE_RTOL * max(fmax, 1.0)
        comp = f < -thr
        comp_abs = np.where(comp, -f, 0.0)
        total_comp = float(np.sum(comp_abs))
        by_class = {}
        for c in ("mesh", "prime-hyperbola", "composite-hyperbola"):
            sel = np.array([cc == c for cc in classes])
            by_class[c] = {
                "compression_carried": float(np.sum(comp_abs[sel])),
                "compression_share": (float(np.sum(comp_abs[sel]) / total_comp)
                                      if total_comp > 0 else 0.0),
                "member_count": int(np.sum(sel)),
                "member_share": float(np.sum(sel) / M),
                "n_compressed": int(np.sum(comp & sel)),
            }
        order = np.argsort(f)                  # most negative (compressed) first
        most = int(order[0])
        i, j, c, n = members[most]
        top10 = [members[int(k)] for k in order[:10]]
        return {
            "load_sign_T": int(sign),
            "equilibrium_residual_norm": resid,
            "equilibrium_residual_relative": rel,
            "max_abs_force": fmax,
            "total_compression": total_comp,
            "by_class": by_class,
            "most_compressed_member": {
                "endpoints": [joints[i], joints[j]], "class": c, "n": n,
                "force": float(f[most]),
            },
            "prime_in_top10_most_compressed": bool(
                any(cc == "prime-hyperbola" for (_, _, cc, _) in top10)),
            "top10_most_compressed_classes": [cc for (_, _, cc, _) in top10],
        }

    loads = {"A_hanging_minusT": load_run(-1), "B_flipped_plusT": load_run(1)}

    result = {
        "N": N,
        "n_joints": J,
        "n_members": M,
        "member_class_counts": class_counts,
        "rank_R": rank,
        "self_stress_dim": M - rank,
        "null_dim_total": null_dim,
        "rigid_modes_in_nullspace": rigid_in_null,
        "residual_flex_dim": flex_dim,
        "singular_value_bracket": bracket,
        "symmetric_flex_dim": sym_dim,
        "antisymmetric_flex_dim": anti_dim,
        "flex_eigs_unclassified": mid,
        "flex_symmetry_eigenvalues": [float(e) for e in evals],
        "mirror_invariance_residual": invari_resid,
        "antisymmetric_characterisation": anti_info,
        "loads": loads,
    }

    if second_method:
        # Independent recomputation at this N: pivoted-QR rank + SVD tol sweep.
        _, Rq, _ = sla.qr(R, pivoting=True)
        d = np.abs(np.diag(Rq))
        rank_qr = int(np.sum(d > TOL_REL * d[0]))
        sweep = {}
        for tol in (1e-6, 1e-8, 1e-10):
            rk = int(np.sum(s > tol * smax))
            sweep[str(tol)] = {"rank": rk, "null_dim": 2 * J - rk}
        result["second_method"] = {
            "qr_pivoting_rank": rank_qr,
            "qr_flex_dim_after_rigid": (2 * J - rank_qr) - rigid_in_null,
            "svd_tolerance_sweep": sweep,
            "agrees_with_primary": bool(
                (2 * J - rank_qr) - rigid_in_null == flex_dim),
        }
    return result


def main():
    os.makedirs(OUT_DIR, exist_ok=True)
    is_prime = primes_upto(max(N_VALUES))
    all_results = {}
    for N in N_VALUES:
        r = analyse(N, is_prime, second_method=(N == 144))
        all_results[str(N)] = r
        print(f"=== N = {N} ===")
        print(f"  joints = {r['n_joints']}, members = {r['n_members']} "
              f"{r['member_class_counts']}")
        print(f"  rank(R) = {r['rank_R']}, null dim = {r['null_dim_total']}, "
              f"rigid in null = {r['rigid_modes_in_nullspace']}, "
              f"residual flex dim = {r['residual_flex_dim']}")
        print(f"  sigma bracket: last kept = "
              f"{r['singular_value_bracket']['sigma_at_rank_minus1']:.6g}, "
              f"first dropped = {r['singular_value_bracket']['sigma_at_rank']:.6g}")
        print(f"  symmetric flexes = {r['symmetric_flex_dim']}, "
              f"ANTISYMMETRIC flexes = {r['antisymmetric_flex_dim']}, "
              f"unclassified = {r['flex_eigs_unclassified']}")
        if r["antisymmetric_characterisation"]:
            ac = r["antisymmetric_characterisation"]
            print(f"  antisym: prime-joint energy share = "
                  f"{ac['prime_joint_energy_share']:.4f}, "
                  f"max-envelope joint = {ac['max_envelope_joint']}")
        for name, lr in r["loads"].items():
            ch = lr["by_class"]["composite-hyperbola"]
            ph = lr["by_class"]["prime-hyperbola"]
            print(f"  load {name}: rel. equilibrium residual = "
                  f"{lr['equilibrium_residual_relative']:.4f}; "
                  f"composite-hyp compression share = "
                  f"{ch['compression_share']:.4f} (member share "
                  f"{ch['member_share']:.4f}); prime-hyp compression share = "
                  f"{ph['compression_share']:.4f}; most compressed = "
                  f"{lr['most_compressed_member']['class']} "
                  f"f={lr['most_compressed_member']['force']:.4g}; "
                  f"prime in top-10 compressed: "
                  f"{lr['prime_in_top10_most_compressed']}")
        if "second_method" in r:
            sm = r["second_method"]
            print(f"  second method (QR): flex dim = "
                  f"{sm['qr_flex_dim_after_rigid']}, agrees = "
                  f"{sm['agrees_with_primary']}; SVD tol sweep = "
                  f"{sm['svd_tolerance_sweep']}")
        print()
    with open(os.path.join(OUT_DIR, "results.json"), "w") as fh:
        json.dump({"tolerances": {"svd_tol_rel": TOL_REL, "eig_tol": EIG_TOL,
                                  "force_rtol": FORCE_RTOL},
                   "results": all_results}, fh, indent=2)
    print(f"results.json written to {OUT_DIR}")


if __name__ == "__main__":
    main()
