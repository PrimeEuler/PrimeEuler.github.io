# Cone Derivation Ledger v15.2969 — Sandbox return on G3041-SB: cancellation-preserving local-translation cover, second stage

Sandbox lane return for the formal handoff **G3041-SB** (v15.2950;
originating as the hand-back in v15.2949's Next steps). The
shifted/subdivided local polynomial basis required by the handoff is
built, validated, benchmarked FIRST at the matched 38,400-test cap
against G3028's factored Taylor evaluator and the stage-1
monomial-range evaluator, and then run as a resume over the single
frozen **G3033 frontier** (19,524 leaves, grouped under their 1,142
G3031 ancestors; no double counting).

**Headline.** Combined accepted volume rises from
9.199377433570621% to **18.909023526051527%** (exact fraction
26612084783083/140737488355328); reserved 0; open
**81.09097647394847%** (114125403572245/140737488355328). Chained
exact accounting (G3031 + stage-1 resume + this resume) verifies:
tree identities at both levels, frontier uniqueness and volume at
both levels, stage-3 classified volume exactly equal to the stage-1
open fraction, fractions summing to exactly 1
(`cone3041_accounting_results.txt`).

**The broad exterior outside the 0.03 reserve boxes does NOT
close.** 42,084 leaves remain open (depth histogram in
`cone3041_resume500_results.txt`). The two candidate basins remain
explicitly OPEN inside the open fraction: no box was removed by
reservation this stage (reserved count 0 in every run), and nothing
here touches the certified collars (G3039/G3040, widened by
G3059–G3066 and G3067–G3075) or the intermediate annuli, which remain
Gravity's retained work. No global-minimum, complete-cover, or
uniqueness claim is made. **Global crossing remains OPEN.** A full
exterior certificate alone would not prove uniqueness or a global
transition within the reserved neighbourhoods, and this is not one.

Frozen conditions held throughout: slab
ω = .00688403902631572 ± 1e-10; uniform remainder
||A−A₆|| < 1.2e-9 subtracted; boxes removed only when full gain
> .000377 across the slab; two-chart parameter-volume accounting
(accepted/open/reserved), not Haar probability.

## Method (payload `cone3041_shift_cover.cpp`)

Per anchor box (a dyadic ancestor of the boxes it serves) and per
chart, the exact stage-1 D¹⁰ numerator coefficients (19,481
monomials, downward closed: v-degree ≤ 20, t-degree ≤ 10, total
degree ≤ 30) are

1. **shifted** to the anchor centre by factorised one-dimensional
   binomial line transforms run in three channels (signed midpoints,
   absolute midpoints, radii), γ = 2⁻³⁶ rounding guards, stored
   radius rad = up(Q·(1+2⁻³⁶) + 2⁻³⁶·P + 2⁻⁴⁴(1+|mid|)). The shift
   is a change of basis performed BEFORE any bounding, so
   coefficient cancellation is preserved in the midpoints — the
   point of the handoff, in contrast to stage 1's independent
   monomial ranges (a confirmed clean negative, R833).
2. **divided locally by Dloc¹⁰**: A₆'s own Taylor coefficients at
   the anchor are computed by ten staged divisions by the degree-2
   local denominator series (6 nonconstant taps). This restores the
   ∇P vs A₆·∇D¹⁰ cancellation that a shift of P alone misses.
   P-space error terms (stage-1 prune remainder, coefficient radii,
   staged-division residuals) are divided by dmin10, the certified
   minimum of D¹⁰ over the anchor box, when expressed in A₆ units;
   the stored series is truncated at degree K from the ladder
   {2,…,30} with tail budget 1e-5, the tail bounded by
   degree-bucketed absolute sums of the quotient coefficients over
   the anchor box.
3. **tested** by the G3028-structured contract-first Hermitian test
   on A₆ directly (no max-D¹⁰ division of the test): degree ≤ 2
   anchor coefficients are contracted with the Q,T preconditioner
   weights BEFORE absolute values; degrees ≥ 3 and the tau/rem
   terms are bounded at entry level; split scores are the
   contracted linear coefficients, width-weighted.

Anchors form a lazy tree (levels 0–2) over each task root: an
anchor whose rigorous tail exceeds 2e-4 is refined into
half/quarter sub-anchors (built by the same shift+division from the
global coefficients); test boxes route to the deepest sub-anchor
containing them whose relative depth they have reached; anchors
that will be refined store at most degree 16 (tail recomputed
honestly at that degree); at most 96 anchors per tree, beyond which
boxes fall back to a containing ancestor anchor (sound).
Exploration is best-first: children inherit the parent's H error as
priority, ties broken by larger volume. Two scheduling orders were
tried and both are reported: pure volume-first breadth-first burned
the whole cap on shallow boxes (at cap 300 from depth-6 roots it
reaches only depth ~14, where nothing passes — a clean negative for
that ordering with this evaluator, against the handoff's stated
preference, which was implemented first); the best-first order
above produced the numbers below.

## Validation

- Width-0 probe at (.27, −.18, .61, .7) reproduces the stage-1
  centres to 9 digits (chart 0 error 0.0005826362 vs stage-1
  0.0005826245; lower 0.0748601871 vs 0.0748601880); quotient
  centres match stage-1 centres × D¹⁰ to 5.3e-14; entry ranges
  essentially exact (worst-entry sampled true half-width 0.001299
  vs computed R = 0.001301 at w = 0.001). Full probe table:
  `cone3041_probe_results.txt`.
- The stored anchor coefficients were verified against an
  independent Python shift+division implementation at a chart-2
  sub-anchor: worst coefficient discrepancy 5.3e-11 over the
  sampled slots (rounding level).
- σ_min sampling (independent evaluation of the deposited
  polynomial, 32×4 assembly A[row, col] = mid(im 0) + i·mid(im 1)
  as in stage 1's `cone3033_check.py`): 14 boxes, both charts,
  w ∈ [0.002, 0.05] — all certified lower bounds ≤ sampled minimum
  σ_min, no violations. Passed-box audits
  (`cone3041_passed_box_audit.py`): all 5,720 samples over the 143
  passed boxes of the single-root validation run have σ_min >
  0.000377 (worst 0.0930519); 10,000 samples over 250 of batch 72's
  1,942 passed boxes: worst σ_min 0.0365022, zero violations.
  Certified bounds are valid but loose: true σ_min in certified
  regions is typically 10–100× the certified bound.
- **G3038 replay** (per the v15.2949 reproduction order): after
  regenerating `cone2919_chart_coeffs.txt` locally (chart checks
  max discrepancy 7.1e-15), `cone3038_exact_decimal_replay.py`
  output is byte-identical to Gravity's deposited results
  (contraction 0.0021798726560438558, displacement
  1.589224247816317e-08; the threaded Decimal precision-28 defect
  reproduced, the corrected exact conversion confirmed). Payload:
  `cone3041_g3038_replay_results.txt`.

## Benchmark (required by the handoff; matched 38,400-test cap)

128 depth-6 root tasks × cap 300, target .000377, reserve
halfwidth .03, 4 threads, this machine; G3028 and stage-1 numbers
are same-machine reruns. Full table:
`cone3041_benchmark_summary.txt`.

| evaluator | wall s | pass | accepted vol % | min accepted | tests/s | vol/s |
|---|---|---|---|---|---|---|
| G3028 factored Taylor | 78.3 | 18,620 | 1.7785429954528809 | 0.00037714482989388445 | 490.4 | 2.271e-4 |
| stage-2 shifted quotient | 470.6 | 18,214 | 0.46114050783216953 | 0.00037863589478852365 | 81.6 | 9.798e-6 |
| stage-1 monomial ranges | 118.3 | 17,718 | 0.0027788085390056949 | 0.00037708777369937189 | 324.6 | 2.349e-7 |

Stage-2 extras: 263 anchors built, translation 1,425.8 CPU s,
peak RSS 646,443,008 B. Exact benchmark accounting:
passed 9902917/2147483648, reserved 0, open 2137580731/2147483648.

Reading (negatives included, as required): the local-translation
method is a ~166× improvement in accepted volume over the stage-1
monomial-range evaluator at matched cap (~42× its volume/sec),
confirming that preserving cancellation before bounding is the
right direction for the polynomial representation. It does NOT
beat G3028's factored Taylor evaluator on this benchmark (3.9×
less accepted volume, 6.0× slower wall): at the small boxes that
dominate a cap-300 exploration the stage-2 bounds are loose (see
Validation), and anchor translation amortises only over the tests
each anchor serves. The method's advantage appears where anchors
are reused over deep subtrees — the resume below.

## Resume over the frozen G3033 frontier (cap 500/leaf, max depth 50)

Executed as one tracked run over 277 G3031 ancestors (chunk 0)
plus 73 batches of 12 ancestors (the remaining 865), because
long-running processes on this machine are killed unpredictably;
each batch is an independent invocation over a disjoint,
ancestor-grouped subset of the 19,524 leaves. Per-run headlines:
`cone3041_resume_batch_headlines.txt`; merge:
`cone3041_merge.py`. Totals: **tests 2,858,394; pass 1,417,917;
reserved 0; open leaves 42,084; min accepted
0.00037701200366516016; anchors built 2,094; translation
11,534.07 CPU s; summed wall 14,370.2 s.** Stage-3 accepted
fraction 109320896309991/1125899906842624 = 9.709646092480906% of
the two-chart total — against stage 1's resume gain of
0.006479739850906441% over the same frontier. One batch (72) was
re-run end-to-end as a determinism check: identical totals and
identical min accepted.

**Bottleneck.** The remaining open volume concentrates where
σ_min sits near the .000377 threshold: there the contract-first
bound's error approaches 1 and subdivision gains shrink (the
depth-50 cap leaves 336 leaves unresolved at the cap; the open
histogram's mass sits at depths 9–20, the shallow G3033 leftovers
whose subtrees are widest). Anchor translation is ~80% of the
compute (11,534 of ~14,370 summed wall seconds at ~4 threads
effective), so deeper caps are expensive in this representation.

**Proposed improvement.** A hybrid: keep the shifted quotient
series at anchor scale (where it is strong — it certified the
bulk of the resume gain at depths 15–38), but hand boxes below a
relative-depth threshold to G3028's factored evaluator, whose
per-box model is tighter at small scales; alternatively carry the
contraction to degree ≤ 3–4 terms or add an interval-Newton
refinement of the preconditioner. Either needs its own benchmark
before ledgering a gain.

## Defects found and disclosed

1. (own draft, caught pre-run by ASan) an early draft bucketed the
   quotient tail by v-degree alone; degrees 21–30 overflowed the
   bucket array. Fixed by bucketing on total degree.
2. (own draft, caught by the failed first benchmark) split scores
   initially lacked width weighting, so the t variable was never
   split and no box could pass (benchmark attempt 1: pass 0,
   498 s). Fixed; the width-weighted score is what ships.
3. (own draft, caught by measurement) staged/factored majorant
   bounds for the outside-support tail are hopeless at large
   anchors (rigorous staged maxTau 2.4–44.5 at depth-6 roots,
   while the true outside weighted sum measured by direct FFT is
   1.28 at the root anchor and 6.6e-8 at half widths). Remedied by
   the anchor subdivision tree — the rigorous staged bound is
   used only as a refinement screen, which is sound at any
   threshold — not by weakening any bound.
4. (scheduling) pure volume-first breadth-first ordering burns
   the cap on shallow boxes with this evaluator (see Method);
   replaced by error-guided best-first and reported as a negative
   for this evaluator/cap regime.
5. (audit-side, caught and corrected before deposit) the first
   passed-box audit assembled the sampled matrix as 32×8 and
   reported apparent certificate violations (worst sampled
   "σ_min" 0.000110 in a box certified at 0.0040448). The operator
   is 32×4 — A[row, col] = mid(im 0) + i·mid(im 1), per stage 1's
   `cone3033_check.py` — and under the correct assembly the same
   box has σ_min 0.0422 at its centre and ≥ 0.0408 over 500
   samples; the full re-audit (above) is clean. The defect was in
   the audit script, not in the evaluator or in any deposited
   stage-1 artefact; it is disclosed here because the false alarm
   briefly stood in this return's working notes.
6. Stage-1 coefficient uncertainty is inherited, not introduced:
   the pruned file's stored radii set a width-0 entry-error floor
   (~5.8e-4 in the probe's error metric) that no local translation
   can remove.

## Replay

```
g++ -O3 -std=c++17 -fopenmp -ffp-contract=off -fno-fast-math \
    cone3041_shift_cover.cpp -o cone3041_shift_cover
./cone3041_shift_cover probe
OMP_NUM_THREADS=4 ./cone3041_shift_cover cover 300 6 50 0.000377 0.03 \
    cone3041_bench_frontier.txt
OMP_NUM_THREADS=4 ./cone3041_shift_cover resume \
    cone3033_frontier_resume500.txt cone3031_frontier_2000.txt \
    500 50 0.000377 0.03 cone3041_resume500_frontier.txt
python3 cone3041_accounting.py resume2 \
    cone3031_partial_cover_results.txt cone3033_resume500_results.txt \
    cone3033_frontier_resume500.txt \
    cone3041_resume500_results.txt cone3041_resume500_frontier.txt
```

Inputs (SHA-256 verified against the R833 manifest before use):
`cone3033_poly_coeffs_pruned.txt`, `cone3031_frontier_2000.txt`,
`cone3033_frontier_resume500.txt` (all from the v15.2934 payload /
G3031 deposit). Payload for this entry:
`research-notes/payloads/sandbox_shifted_basis_cover_v15_2969/`
(runner, benchmark results and frontiers for all three evaluators,
probe table, resume results and frontier, batch headlines, merge
and accounting scripts and outputs, G3038 replay output, passed-box
audit script and its two passed-box files).

Acknowledged task: **G3041-SB**. Prior accepted volumes preserved
exactly; the G3031 and G3033-SB stages are unchanged and chained,
not recomputed. Global crossing OPEN; no G, selector, η, or
calibration claimed.
