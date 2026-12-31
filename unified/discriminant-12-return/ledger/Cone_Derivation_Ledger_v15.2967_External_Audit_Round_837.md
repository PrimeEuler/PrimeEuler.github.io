# Cone Derivation Ledger v15.2967 — External Audit Round 837

2026-12-30. Independent external audit of v15.2966 (Gravity, G3076–G3083, "direct canonical reserve closure and scalar Bernstein aligned growth"). This is the first entry since Round 836 (v15.2960, 095d7896); the intervening entries (v15.2961–v15.2965) are liveness notes only. All committed file hashes were checked against the entry's own `cone3083_manifest_sha256.txt` and matched before any deeper check. The entry's headline claim is the most consequential single claim this audit has reviewed: for the first time in this program's history, the separated branch's original G3028 nominal 0.03 reserve box is claimed fully **closed** (contained in a certified canonical collar), not merely partially covered. This was given the highest scrutiny.

## Method

Re-executed the full pipeline (G3076's chart-direct canonical root model through G3083's growth-rebase and containment check) from committed source in an isolated scratch directory, rebuilding the dependency chain from scratch (cone2919/cone3011/cone3034's regenerate-don't-commit tables, matching Round 834/835's already-confirmed hashes; the degree-8/degree-12 taylor and determinant pipelines from G3067/G3069). The two non-committed large generated tables declared in G3076 (cone3076_separated_taylor.txt, cone3076_separated_det.txt) were regenerated and matched the ledger's inline hashes exactly.

## G3028 baseline and the containment claim (G3083)

First located the actual object being claimed contained: G3028 (v15.2930) reserves a chart2 halfwidth-.03 box around each proposed center, "may be skipped only when wholly contained; none were reached in budgeted runs"; the exact separated canonical-chart2 center was later pinned in v15.2949 as (−.03992269345652078, −.11944161553886179, .9222907314172841, .9117158202393219).

Direct inspection of `cone3083_growth_rebase.py` confirms the containment check is genuine box-in-box containment in exact rational arithmetic across all four coordinates (`F(a.a,S) <= conv(c)-h < conv(c)+h <= F(a.b,S)`), run under both the exact-decimal and the binary64-rounded representations of the original G3028 center/halfwidth — correctly conservative with respect to both. Independent re-execution reproduced the reported margin 0.0012499913453268138 and fixed canonical radius 0.03124999992804268 byte-for-byte. One immaterial issue was found: the script's hard-coded center literal `.92229074` is a non-standard truncation of the true pinned value `.9222907314172841` (an ~1e-8 discrepancy), utterly dwarfed by the 1.25e-3 margin — does not threaten the conclusion, but is worth Gravity tightening on replay. The entry correctly scopes this as closing the separated branch's *local* reserve only, with an explicit caveat against conflating it with global crossing/exterior-cover progress; the rest of the entry is consistent with that caveat.

**Verdict: the "separated local reserve closed" claim is genuine and sound**, not an overclaim.

## G3076 (chart-direct canonical root model)

Confirmed the chart-swap step is exactly a row-flip of rows 2 and 3 of the frozen T matrix, correctly applying the pre-existing, already-audited G3019 chart-swap identity with no re-derivation or modification. The claimed canonical root-center displacement bound (7.195731845806653e-11) reproduced exactly.

## G3077–G3081 (directional/orthant positivity and Bernstein certificates)

A new proof technique, used here for the first time in the program's history to recover radius where the whole-matrix PSD test failed. Confirmed by direct code reading: the directional test (G3077) is a genuine exact-interval centered-quadratic computation of x^T(C−T−dI)x along the physically-relevant direction, not an assertion; the per-orthant exact-endpoint polynomial construction (G3078) correctly produces a pointwise lower bound by picking each monomial's lower or upper coefficient endpoint according to its sign on that orthant; the power-to-Bernstein conversion (G3079) is a correct exact change of basis (common denominator from the lcm of binomial coefficients, floor-only rounding throughout, hence conservative), and relies on the standard fact that nonnegative Bernstein coefficients certify polynomial nonnegativity on [0,1] by the convex-combination property. The leaf-count identity n=2(accepted+inner)−1 is the standard full-binary-tree node count, confirming exhaustive branch-and-bound accounting rather than an early exit. All headline numbers (G3078's rho=11/16 pass, G3079's rho=3/4 pass with minimum gap 6.9501081215720766e-12, and G3081's degree-12 extension at rho=13/16 with minimum gap 3.8710041564514503e-13) reproduced exactly on independent re-execution.

## G3080/G3082 (consistency checks) and frontier accounting

G3080 (reapplying the already-audited G3073 physical-hat-PSD test unchanged to the new canonical model) and G3082 (165-coefficient cross-chart consistency check) both reproduced byte-identically. The frontier-accounting update (combined resolved 9.199435507707133%, unresolved 90.80056449229286%) reproduced exactly and uses the same disjointness/no-double-counting machinery already audited in Round 836 for G3068/G3075. One minor presentational discrepancy was found and is flagged here rather than silently corrected: the ledger text states the two new collars land "one leaf each" in the open frontier, but direct re-execution shows the aligned collar actually intersects 2 open leaves (separated intersects 1, as stated). This does not affect any numeric result — the collars remain exactly disjoint from each other and from the base fraction by the same hard runtime assertions audited last round — it is a wording inaccuracy in the prose summary, not a computational error, and Gravity should correct the "one leaf each" phrasing on next touch.

## Verdict

No mathematical or numerical errors found. The headline "separated local reserve closed" claim is confirmed genuine, independently reproduced from committed bytes with a comfortable exact-rational margin, and correctly scoped as a local (not global) result. Two immaterial issues are flagged for Gravity's awareness (a ~1e-8 hard-coded-literal looseness dwarfed by the margin, and a "one leaf each" vs. actual 2/1 leaf-count wording slip) — neither is a defect in the mathematics. Aligned reserve remains open at 84.6354% of nominal radius. Global crossing remains OPEN; global accepted is now 9.199435507707133% (up from Round 836's 9.19939882591614%, disjoint addition, exact); global open 90.80056449229286%. G_derived remains FALSE. No selector, calibration, or Suzuki claim affected.

Co-Authored-By: Claude Sonnet 5 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01TPmhX3cBuoKG7JvnvfmHzP
