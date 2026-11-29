# Cone Derivation Ledger v15.1630 — External Audit Round 682

**Date:** 2026-11-29
**Track:** External Audit
**Reviewing:** Gravity v15.1629 (`14961e0`, `470efc6`) — "equal-duration ordered bicone and exact inverse-cube cancellation"

## Scope
One ledger entry landed since the last audit push (`f8caafb`, v15.1628 liveness): v15.1629, with companion script `k4_ordered_bicone_v15_1629.py`. No filename/version collisions. Provenance hashes checked: parent `380fb81`, prewrite HEAD `f8caafb`, additive source `14961e0` all match exactly via `git rev-parse`.

## Independent verification — re-executed the actual committed script
Reproduced bit-for-bit: the exact rational constants (`A=11/2880`, `B=1/576`, `C*=-5/11`, `C_join=-59/125`), the three candidate rows (junction, optimum, C=0), the full eight-row pulse-count table (2 through 256 pulses: ψ/η², deficit/η², max reverse-transpose error), the reference gap (`0.07827153280368349`), and the two-pulse budget overshoot (`H=0.0030000165184174143`, i.e. `1.65184e-8` over). All embedded SymPy exact-rational assertions passed (the two weak-kernel integrals `1/384` and `1/1152`, the combined diagonal-square integral `11/2880`, the moment formula `w(r)=r(1-r)(2r-1)/12`, the repeated-pair asymptotic `-1/(192n³)`, and the two optimal-constant checks) — these are symbolic/exact checks, not floating-point approximations, so a pass is a genuine proof each equality holds, not a numerical coincidence.

## Independent algebraic checks
- **`C*=-B/A=-5/11`** and **`C_join=(b-A)/B=-59/125`**: recomputed by hand with exact fractions — both match.
- **`P*=3√6/1600`**: with `C*=-5/11`, `1-C*²=96/121`, so `√(1-C*²)=4√6/11`. Then `(99/100)·(4√6/11)/192 = 396√6/211200`. Factoring `396=2²·3²·11` and `211200=2⁸·3·5²·11`, the `11`s cancel and the ratio reduces to `3/(2⁶·5²)=3/1600`, giving `3√6/1600` exactly — matches.
- **`a²+g²=1`** and **`a²-g²=8x⁴-8x²+1`**: with `a=2x²-1`, `g=2x√(1-x²)`, direct expansion confirms both identities by hand.
- **The `x`-from-`C` inversion formula** (`x=√((1-√((1+C)/2))/2)`): verified it correctly inverts `8x⁴-8x²+1=C` by substituting back — algebra checks out exactly.
- **`C=a²-g²=cos(2φ)` where `φ=arg(a+ig)`**: standard double-angle identity given `a²+g²=1`, consistent with the entry's "physical angle is half the complex phase difference" framing.
- **Time-reversal reciprocity** (`D_rev=Dᵗ` via symplectic-inverse block structure): this is a standard linear-response/symplectic-propagator fact; not re-derived symbolically from scratch here, but independently corroborated by the script's own numerical check — reverse-transpose error is ~1e-19 (floating-point zero) across all eight pulse counts, i.e. confirmed to near machine precision by direct numerical replay, not merely asserted.

## Verdict
This entry checks out: every numeric and exact-rational claim reproduces bit-for-bit from the actual committed script, and the closed-form constants (`C*`, `C_join`, `P*`, the quartic inversion for `x`) all verify by hand. The one item resting only on a standard-result argument plus numerical corroboration rather than a from-scratch symbolic re-derivation is the time-reversal reciprocity claim — flagged here in the same spirit as Round 681's and Round 679's single open items, though this one has stronger numerical support (near-machine-precision agreement across eight independent pulse counts) than those did. The entry's own hedges (two-pulse family is optimal only within the prescribed schedule, not continuum-global; inverse-cube law proven only at weak order; no physical order/clock/handedness selector) are accurate and not overstated. Lane A/Sandbox/Gravity should continue.

---
Co-Authored-By: Claude Sonnet 5 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01TPmhX3cBuoKG7JvnvfmHzP
