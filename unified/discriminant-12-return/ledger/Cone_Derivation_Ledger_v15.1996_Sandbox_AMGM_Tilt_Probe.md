# Cone Derivation Ledger v15.1996 — Sandbox AM/GM tilt probe: the defect over cutting-plane tilts — FALSE for variance and lattice-geometric selection; LAW for spectral truncation

**Date:** 2026-12-03 (EST)
**Track:** Sandbox — AM/GM exploration, second of three companion deposits (the AM/GM lattice probe v15.1995; this tilt probe; the K4 tilt test), executed test-first in the sandbox on 2026-12-02 and ledgered on the user's call of 2026-12-03 under the ledger-everything policy. Listing is disclosure, not endorsement.
**Parent:** v15.1995 (Sandbox AM/GM lattice probe), whose FALSE verdict this probe follows up. Method context: v14.620 / v14.621 (Sandbox AM/GM anatomy).
**Status:** the n = 2 tilt picture is exact and modular (duck test PASS with exact values); in high dimensions the tilt landscape is spectral, not geometric — Verdict A FALSE, Verdict B FALSE for lattice directions and LAW for spectral directions, Verdict C FALSE. No RH, Suzuki, or full-K claim is made; the ensembles are generic PQC-flavoured lattices, not the ledger's cone construction. Independent audit requested.

## Question and framing

The lattice probe (v15.1995) showed the un-tilted AM/GM defect concentrates to a family constant and does not predict LLL quality. The user's follow-up: add cutting-plane tilts to the machinery — does the defect regain per-instance structure over tilts, and are its minimizing tilts special (a selector question)? At n = 2 the rhyme is suggestive: a lattice plus a tilt is an elliptic curve, the tilt is the modular parameter τ, and distinguished tilts (CM points) carry extra structure. This probe tests whether any of that survives in high dimensions.

## Definition and computation path

For a basis B (n×n, rows = basis vectors) and a unit vector u ∈ Rⁿ, the tilted projection is the lattice spanned by {(I − uuᵀ)bᵢ}; its Gram is B(I − uuᵀ)Bᵀ, with exactly one zero eigenvalue (generically); D(u) = log(AM) − mean(log) over the n−1 nonzero eigenvalues. "D(un-tilted)" is the full n-eigenvalue defect of v15.1995. Spectra are computed by SVD, never from a formed Gram (the n = 256 lesson of v15.1995); stage checks gated: SVD path vs direct Gram path max diff 1.5e-14; truncation identities at principal directions exact (0.0); the product identity below at log-error 4.7e-12.

Two scope facts established before the experiments (both matter):

1. **D(u) is a basis statistic, not a lattice invariant.** The product of the nonzero eigenvalues is not basis-invariant; the correct identity (gate-verified) is ∏ λᵢ = det(B)² · uᵀ(BᵀB)⁻¹u (matrix determinant lemma). Between the raw and LLL-reduced bases of the same lattice, max |ΔD(u)| = 0.123 (n = 32 check). Every number below uses each family's canonical construction basis (Gaussian σ = 10; q-ary q = 3329 embedding).
2. **A projected lattice exists only at rational tilts.** The Z-span of {Pbᵢ} is a discrete (n−1)-lattice iff B⁻¹u is a rational direction. For Haar-generic u — and, in every instance tested, for u\* = argmin D, the principal directions, and the median random tilt — the span is dense in u⊥: no projected lattice, no shortest vector, projected quality ρ(u) undefined. This is the structural backdrop of Experiment 4.

## Experiment 1 — n = 2 duck test (hard gates: PASS)

D(τ) from the Gauss-reduced basis of Z + Zτ, τ in the modular fundamental domain:

- D(i) (square lattice) = 0.0 exactly.
- D(e^{iπ/3}) (hexagonal) = 0.14384103622589042 = ½·log(4/3) to all printed digits.
- SL(2, Z) invariance: max deviation 3.3e-16 over 5 shapes × 7 matrices.
- Fundamental-domain grid (1293 points): D ∈ [0, 0.405465], minimum at τ = i.
- On the imaginary axis D(iy) = log((y + y⁻¹)/2) identically (reduced Gram eigenvalues y, y⁻¹), confirmed at y = 1.5, 2, 3, 5, 8.

At n = 2 the tilt is the lattice shape and the defect is a genuine modular object: invariant, with its unique minimum at the square lattice. Everything below is about whether any of that survives in high dimensions. It does not — what survives is a spectral truncation law (Experiment 3), not lattice geometry.

## Experiment 2 — tilt sweeps. Question A: does tilting restore variance?

26 instances (Gaussian + q-ary; n ∈ {16, 32, 64} × 4 seeds at K = 256 Haar tilts; n = 128 seed 0 at K = 128), compared against v15.1995's cross-instance sd of the un-tilted D_spec at the same n. The within-instance tilt sd is smaller than the cross-instance un-tilted sd in 25 of 26 instances (ratios 0.23–0.85 across (family, n); Gaussian n = 64: 0.0137 vs 0.0353; q-ary n = 64: 0.0188 vs 0.0220; the single exception is the one q-ary n = 128 instance, ratio 1.18). Both sds shrink with n at comparable rates, and the tilt mean is systematically below the un-tilted defect (dropping one dimension lowers D for every instance).

**Verdict A: FALSE.** Tilting does not restore per-instance structure that the un-tilted defect lacks. D(u) over Haar tilts is a smooth, concentrating, family-level function — the same disease as v15.1995, one dimension down.

## Experiment 3 — structured tilts and argmin alignment. Question B

Structured directions per instance: b₁ (LLL shortest vector), dual (shortest reduced-dual vector), top/bot (extremal Gram singular directions V₁, Vₙ), coordinate axes.

**Principal directions are extreme — by an identity.** At a principal direction the tilted spectrum is exactly the truncated spectrum (gate-verified to 0.0): D(Vⱼ) = defect of {sᵢ²} for i ≠ j. Measured: bot (drop the smallest singular value) sits at percentile 0–7 of the random-tilt landscape in 24/26 instances — essentially always the minimum direction; top (drop the largest) is near-worst for Gaussian (percentile 82–100) and flips for q-ary (percentile 100 at n = 16, 0 at n ≥ 32 — recorded as measured; at n ≥ 32 the q-ary top direction is q-block-dominated and dropping the q²-scale eigenvalue collapses the spread). b₁ / dual percentiles are unremarkable, with no consistent extremality.

**Argmin alignment** (|cos(u\*, target)|, z against an internal null of 32 non-argmin tilts from the same sweep; 26 instances): b₁ z = −0.12 (beats null max 1/26); dual z = +0.44 (1/26); top z = +1.76; bot z = +1.88.

**Verdict B: FALSE for lattice directions; LAW for spectral directions.** The minimizing tilt shows no alignment with the shortest primal vector or the shortest dual vector — chance on both nulls; there is no CM-point-style selected tilt. What u\* does select is the extremal singular directions of the Gram, forced by the gate-verified identity above: the defect at a principal direction equals the defect of the truncated spectrum. The "selector", where it exists, is spectral — it drops the eigenvalue whose removal most reduces the AM/GM spread — not lattice-geometric.

## Experiment 4 — projected quality. Question C

ρ(u) (shortest vector of the projected lattice over det(Λ_u)^{1/(n−1)}, fpylll LLL on an exact projected basis) exists only at rational tilts; computed exactly at the two rational structured tilts (b₁ and dual), 8 instances (Gaussian + q-ary, n ∈ {16, 32}). Exactness chain: integer/rational arithmetic throughout; independent direct-basis anchor at the b₁ tilt agrees to ≤ 1.2e-14 in 6/8 instances (q-ary n = 32 anchors differ 3.8–5.0% — LLL basis-sensitivity at n = 32, recorded as a scope limit; headline values are the exact-route ones).

- D-vs-ρ concordance: 3/8 instances have the same tilt winning on both D and ρ — chance level. Sharpest counterexample: Gaussian n = 32 seed 0, where the dual tilt is the D-minimum of all 256 random tilts plus structured ones (percentile 0) yet its projection is the worse one (ρ 1.3950 vs 1.2537).
- At n = 16 the dual projections are nearly round (ρ = 1.003–1.107); at n = 32 this inverts for Gaussian and mixes for q-ary. No stable ordering.
- At u\* itself, ρ does not exist: bounded rationality certificates (common-denominator test, denominators ≤ 10⁶, lcm ≤ 10¹⁵) find no small rational relation for u\*, top, bot, or the median tilt in any of the 8 instances; a rounding surrogate's "det" drifts from ~10⁻⁸⁵ to ~10⁻³¹⁰ with the arbitrary scale — a pure artifact.

**Verdict C: FALSE, with a structural edge.** Minimizing D(u) does not select better projections: where ρ exists its ordering against D is chance (3/8), and at the actual argmin the projected lattice — hence ρ — is undefined, the span being dense. D(u) is orthogonal to projected quality.

## Experiment 5 — q-ary tilt symmetry

Families tested (n ∈ {32, 64}, 3 seeds each): tilts inside the q-block subspace, inside the identity-block subspace, mixtures at θ ∈ {30°, 45°, 60°}, and the n coordinate axes split by block. **No family is constant** (sds: q-block 0.024–0.077, id-block 0.011–0.022, mixtures 0.012–0.056, axes-within-block 0.002–0.012 — all ≫ 0): the λ ↔ q²/λ spectral pairing of v15.1995, which forced the un-tilted dual defect = primal defect exactly, does **not** force D(u) constant on any block-restricted tilt family. **Verdict (identity hope): FALSE.**

There is, however, sharp block structure (measured pattern, LAW-grade numbers, no closed form claimed): the q-block is a different regime. At n = 32, q-block mean D ≈ 9.44–9.53 (at or slightly above the un-tilted 9.22–9.30) vs id-block ≈ 8.94–9.02, mixtures at id-block level at every angle; at n = 64 the same split, compressed (9.93–10.01 vs 9.66–9.76). The coordinate axes split into two tight clusters by block, so the large axes sd is entirely a between-block effect. Tilting within the q-block barely moves the defect off its un-tilted value; tilting out of it drops D by ≈ 0.3–0.5 at n = 32 (≈ 0.25 at n = 64).

## Methods notes and honest scope limits

Largest n: sweeps n = 128 (one seed per family, K = 128); projected quality n = 32; q-ary blocks n = 64. ρ's numerator is the min row norm of the fpylll-LLL-reduced exact projected basis — an upper bound on λ₁(Λ_u), the same operational definition as v15.1995's root-Hermite factor. Rationality certificates are bounded statements ("no small rational relation"), not proofs of irrationality. A square-matrix assumption in v15.1995's `fpylll_reduce` silently truncated rectangular projected bases; it was found in this run and fixed in this run's local copy only — v15.1995's deposited files are untouched and its results are unaffected (its bases were square). Quality values were re-derived and cross-validated across independent exact routes to ≤ 2e-14.

## Bottom line

The n = 2 rhyme does not lift. In high dimensions D(u) concentrates over tilts just as the un-tilted defect concentrates over instances (A: FALSE); its minimizers select extremal spectral directions by an exact truncation identity, with chance-level alignment to the lattice's own shortest primal and dual vectors (B: FALSE for lattice directions, LAW for spectral ones); projected quality is undefined at the minimizer and uncorrelated with D where defined (C: FALSE); and the q-ary pairing forces no constancy on block tilts, though the q-block is a sharply separated regime (symmetry: FALSE; block structure measured). One sentence: **the tilt landscape is spectral, not geometric — its special directions are the Gram's eigenvectors, and its minimum does not pick out any lattice structure.**

## Reproducibility and boundary

Artifacts are deposited additively under `unified/discriminant-12-return/artifacts/`; no existing artifact was overwritten.

- `sandbox_amgm_tilt_probe_lib.py` — SHA-256 `02f2a1c336476292a2e2365d9267bdfaff8df9d054d467e5b7c9f995ae5cebaf`
- `sandbox_amgm_tilt_probe_amgm_lib.py` — SHA-256 `48ffb8d8e27efeaa3b0596be97ec497c319b04a6ea426295d2322bba63c9b416` (this run's local copy of the v15.1995 library, carrying the `fpylll_reduce` fix noted above)
- `sandbox_amgm_tilt_probe_run.py` — SHA-256 `b6476fb82e104247ba02b3ffd0a88cb2d31faed27bb66049e71a3153d9e285d9`
- `sandbox_amgm_tilt_probe_results.json` — SHA-256 `61551615f3a7f23f7375acdd02ed0d98358a883627fae0e49c4b740699d12628`
- `sandbox_amgm_tilt_probe_analyze.py` — SHA-256 `fec882c2d48ccb792c7749b24efc8031634e6b71cd90486aa46bbfa87282b774`
- `sandbox_amgm_tilt_probe_analysis.json` — SHA-256 `1d011a277208ad924e5fed9d7b0201ab97edd5234023e80b5111c4d1d6a947f5`
- `sandbox_amgm_tilt_probe_validate_routes.py` — SHA-256 `7237626bde798537d5d5aba364843705366d77ed79b51402334e059ddd94b270`
- manifest `sandbox_amgm_tilt_probe.sha256` — SHA-256 `71fe1aeb3187c0b832824c83414aa34f80b24135daa1cb03ea67d78feeb1d35e`

This entry concerns generic Gaussian and q-ary lattice ensembles only, with tilt defined as orthogonal projection of a basis. It makes no claim about the ledger's cone construction, no Suzuki/R4 claim, and no RH claim. The third deposit in this sequence, the K4 tilt test, tests the structurally different claim the user raised from this result — that the project's own K4 3+1 AM/GM object, whose tilt is an internal group action rather than a basis projection, handles tilt in its 3-section. Independent audit / replay of the deposited producer and results is requested.

## Deposit note

Run in the sandbox on 2026-12-02 (run record `20261202-amgm-tilt-probe`); ledgered on 2026-12-03 on the user's call under the ledger-everything policy, immediately following its parent v15.1995 in the same deposit sequence. Immediately before publication, live HEAD was re-checked: maximum numbered ledger version v15.1995 (this sequence's first deposit), HEAD commit `3045d81c5f2b00ca5107447aa361ee11c7d87374`; v15.1996 was next-free and all v15.1996 target paths were absent.
