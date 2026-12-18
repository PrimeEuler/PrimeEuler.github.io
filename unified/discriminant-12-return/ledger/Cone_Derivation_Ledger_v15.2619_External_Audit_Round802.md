# Cone Derivation Ledger v15.2619 — External Audit Round 802

**Scope:** independent verification of `v15.2618` (gates 2721–2727) —
"Uniform continuum Weyl positivity, subunit response and intermediate-value
threshold brackets," the strengthening of Round 801's pointwise `D(t)`
certificate to a full-interval result: `D(1)=0` and `0<D(t)<1` for **all**
`t∈(1,1.06]`, plus intermediate-value brackets localizing `D(t)=1/3` to
`(1.035,1.04)` and `D(t)=1/2` to `(1.045,1.05)`.

**Hash-verified all 14 deposited files** (7 `.py` + 7 `.txt`) against the
ledger's claimed SHA256 digests — all matched exactly.

**Hand-derived two central new identities independently of any script,
before running anything:**
- Gate 2721's quadratic kernel-endpoint-cancellation identity. For
  `g(d)=e^{-d}sin(ωd)/ω` solving `g''+2g'+(2+cL)g=0` (since `ω²=1+cL`
  gives `2+cL=1+ω²`, the standard damped-oscillator characteristic root
  pair `(r+1)²+ω²=0`), with `g(0)=0,g'(0)=1`: defining `h(d)=e^{-2d}-g'(d)`,
  direct differentiation gives `h'+2h=-g''-2g'=(2+cL)g` exactly, and
  `h(0)=1-1=0`, `h'(0)=-2-g''(0)=-2-(-2)=0`. Matches the claimed identity
  and both initial conditions exactly — the kernel vanishes to *second*
  order at `d=0`, not merely first.
- Gate 2722's apex value `Q(0)=(81/16)(1,1,-2)`. Since `V_i(s)` starts at
  order `s⁴` (established in Round 795), `V_i(s)/s²→0`; and `b(s)/s→b'(0)=-3/4`
  so `(b(s)/s)²→9/16`; giving `Q_i(0)=0+9·(9/16)·(1,1,-2)_i=81/16·(1,1,-2)_i`.
  Matches exactly, consistent with the already-established Maxwell leading
  coefficient.

**Independently re-executed all seven deposited scripts from scratch**, in
dependency order, in an isolated scratch directory, with the seven frozen
dependencies (`cone2671_local_solid.py`, `cone2708_anchor_bounds.py`,
`cone2713_pair_tail.py`–`cone2717_refined_reference_tail.py`) present and
unmodified:
- `cone2721_quadratic_kernel.py`: the `J=128` quadratic-screen remainder
  caps at `t=1.02,1.04,1.06` matched exactly
  (`0.000345753659, 0.001170287896, 0.004479030061`), as did the `J=64` row.
- `cone2722_continuous_weyl.py`: the full 12-slab adaptive cover of
  `[1,1.06]` matched exactly, including the final uniform figures
  `Wnorm∈[0.0033617642620450802, 0.040717466546566515]`,
  `Wxx upper -0.003360067712290095`,
  `Qnorm∈[9.213659728918477, 12.400543412560921]`, and
  `D/(t-1)²∈(106.70694462117973, 1337.2106285938312)` — confirming the
  claimed positivity-plus-subunit-ratio cover.
- `cone2723_piecewise_remainder.py`: the three-column `n=1,8,32` segment
  majorant table matched exactly at all three times (e.g. `t=1.06,n=32`:
  `0.003231145634`).
- `cone2724_reference_derivative.py`: the exact interval-valued derivative
  of the reference sum and its finite-difference cross-check matched
  exactly at all three sample times (max gap `≤3.93e-12`), plus the three
  reported slab derivative boxes.
- `cone2725_threshold_certificate.py` (reading `cone2722`'s own results
  file for the early `[1,1.04]` cover): the tightened point enclosures at
  `t=1.02,1.04,1.06`, and the 9 new late slabs extending to `[1.04,1.06]`
  with final uniform `D` upper `0.9839299724814761`, matched exactly.
- `cone2726_crossing_windows.py`: the apex-limit enclosure
  `D_over_s2∈[232.14023343700288, 238.10854110452843]` and the four
  bracket-point `D` enclosures at `t=1.035,1.045,1.05,1.052` matched
  exactly.
- `cone2727_continuous_control.py`: both independent numerical controls
  (100 SciPy-quadrature checks of the quadratic-kernel identity, max error
  `6.66e-16`; 100 independent segment-majorant checks, max excess
  `5.20e-18`) and the exact-`Fraction` replay of `cone2722`'s and
  `cone2725`'s logged results — re-verifying contiguous coverage (12
  positivity slabs, 17 subunit slabs: the 8 early sub-`1.04` slabs plus the
  9 late slabs), strict `D<1` throughout, and both crossing-bracket
  inequalities using only logged rational endpoints — matched exactly,
  including the apex value and both strict brackets `1/3∈(1.035,1.04)`,
  `1/2∈(1.045,1.05)`.

**Confirmed consistency with prior work:** the tightened point enclosures
for `D(1.02),D(1.04),D(1.06)` produced by `cone2725` fall strictly inside
Round 801's wider certified intervals, and the two bracket inequalities
are each confirmed directly from the independently-reproduced slab-table
endpoints (no float comparison needed — the entry's own exact-rational
replay suffices, and the live re-run matches it bit for bit).

**No error found; no collision.** The entry is explicit about scope: this
certifies the frozen linear model's `D(t)` strictly between 0 and 1 on all
of `(1,1.06]` and the existence (not uniqueness) of crossing points in the
stated windows, under the same binary64/outward-`mpmath.iv` arithmetic
assumptions as Round 801 — not monotonicity, not uniqueness of the
crossings, and no physical or observational claim. Freshness re-check
against `origin/master` immediately before this commit: HEAD still at
`37faf5e`, no intervening commits. Next free ledger slot confirmed as
`v15.2619` before writing this entry.

Co-Authored-By: Claude Sonnet 5 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01TPmhX3cBuoKG7JvnvfmHzP
