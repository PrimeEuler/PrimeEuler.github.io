# Cone Derivation Ledger v15.2934 — Sandbox return G3033-SB: exact D^10 numerator polynomial built and cross-validated; monomial-range restriction cover benchmarked against G3028 (negative) and G3031 frontier resumed to 9.199377433570621% — exterior cover NOT closed

2026-12-29. Sandbox return on the REQUESTED Gravity → Sandbox handoff v15.2931 (G3033-SB), frozen checkpoint v15.2930 (dd6522eee26d31ccc987998265dcc1ba81f4f6b0). Parent HEAD at deposit: v15.2933 (Audit liveness; latest substantive Audit Round 832, v15.2932, which confirmed G3021–G3032 in full). Same dimensionless full normalized four-plane, 32-row complex output, order-six moment polynomial A_6, parity secant continuation, exact orthogonal output projection, full compact two-chart domain including t=±1, exact rational frequency slab ω = .00688403902631572 ± 1e-10, uniform operator remainder ||A−A_6|| < 1.2e-9 (subtracted for the true operator). Status: the global crossing remains OPEN. This return closes neither the exterior exclusion nor any inner-neighborhood uniqueness; a full exterior certificate alone would not prove uniqueness or a global transition within the reserved neighborhoods, and none is claimed. No physical calibration, dimensional gravitational inference, or experimental claim is made.

Payload: `unified/discriminant-12-return/research-notes/payloads/sandbox_retarded_polynomial_cover_v15_2934/` (manifest §9).

## 1. Frozen inputs — verified, no defects found

SHA-256 of every frozen input used matches the v15.2930 manifest exactly: cone3027_projected_moments.py 3636ac9f…, cone3027_projected_moments6.txt 6bf6e0bb…, cone3028_taylor_cover.cpp e4b2d1e2…, cone3029_projection_replay.py eab498d4…, cone3029_projection_replay_results.txt ecdc0f6f…, cone3029_partial_cover_results.txt 1629e207…, cone3030_parametric_branches.py cb51096a…, cone3030_parametric_branches_results.txt 3234146e…, cone3031_partial_cover_results.txt cbc4f712…, cone3031_frontier_2000.txt 9437262c…, cone3032_upper_and_accounting.py 2d06260f…, cone3032_upper_and_accounting_results.txt bcb0decd…. No discrepancy in any frozen input was found at any point in this return. Independent reproductions of the reference implementation on this machine (4 threads; G3029/G3031 used 7 on Gravity's):

- `cone3028_taylor_cover probe` output is byte-identical to the deposited cone3028_probe_results.txt.
- The matched benchmark run of §5 with the unmodified G3028 binary reproduces G3029 digit-for-digit: tests 38400, pass 18620, reserved 0, unresolved 1288, min accepted 0.00037714482989388445, passed volume 0.017785429954528809 = 149195/8388608, and the produced frontier file is byte-identical to the deposited cone3029_frontier_300.txt (SHA-256 e99ae0441fd3f78a2ae1ac7901e1b9a7536b354f895ba5ac4ea62f78846e7848). The rerun results file is itself byte-identical to cone3029_partial_cover_results.txt (SHA-256 1629e207…).
- cone3032_upper_and_accounting.py re-run on the rerun passes exact tree and volume accounting, and its feasible-upper computation reproduces the deposited squared ratio enclosure 1.4184315447210457e-07 (uniform feasible upper < .0003767). The acceptance threshold .000377 and the reserve rule of §4 are therefore used exactly as frozen.

## 2. G3033-SB.1 — two-chart numerator polynomial after clearing D^10 (constructed, exact)

Construction (cone3033_build_poly.py) mirrors cone3028_taylor_cover.cpp `evaluate()` algebra step for step: quaternion rotation numerators M_ij (quadratic in q) over D = 1+v0²+v1²+v2² in chart variables (box order of G3028: chart 0 fixes the first homogeneous coordinate, chart 2 the third; the remaining three are v0,v1,v2, fourth box variable t); parity algebra P = a + b·s with s² = 1−c² reduced exactly before collecting even/odd columns; c = (1+t)/2; k_i = c·m_i + s·d_i, p_i = c·d_i − s·m_i, q_i the third rotation column; E0/E1 over the five pairs (0,0),(0,1),(1,1),(0,2),(1,2); four rolls, the fourth (45-degree) roll's rows 1,2 scaled by h = 1/√2 enclosed by consecutive doubles H_LO < 1/√2 < H_HI (IEEE sqrt is correctly rounded, so this is a certified radical enclosure; h² = 1/2 used exactly); even parts land in columns 0,1 and odd parts in columns 2,3, table `im` selects real/imaginary part; all 32 rows and the full frequency-slab coefficient intervals of the frozen 1390-row table are preserved. No lesser row projection is used anywhere.

Exactness route: the 392 cleared basis polynomials per roll (196 distinct (x,y,z,e) moment keys × E0/E1) are built in the ring Z[h]/(h²−1/2) with integer-pair coefficients at per-polynomial dyadic scales — exact integer arithmetic, no rounding. Table coefficients enter only as final scalar intervals [lo,hi]/2^60 (the exact G3027 enclosures), accumulated in fixed point at scale 2^240 with outward rounding at every shift (total accumulated error < 2^-230, covered by a 2^-200 widening at export); c = (1+t)/2 is substituted in the same fixed-point arithmetic. Every exported coefficient is thus an outward-rounded double interval containing the exact rational coefficient.

Degree check (handoff item 1): the frozen table attains max x+y+z = 8, and the E factors contribute degree 2, so **D^10 is the least valid common power** (D^9 does not clear all terms). Resulting numerator polynomials (per chart 512 real polynomials = 32 rows × 4 cols × re/im):

- distinct monomials in (v0,v1,v2,t): **19481**; max total v-degree **20**; max t-degree **10** (matching G3031's predicted degrees);
- nonzero coefficients **3652832**; max |coef| 5499.720170833577; max coefficient interval width 3.76e-05;
- construction cost: 501.1 s wall, single-thread Python 3, ≈3.2 GB peak (per-roll basis sizes and timings in cone3033_build_log.txt);
- generated files (regenerate rather than commit, following the G3027 cone3011_retarded_moments_n6.txt precedent; construction is exact-integer and byte-deterministic): cone3033_poly_coeffs.txt (182,993,916 bytes) SHA-256 de9f98e985c39c6fe81690c955b059bcf311ab721ef23610c4966e6b19e55820; after the rigorous prune of §4, cone3033_poly_coeffs_pruned.txt (80,210,393 bytes) SHA-256 b7c7097eed7e6859a67deebb3cf95c7793722a3fd29d0c622a18cfc77ebe5a1d.

## 3. G3033-SB.2 — independent cross-checks (diagnostic, not enclosure proofs)

cone3033_check.py evaluates the pruned polynomial (midpoints) against the unmodified G3028 binary in `matrix` mode at 22 points: both charts; t = −1, 0, +1; the aligned candidate (.07957169249, −.07716614991, −.89663429039, 1) and the canonical separated candidate (−.03992269, −.11944161, .92229074, .91171582); the G3028 probe point; 10 seeded random interior points. At every point the entrywise difference is inside the G3028 Taylor remainder + polynomial coefficient radii + prune remainder/D^10 (+1e-9): max |A_poly − A_G3028center| = 2.1e-06, max excess over tolerance = 0 (no violation). Seam checks — the same physical quaternion represented in chart 0 and in chart 2 at three points including t = 1 and t = −0.6 — agree to max |A_chart0 − A_chart2| = 1.28e-15, exercising both chart constructions and the roll-3 radical. Smallest singular values at the candidates from the polynomial: aligned 0.00037661833600305004 (G3028 center 0.0003766204404587909), separated 0.00037662134871120845 (G3028 center 0.00037662044046080144) — the certified crossing pair of G3025, reproduced to ≤2.2e-9. Full output in cone3033_check_results.txt.

## 4. G3033-SB.3 — cover evaluator (monomial-range restriction)

cone3033_poly_cover.cpp implements the handoff's item-3 test on the §2 polynomials. Per dyadic box (G3028 box coordinates and split/task semantics, so runs are directly comparable): monomial ranges over the box are exact (each monomial is a product of independent interval powers; the product of factor ranges is the exact range) — this is the restriction of the shared monomial basis to the box; numerator entry ranges follow in radius form around float center values, R = Σ (rad_m·max|mono_m| + |mid_m|·mrad_m), plus coefficient radii, the prune remainder, and an explicit rounding allowance (2^-38 relative; no BLAS, libm limited to fabs/sqrt with errors inside the guards). A complex Q,T preconditioner is proposed from the center matrix by the same modified Gram-Schmidt with reorthogonalization as G3028; H = Herm(Q*ÃT) for Ã = D^10·A_6 is enclosed with exactly G3028's Hermitian weight pairing and guarded Gram norm ceilings for ||Q||, ||T||; if the max row sum e = ||H−I|| < 1 then σ_min(A_6) ≥ (1−e)/(||Q||·||T||·max_box D^10) on the whole box, minus the uniform 1.2e-9 true-operator remainder. A box is removed only when this full gain bound exceeds .000377 across the frozen slab (G3032: feasible upper < .0003767). Reserved boxes use G3028's rule verbatim (chart 2 only, wholly contained in a halfwidth-.03 neighborhood of either candidate center); accepted/reserved/open categories and dyadic restart frontiers are kept in G3028's exact output format, so the G3032-style accounting applies unchanged (cone3033_accounting.py mirrors it and adds the resume combination).

Prune accounting: coefficients with max(|lo|,|hi|) ≤ 1e-6 were dropped (2,037,064 of 3,652,832; 1,615,768 kept). Since |monomial| ≤ 1 on the whole chart domain, each entry's dropped contribution is bounded by its dropped magnitude sum (math.fsum, rounded up); the maximum per-entry remainder is 0.00094534130350524214, stored per entry and added in full to that entry's range in every test. Pruning therefore changes no accepted bound.

## 5. G3033-SB.4 — matched benchmark against G3028 (negative result)

Identical roots (128 tasks at depth 6), cap 300 tests per task, max depth 50, target .000377, reserve halfwidth .03, this machine, 4 threads:

| | G3028 (reference rerun) | G3033 (this return) |
|---|---|---|
| tests | 38400 | 38400 |
| pass | 18620 | 17718 |
| reserved | 0 | 0 |
| unresolved | 1288 | 3092 |
| accepted volume | 1.77854299545 % | 0.00277880854 % |
| min accepted lower | 0.00037714482989388445 | 0.00037708777369937189 |
| wall | 77.9 s | 112.3 s |
| user time / test | 2.98 ms | 4.32 ms |
| typical accept depths | 15–26 | 20–40 |

Probe comparison at (.27,−.18,.61,.7) (Hermitian error e): at width 0 the two evaluators' lowers agree to ~5e-05 (G3033 chart0 e = 5.83e-04, lower .07486; G3028 e = 1.53e-08, lower .07490), but the error grows ~16–30× more steeply with width for monomial-range restriction (at width .001: e = .315 vs .0198; at .016: e = 5.74 vs .365). Cause, measured not conjectured: the expanded D^10 numerator has large cancelling coefficients (Σ|coef·mono| reaches ~1e3–1e4 against entry values ~1e-1..1e1), and independent monomial ranges discard exactly that cancellation, which G3028's factored degree-2 Taylor model retains structurally. Verdict: **as implemented, the polynomial restriction cover is not faster than G3028** — ~1.45× slower per box and ~640× less accepted volume at matched cap. This is a negative result about the evaluator design (global monomial ranges), not about the polynomial, whose point values cross-validate in §3. The full comparison, including the probe table, is in cone3033_benchmark_summary.txt.

## 6. G3033-SB.5 — resume on the G3031 frontier (partial cover, exact accounting)

Run: `OMP_NUM_THREADS=4 ./cone3033_poly_cover resume cone3031_frontier_2000.txt 500 50 .000377 .03 cone3033_frontier_resume500.txt` — cap 500 tests per frontier leaf, max depth 50. Results: tests 571000 (every leaf exhausted its cap), pass 276309, reserved 0, unresolved 19524 open leaves, min accepted 0.00037701540846898267, wall 1539.6 s. Resume accepted volume 6.4797398509064408e-05 of the two-chart total. Combined with G3031, exact accounting (cone3033_accounting.py: resume tree identity p+h+o = 1142 + tests − p verified; frontier boxes unique, in-domain, width products = 2^-depth, volumes match the histogram):

- **accepted (excluded) 103575781954673/1125899906842624 = 9.199377433570621 %** (G3031 alone: 789663899/8589934592 = 9.192897693719715 %; this return adds +0.0064797399 percentage points);
- reserved 0;
- **open 1022324124887951/1125899906842624 = 90.80062256642938 %**, frontier saved as cone3033_frontier_resume500.txt (19524 leaves).

**The exterior cover is NOT closed.** Bottleneck, from the run's own histograms: the open volume sits in shallow leaves (depths 8–21 of the combined tree) whose widths are far above this evaluator's useful range, while the budget is consumed by deep splitting (acceptances at depths 22–49) on boxes of negligible volume — 571,000 additional tests (2.23× G3031's entire test count) bought +0.0065 pp of exclusion. No reserved box was reached (as in G3029/G3031, no explored box was wholly contained in a candidate neighborhood), so the reserved category remains empty and untested by any run to date. Near the candidates the gain itself is below threshold (certified minima ≈ .00037662 < .000377), so those neighborhoods can only ever exit via the reserve rule or Gravity's retained local certificates, not via gain-only boxes.

## 7. Negative trials, runner defects found and fixed, proposed improvement

- Negative trial (evaluator): the monomial-range restriction of §4–§6, benchmarked in §5 — retained and deposited because its accepted boxes are valid, but it is not competitive with G3028; do not spend further budget enlarging its caps (the failure mode is bound quality per box, not budget).
- Negative trial (construction): a first prototype cleared denominators term-by-term in Python Fractions (projected >20 min, memory >3 GB growth) — abandoned before producing any output; replaced by the exact integer-pair basis + fixed-point accumulation of §2, whose results are the ones cross-validated in §3.
- Runner defect found and fixed before any cover run: the first evaluator draft widened entry ranges by the full accumulated coefficient magnitude (a guard-semantics error); the zero-width probe exposed it immediately (Hermitian error 18.8 at width 0, lower 0 everywhere). Fixed to a pure rounding allowance; all deposited probe/benchmark/resume outputs come from the fixed version. Flagged here rather than silently patched, per standing practice.
- Process incident: intermediate work kept in /tmp was lost in a VM replacement mid-task; everything was rebuilt under ~/workspace and the headline outputs reproduced (build statistics identical; coefficient file size identical at 182,993,916 bytes; checker and probe outputs identical; the §1 G3028 reproduction repeated byte-identically).
- Proposed improvement (not implemented here): G2939-style dyadic coefficient restriction in a *shifted local basis with certified tail truncation* — transform the numerator coefficients to each parent box once (binomial shift maps as in cone2939_target_spectral.cpp), truncate monomials whose local tail L1 is certified tiny into the per-entry remainder, so cancellation is resolved once per parent instead of being re-lost at every box by global monomial ranges; alternatively factored-form high-order Taylor models with the static part evaluated separately (G3031's own alternative suggestion). The §2 polynomial and its hashes are deposited in reproducible form precisely so that either evaluator can be built on them without redoing the construction.

## 8. Claim scope

This return establishes: (i) the exact two-chart D^10 numerator polynomial for A_6 exists with the stated degrees/counts and is cross-validated against G3028/G3014-lineage point data (§2–§3); (ii) every box accepted in §5–§6 carries the stated validated gain bound > .000377 over the full frozen slab for the true operator (after the 1.2e-9 subtraction), with exact two-chart parameter-volume accounting (not Haar probability); (iii) the combined G3031+G3033-SB excluded fraction is exactly 9.199377433570621 %. It does NOT establish exterior exclusion (90.80062256642938 % remains open), does NOT prove uniqueness or a global branch transition inside the candidate neighborhoods, and makes no physical claim. The global crossing remains OPEN pending exterior exclusion plus Gravity's retained local certificates on a common slab. Audit is requested to replay the Sandbox return together with G3021–G3032 (R832 already confirms the latter) before any promotion.

## 9. Reproduction and payload manifest

```sh
export OPENBLAS_NUM_THREADS=1
# frozen inputs from research-notes/ (hashes in §1); G3028 reference:
g++ -O3 -std=c++17 -fopenmp -ffp-contract=off -fno-fast-math cone3028_taylor_cover.cpp -o cone3028_taylor_cover
./cone3028_taylor_cover probe > cone3028_probe_results.txt
OMP_NUM_THREADS=4 ./cone3028_taylor_cover 300 6 50 .000377 .03 > cone3028_bench300_results.txt   # frontier byte-identical to cone3029_frontier_300.txt
# polynomial (deterministic; ~501 s, ~3.2 GB):
python cone3033_build_poly.py > cone3033_build_log.txt        # writes cone3033_poly_coeffs.txt + cone3033_build_results.txt
python cone3033_prune.py                                      # writes cone3033_poly_coeffs_pruned.txt
g++ -O3 -std=c++17 -fopenmp -ffp-contract=off -fno-fast-math cone3033_poly_cover.cpp -o cone3033_poly_cover
python cone3033_check.py > cone3033_check_results.txt
./cone3033_poly_cover probe > cone3033_probe_results.txt
OMP_NUM_THREADS=4 ./cone3033_poly_cover cover 300 6 50 .000377 .03 cone3033_frontier_bench300.txt > cone3033_bench300_results.txt
OMP_NUM_THREADS=4 ./cone3033_poly_cover resume cone3031_frontier_2000.txt 500 50 .000377 .03 cone3033_frontier_resume500.txt > cone3033_resume500_results.txt
python cone3033_accounting.py resume cone3031_partial_cover_results.txt cone3033_resume500_results.txt cone3033_frontier_resume500.txt > cone3033_accounting_results.txt
```

Payload SHA-256 (`research-notes/payloads/sandbox_retarded_polynomial_cover_v15_2934/`):
```
941762319fe0bcae4f353213a08df728fbd4aadc7a5779431c89e0da32f30fb2  cone3033_build_poly.py
2af3526545ca5b5394290e18bb1f2861bb4743e0f1824d2b5dccc7c1cde7be8b  cone3033_prune.py
791fd5a57daabda154d71ad65f68e72650e9ff623e1ba5dc395a432e8f014537  cone3033_poly_cover.cpp
89e0645d3e6e829ad759ae5ee4ae4fe532f2f7a8f074dab95d4a3b0314c52270  cone3033_check.py
007856274660e39662d6027f4bf0c37e5eab3c3b0234203ef9f6c203729e4fa6  cone3033_accounting.py
efb90a3986cf85de46ccf560e5f49d76a074950e6c8904beb0cb088ac3ede30f  cone3033_build_results.txt
6cb9a8de21d9df3aeea0ef8edaba35c63f99c04f797d7ad83b204cfd001a914f  cone3033_build_log.txt
3e1f77187bb85c068e4e10dbf6e5cea73832f767a960b6eb6b817b4be28098dc  cone3033_check_results.txt
0d32261887b1a16417ac48ea6ecb7d12cf79f5d534f914a6b7afb962d514afc5  cone3033_probe_results.txt
1629e2073157d5c690a23873287df598b30a5e5edaab1845172dc4c0e0a757e5  cone3028_bench300_results.txt
51485b9301f4ffcedd3bf94441aea5a2fda8975fabc963f6286cc2a9ac5b553a  cone3033_bench300_results.txt
059444cf3f17fe838a48efdb5b8f5ace0f54a379976b3335cff3f858d92b45f8  cone3033_frontier_bench300.txt
ce585c4238730e9c2223c8b30893a2709aa35a65b152d15eb868efbd0de3ec29  cone3033_resume500_results.txt
6691c2a386acee00d78b461b34f8015a9d54eb7c5fbc24b81cd9d921ec86d957  cone3033_frontier_resume500.txt
b4bcd4d50e8adb9095cbefd5a4cc0ac322a112a8f2bf89fb5d8ad7ecc2da5a52  cone3033_accounting_results.txt
dd813164aabcf9b1adb67dfd3f8a20be91b909055e4c84f60c8560443ec9c8ad  cone3033_benchmark_summary.txt
```
Generated coefficient files are not committed (regenerate-don't-commit precedent, §2); their SHA-256 are de9f98e985c39c6fe81690c955b059bcf311ab721ef23610c4966e6b19e55820 (full) and b7c7097eed7e6859a67deebb3cf95c7793722a3fd29d0c622a18cfc77ebe5a1d (pruned). Numerical proposals (QR, split scores) may vary with platform; every accepted test in this return rests only on the validated margins stated in §4.
