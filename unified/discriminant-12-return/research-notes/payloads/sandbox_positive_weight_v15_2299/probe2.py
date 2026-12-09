"""Strided full-range R3 scan: for arcs 0, 64, 128, ..., 3072 of the 3087
exact R3 cuts (plus the anchor 1543), compute rho(|B_x^4|) by power
iteration and the transported-anchor-weight and flat-weight bounds.
Tests whether rho ~ 81.6 is uniform across the family or whether some
arcs approach the 282.5761 target (which would make the weight question
sharp there), and whether the single anchor weight certifies far arcs."""
import importlib.util
import numpy as np

SRC = ("/home/hatch/workspace/d12/lane_b/sandbox/runs/"
       "20261112-v15800-verify/lane_a_v15_800_suzuki_r3_norm_transport_obstruction.py")
spec = importlib.util.spec_from_file_location("lane_a_v15800", SRC)
base = importlib.util.module_from_spec(spec)
spec.loader.exec_module(base)

TARGET = 282.5761


def wnorm(A, w):
    return float((A @ w / w).max())


def perron_bracket(A, iters=200, tol=1e-9):
    w = np.ones(A.shape[0])
    lo, hi = 0.0, np.inf
    for _ in range(iters):
        Aw = A @ w
        r = Aw / w
        lo, hi = float(r.min()), float(r.max())
        w = Aw / np.linalg.norm(Aw, np.inf)
        if hi - lo < tol * hi:
            break
    return lo, hi


def main():
    cuts = base.exact_cuts()
    # anchor weight (base method, one update at x=1)
    B0 = base.assemble(3, 1.0)
    B02 = B0 @ B0
    A0 = abs(B02 @ B02).tocsr()
    w_anchor = np.asarray(A0 @ np.ones(A0.shape[0])).ravel()
    w_anchor /= w_anchor.max()

    idxs = sorted(set(list(range(0, 3087, 64)) + [1543]))
    print(f"scanning {len(idxs)} arcs of 3087 (stride 64 + anchor)")
    print(f"{'arc':>5} {'x':>10} {'rho_lo':>9} {'rho_hi':>9} {'flat':>9} {'anchorW':>9}")
    worst_rho, worst_flat, worst_aw = 0.0, 0.0, 0.0
    for idx in idxs:
        x = 1.0 if idx == 1543 else base.midpoint(cuts, idx)
        B = base.assemble(3, x)
        B2 = B @ B
        A = abs(B2 @ B2).tocsr()
        lo, hi = perron_bracket(A)
        fl = wnorm(A, np.ones(A.shape[0]))
        aw = wnorm(A, w_anchor)
        worst_rho = max(worst_rho, hi)
        worst_flat = max(worst_flat, fl)
        worst_aw = max(worst_aw, aw)
        print(f"{idx:>5} {x:>10.6f} {lo:>9.3f} {hi:>9.3f} {fl:>9.2f} {aw:>9.2f}", flush=True)
    print(f"\nworst over sample: rho_hi {worst_rho:.3f}, flat {worst_flat:.2f}, "
          f"anchor-weight {worst_aw:.2f}  (target {TARGET})")
    print(f"all sampled rho < target: {worst_rho < TARGET}; "
          f"all sampled anchor-weight bounds < target: {worst_aw < TARGET}; "
          f"all sampled flat bounds < target: {worst_flat < TARGET}")


if __name__ == "__main__":
    main()
