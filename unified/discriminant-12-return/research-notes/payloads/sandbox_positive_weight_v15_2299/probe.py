"""Positive-weight probe at R3, using Lane A's frozen v15.800 reproducer
 machinery (assemble / exact_cuts / midpoint) imported unmodified.

For the anchor arc (1543, x=1) and its two neighbours (1542, 1544):
  A_x = |B_x^4|  (the nonnegative matrix whose weighted row-sum norm is
  the certificate).  For a battery of positive weights w, compute the
  float weighted bound ||A_x||_w = max_i (A_x w)_i / w_i, and the
  Perron root rho(A_x) by power iteration (Collatz-Wielandt:
  inf_w ||A_x||_w = rho(A_x); a certifying positive weight for arc x
  exists iff rho(A_x) < 282.5761).

Weights tested:
  flat            w = 1
  anchor          the base-method one-update weight from the anchor,
                  transported (this is what v15.800 / the campaign use)
  own1            one-update weight generated at the arc itself
  own2            two-update weight at the arc itself
  perron          12-update weight at the arc itself (~CW-optimal)
  anchor_pert     anchor weight x lognormal noise, sigma in
                  {0.05, 0.2, 0.5}, 20 samples each (basin measurement)
"""
import importlib.util
import hashlib
import numpy as np
from scipy.sparse import csr_matrix

SRC = ("/home/hatch/workspace/d12/lane_b/sandbox/runs/"
       "20261112-v15800-verify/lane_a_v15_800_suzuki_r3_norm_transport_obstruction.py")
spec = importlib.util.spec_from_file_location("lane_a_v15800", SRC)
base = importlib.util.module_from_spec(spec)
spec.loader.exec_module(base)

TARGET = 282.5761  # 4.10^4


def wnorm(A, w):
    return float((A @ w / w).max())


def cw_bracket(A, w):
    r = A @ w / w
    return float(r.min()), float(r.max())


def perron(A, iters=300, tol=1e-12):
    n = A.shape[0]
    w = np.ones(n)
    lo, hi = 0.0, np.inf
    for _ in range(iters):
        Aw = A @ w
        r = Aw / w
        nlo, nhi = float(r.min()), float(r.max())
        w = Aw / np.linalg.norm(Aw, np.inf)
        if abs(nhi - nlo) < tol * max(1.0, nhi):
            lo, hi = nlo, nhi
            break
        lo, hi = nlo, nhi
    return lo, hi, w


def one_update(A, w0):
    w = np.asarray(A @ w0).ravel()
    return w / w.max()


def main():
    cuts = base.exact_cuts()
    anchor = 1543
    xs = {anchor: 1.0,
          anchor - 1: base.midpoint(cuts, anchor - 1),
          anchor + 1: base.midpoint(cuts, anchor + 1)}
    mats = {}
    for idx, x in xs.items():
        B = base.assemble(3, x)
        B2 = B @ B
        B4 = B2 @ B2
        mats[idx] = abs(B4).tocsr()
        print(f"arc {idx}: x={x:.15f}  |B^4| nnz={mats[idx].nnz}", flush=True)

    # anchor weight exactly as the base method builds it (v15.800)
    w_anchor = one_update(mats[anchor], np.ones(mats[anchor].shape[0]))
    sha = hashlib.sha256(w_anchor.tobytes(order="C")).hexdigest()
    print(f"\nanchor one-update weight sha256 = {sha}")
    print("  (v15.800 ledgered: b104024d01727dff5acf95909653d161266ea67230a4a7ac3e9fbd351244ef47)")
    print(f"  weight condition = {w_anchor.max()/w_anchor.min():.6f} (ledgered 19.210785)")

    rng = np.random.default_rng(20261209)
    for idx in [anchor, anchor - 1, anchor + 1]:
        A = mats[idx]
        lo, hi, wp = perron(A)
        print(f"\narc {idx}: rho(|B^4|) in [{lo:.4f}, {hi:.4f}]  (target {TARGET})")
        print(f"  CW bracket at anchor weight: [{cw_bracket(A, w_anchor)[0]:.4f}, "
              f"{cw_bracket(A, w_anchor)[1]:.4f}]")
        tests = {}
        tests["flat"] = np.ones(A.shape[0])
        tests["anchor (base method)"] = w_anchor
        w1 = one_update(A, np.ones(A.shape[0]))
        tests["own one-update"] = w1
        tests["own two-update"] = one_update(A, w1)
        tests["perron (12 updates)"] = wp
        for name, w in tests.items():
            v = wnorm(A, w)
            print(f"  ||A||_w [{name:22s}] = {v:10.4f}   fourth root {v**0.25:.4f}   "
                  f"pass={v < TARGET}")
        for sigma in [0.05, 0.2, 0.5]:
            vals = []
            for _ in range(20):
                wp_pert = w_anchor * np.exp(sigma * rng.standard_normal(w_anchor.shape[0]))
                vals.append(wnorm(A, wp_pert))
            vals = np.array(vals)
            print(f"  anchor x lognormal(sigma={sigma}): bound min {vals.min():.2f} "
                  f"median {np.median(vals):.2f} max {vals.max():.2f}; "
                  f"pass {int((vals < TARGET).sum())}/20")


if __name__ == "__main__":
    main()
