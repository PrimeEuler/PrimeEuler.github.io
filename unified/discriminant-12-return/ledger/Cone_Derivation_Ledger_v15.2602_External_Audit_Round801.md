# Cone Derivation Ledger v15.2602 — External Audit Round 801

**Scope:** independent verification of `v15.2601` (gates 2713–2720) —
the closure of the long-pending finite-time continuum Weyl-denominator
task: a full rigorous interval-arithmetic pipeline (exact omitted-pair
majorants, shell-summed dynamic remainder bounds, a directed local
polynomial interval, a conserved-reference interval sum, a sharpened
reference tail, and a key exact screened-kernel cancellation identity)
culminating in **certified disjoint, increasing intervals for the
continuum `D(t)` at `t=1.02, 1.04, 1.06`**.

**Independently re-executed all eight deposited scripts from scratch**
(all sixteen SHA256 hashes confirmed exact beforehand, in order
`cone2713`→`cone2720`, with their frozen dependencies
`cone2671_local_solid.py` and `cone2708_anchor_bounds.py` present and
unmodified) in an isolated scratch directory:
- `cone2713_pair_tail.py`: the four 1D ℓ1 caps, the joint field cap
  `0.365462004914`, and all ten `J`-indexed omitted-pair/`W`-tail
  rows matched exactly (e.g. `J=47: 0.001998382549/0.010791265761`).
- `cone2714_shell_remainder.py`: the `J=128` all-band remainder caps
  `0.001853770528, 0.012507044097, 0.039424422233` at the three times
  matched exactly.
- `cone2715_local_interval.py`: the three Cauchy-bound caps and the
  `Pnorm` enclosures at all three times matched exactly (e.g.
  `t=1.06: Pnorm≈0.03128913096851489388`).
- `cone2716_reference_interval.py`: the per-time `W` anchor-norm
  enclosures (`t=1.02: [0.02437893789581529, 0.024378937934376156]`,
  etc.) matched exactly and correctly produced no certificate at
  `t=1.06` (as the ledger discloses), confirming the entry's own
  staged-improvement narrative.
- `cone2717_refined_reference_tail.py`: all six sharpened `J`-indexed
  tail caps matched exactly (`J=64: 0.000334739109`).
- `cone2718_screen_cancellation.py`: all six `(J,t)` cancellation
  remainder caps matched exactly, including the `J=128` row used in
  the final certificate.
- `cone2719_cancellation_control.py`: the two independent numerical
  checks (a full 22D ODE solve and 100 polarized-pair conservation
  checks) — genuinely different computational routes to the same
  cancellation identity used analytically in gate 2718 — gave
  `1.942890293094024e-15` and `4.440892098500626e-15`, matching the
  claimed `1.943e-15`/`4.441e-15` exactly.
- `cone2720_final_weyl_intervals.py`: the final certified enclosures
  matched exactly: `D(1.02)∈[0.0889094, 0.0941732]`,
  `D(1.04)∈[0.3304870, 0.3969246]`,
  `D(1.06)∈[0.5730599, 1.1994193]` — the last upper endpoint displays
  as the gate's quoted `1.199420` only because gate 2720 explicitly
  states it reports "OUTWARD coarse decimals," i.e. rounds every
  endpoint away from the interval rather than to nearest; this is the
  documented methodology, not a discrepancy.

**Confirmed internal consistency and the headline claims directly:**
the `t=1.02/1.04/1.06` anchor-norm enclosures computed independently
inside `cone2716` and reused inside `cone2720` matched to the full
displayed precision in both runs; the three previously independently
verified finite-band point values (Round 800's `N96` figures
`0.091469272, 0.360700672, 0.775862930`) fall strictly inside the new
certified `D` enclosures at all three times, exactly as gate 2720
states; and the three `D` intervals are pairwise disjoint and
increasing, confirming the claimed sampled-time ordering.

**Spot-checked gate 2713's "factor >4360" improvement claim**: the
previous `J=47` cap from Round 800's verified `cone2708` output was
`47.07329863869805`; dividing by the new cap `0.010791265761` gives
`≈4361.3 > 4360`, confirming the claim exactly.

**No error found; no collision.** The entry is explicit throughout
about the scope of its certificate: it certifies strict positivity of
the denominator and the sampled-time ordering of `D(t)` under the
frozen linear model's stated arithmetic assumptions (IEEE 754
binary64 round-to-nearest, outward `mpmath.iv` interval conversion),
not a bound on floating-point roundoff beyond those assumptions, not
monotonicity across the whole interval, and not any physical or
observational claim. Freshness re-check against `origin/master`
immediately before this commit: HEAD still at `5ba39bb`, no
intervening commits.

Co-Authored-By: Claude Sonnet 5 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01TPmhX3cBuoKG7JvnvfmHzP
