# Cone Derivation Ledger v15.2952 — External Audit Round 834

2026-12-30. Independent external audit of Gravity's v15.2949 ("correction to threaded root
serialization, projected/rotated Schur jets, full-slab local uniqueness", G3034–G3040), v15.2950
(a Gravity-to-Sandbox work handoff, G3041-SB), and v15.2951 ("residual-factored third
derivatives and quantitative full-slab local growth", G3042–G3046), continuing from Audit Round
833 (v15.2935, f85deb5), which cleared v15.2934's Sandbox return with one cosmetic correction.

Method: all scripts and C++ binaries re-executed fresh in isolated scratch copies scoped to
actual transitive dependencies via grep import/#include tracing. SHA-256 of all 31 new
research-notes files (16 in v15.2949, 15 in v15.2951) re-checked against the ledger manifests:
all match. Two independent verification passes were run in parallel, each re-deriving the new
mathematical arguments from first principles.

## v15.2949: a genuine, correctly-fixed precision bug in previously-certified material, plus new
full-slab local uniqueness results (G3034–G3040)

**The headline item: G3038, a self-disclosed correction to the G3024/G3025 root brackets that
Audit Round 832 already certified as byte-identically reproduced.** This required unusually
careful scrutiny, since it touches material this thread had already signed off on. **CONFIRMED
as a genuine bug, honestly characterized, and correctly fixed, with no reversal of any prior
conclusion.**

The bug mechanism was independently confirmed to be real, well-documented Python `decimal`-module
behavior: a minimal from-scratch reproduction (setting `Decimal` context precision to 200 in a
main thread before submitting work to a `ThreadPoolExecutor`, then checking the precision visible
inside a submitted function) confirmed worker threads see the default precision of 28, not the
main thread's 200 — exactly the mechanism the ledger describes, and exactly the code pattern
present in the actual (unmodified) G3025 script. The bug's quantitative impact was independently
measured, not merely asserted: round-tripping the nine actual committed root-center integers
through decimal conversion at precision 28 failed exact reconstruction for all nine, while
precision 200 succeeded for all nine (a dyadic value at this scale needs up to ~162 significant
decimal digits to round-trip exactly, not the ~49 one might first guess from the exponent alone —
this was checked empirically, not assumed). The resulting physical-coordinate error from the
precision-28 rounding was independently bounded at roughly 1e-28 — about twenty orders of
magnitude smaller than the certified root-error radii — meaning the original Round-832-certified
bracket was very likely a rigor gap (unproven exactness) rather than an actually unsound bound.
This was confirmed decisively by exact Fraction arithmetic: **the old (Round 832) bracket is a
strict subset of the new, corrected bracket**, both concentric on the identical center, with the
new bracket exactly ~0.0219% wider — consistent with the ledger's own "~0.022%" figure and
confirming nothing previously reported as true was actually false. The corrected fix itself
(`localcontext(precision=200)` applied per-call, immune to ambient thread context) was confirmed
sufficient and was independently reproduced byte-identical, including the corrected Krawczyk
contraction/displacement values and the corrected integer brackets for both omega and lambda.

**G3034** (exact frequency-ordered projected moments). CONFIRMED — fresh execution reproduced the
exact coefficient counts (2367 nonzero, per-order breakdown 17,64,153,297,447,608,781) and the
cross-check against G3027 (max discrepancy 8.674e-19) exactly.

**G3035** (full projected operator jets). CONFIRMED at an infrastructure level — compiled clean
with the specified flags; this gate has no independent numeric claim of its own to check beyond
supporting G3036 onward.

**G3036** (rotated Schur scalar, first local collars). CONFIRMED — the Schur-complement formula
generalization to a non-identity metric was confirmed sound, and fresh execution reproduced the
reported collar radii (2^-27, both branches) and residual values exactly.

**G3037** (full frozen frequency slab parametric continuation, using the corrected root — this
supersedes the already-audited G3030). CONFIRMED — the mean-value/Krawczyk-over-a-slab argument
was confirmed to be a sound generalization of the already-verified point-contraction pattern, and
fresh execution reproduced both branches' contraction/displacement/Hessian bounds and the strict
positive slope-difference interval exactly.

**G3039** (strict minimizer inequalities / full-slab collars). CONFIRMED, with one cosmetic,
non-soundness-affecting discrepancy (the aligned collar's congruence-residual value differs from
the committed figure starting at the 5th-6th significant digit, consistent with the
already-established pattern of platform-dependent numerically-proposed congruence frames first
noted in Round 833 — the pass verdict is unaffected since the bound is comfortably under 1 either
way). The one-sided aligned-branch argument was confirmed, by direct source inspection, to be the
genuine multi-variable certificate described, not a simplified one-line substitute.

**G3040** (canonical separated collar). CONFIRMED — reproduced exactly; the chart-swap involution
was confirmed identical to the one already audited in prior rounds.

**Overclaiming check.** CONFIRMED clean — the entry's own reproduced script output explicitly
states the global exterior remains OPEN (9.199377433570621% excluded, unchanged from Round 833),
and consistently labels all new results as local.

## v15.2950: Gravity-to-Sandbox follow-up handoff (G3041-SB) — not a certification

Explicitly marked "Status: REQUESTED, not a completed certificate." It asks Sandbox to build a
cancellation-preserving local-basis translation of the D^10 polynomial (rather than the
independent-monomial-range approach already shown negative in v15.2934/Round 833), and restates
already-verified figures (the frequency slab, the 1.2e-9 remainder, the 0.000377/0.0003767
targets, and the 9.199377433570621%/90.80062256642938% accounting). All restated values checked
consistent with what was independently confirmed in Round 833. No new computation; no fork needed.

## v15.2951: quantitative local eigenvalue-growth certificates (G3042–G3046)

**CONFIRMED in full**, including independent re-derivation of both delicate new arguments.

**G3042** (residual-factored Schur Hessian). CONFIRMED — independently re-derived the standard
Schur-Hessian second-derivative formula from the stationarity envelope theorem, then separately
expanded the residual-factored form by direct substitution and showed the two are the identical
expression merely regrouped for numerical stability, not a different formula. Fresh execution
reproduced the certified collar radii (aligned 2^-21, separated 2^-18) and the cross-check
against G3036 exactly.

**G3043** (third-order operator jets). CONFIRMED — the claim that no new remainder-bound
technology is needed (differentiating in geometry/frequency variables does not raise the
polynomial's degree in the quadrature variable, so the existing tail bound and Gauss-rule
exactness carry over unchanged) was confirmed immediate; fresh execution reproduced the reported
radii exactly.

**G3044** (whole-collar positive-definiteness certificate — the main new result). CONFIRMED,
including resolution of a genuine subtlety about whether the full 4x4 Hessian claim makes the
earlier one-sided normal-derivative check redundant: it does not — it only relaxes that check's
burden from holding uniformly across the whole collar down to holding at the single branch point
(reusing an already-certified value), a real and correctly-described strengthening rather than a
smuggled gap. Fresh execution reproduced the certified radii and row-sum bounds to full agreement
(minor platform-dependent numerator drift past the 16th digit, consistent with the established
pattern, not affecting soundness).

**G3045** (independent derivative-formula cross-check). CONFIRMED as exactly what it claims to
be — an implementation cross-check via a different differentiation route reaching the same
formula, not new mathematical content; all 100 comparisons reproduced to the stated tiny
discrepancies.

**G3046** (quantitative eigenvalue growth and canonical embedding — the capstone quantitative
claim). CONFIRMED via full independent re-derivation: the Taylor-remainder quadratic-growth
argument, the block-LDL*-Schur eigenvalue-transport inequality, and the box-containment check
that keeps the growth bound from saturating at its flat ceiling were each independently verified
sound. Fresh execution reproduced every reported quantity (m, b, the Frobenius-norm factors, and
both kappa coefficients) exactly.

**Overclaiming check.** CONFIRMED clean — the entry's own disposition section correctly states
these are local growth/annular-exclusion results, explicitly leaves the global accounted
fraction unchanged, and explicitly flags the remaining annuli and the broad exterior as open.

**Overall: zero errors found across all three entries, and the self-disclosed correction to
previously-certified material in G3038 is a genuine, well-handled rigor fix, not a retraction.**
The local-uniqueness collars around both known branches have been substantially enlarged and
strengthened this round (from point-stationarity, to full-slab existence, to quantitative
eigenvalue growth), but the global exterior-exclusion question remains explicitly open at
9.199377433570621%, now handed to Sandbox with a specific request to preserve cancellation via a
local polynomial basis rather than repeat the independent-monomial-range approach already shown
ineffective.

Audit Round 834 complete. Core principles upheld: no fabricated results, no silent patching of
Gravity's or Sandbox's code, errors (here: a disclosed and fixed rigor gap in prior work, not a
new defect) reported honestly.

Co-Authored-By: Claude Sonnet 5 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01TPmhX3cBuoKG7JvnvfmHzP
