# Cone Derivation Ledger v15.1995 — Sandbox AM/GM lattice probe: spectrum / Gram–Schmidt defect vs LLL reduction quality and smoothing — FALSE as posed; three identity-grade byproducts

**Date:** 2026-12-03 (EST)
**Track:** Sandbox — AM/GM exploration, first of three companion deposits (this lattice probe; the AM/GM tilt probe; the K4 tilt test), executed test-first in the sandbox on 2026-12-02 and ledgered on the user's call of 2026-12-03 under the ledger-everything policy. Listing is disclosure, not endorsement.
**Parent:** no Suzuki-line parent. Method context: the ledger's AM/GM anatomy of v14.620 / v14.621 (Sandbox), read here at lattice dimension 16–256 instead of on the cone.
**Status:** FALSE as posed — the pre-reduction AM/GM defect does not predict LLL reduction quality or smoothing behaviour at instance level, in either family tested. Three IDENTITY-grade byproducts and one ANALOGY-grade co-movement are recorded below. No RH, Suzuki, or full-K claim is made by this entry; the ensembles are generic PQC-flavoured lattices, not the ledger's cone construction. Independent audit requested.

## Question and framing

The user's hunch (2026-12-02, from the NSA post-quantum migration thread): lattice-based cryptography lives at 256+ dimensions, the project's AM/GM machinery is dimension-agnostic, so does the AM/GM spectrum defect of a lattice basis — the cone project's defect read at crypto dimensions — track (a) the quality of lattice reduction (the root-Hermite factor achieved by LLL) and (b) smoothing behaviour (via the dual lattice)? Per the standing test-first rule this was run in the sandbox before any ledgering; the verdict below is the reason it is filed as a negative with byproducts, not as a positive bridge.

## Setup and definitions

Convention: basis = rows of B; Gram G = BBᵀ; eigenvalues λ₁..λₙ of G; det(L) = √(det G). All defects are scale-invariant.

- **D_spec** = log(mean λ) − mean(log λ) ≥ 0.
- **D_gs**: the same functional of the squared Gram–Schmidt lengths gᵢ = ‖bᵢ*‖².
- **D\*_spec**: D_spec of the tied dual basis (Gram G⁻¹, spectrum {1/λᵢ}).
- **rhf** = ‖b₁‖ / det(L)^{1/n} after LLL.
- **Smoothing proxy** η = √(ln(2n/ε)/π) / λ̂₁(L\*), ε = 2⁻⁴⁰, where λ̂₁(L\*) is the shortest vector of an LLL-reduced dual basis — an upper-bound-style estimate of λ₁(L\*), not exact SVP.

Reduction: fpylll 0.6.4 (`LLL.reduction`, δ = 0.99). Families: Gaussian integer bases (σ = 10) and q-ary / ML-KEM-type lattices (q = 3329; A uniform in Z_q^{k×k}, basis rows B = [[qI_k, 0], [−A, I_k]], dim n = 2k, det = q^k — the plain-Z analogue of the ML-KEM primal q-ary lattice; the real thing is a module lattice over the cyclotomic ring, same q, same shape). 52 instances total (26 per family), n = 16…256, both families reaching n = 256. Correlations are within-cell z-scored (cells = family × n) pooled Pearson / Spearman.

Numerical incident, reported plainly: the first driver run formed the Gram and used `eigvalsh(BBᵀ)`; at q-ary n = 256 the small eigenvalues were destroyed (eigen-logdet 703.24 vs true 1038.13) and the driver's semantic check halted the run before any bad number was consumed. Fix: spectrum from the SVD of B itself (λᵢ = σᵢ²), after which the check passes at 3e-9. All numbers below are from the fixed run.

## Controls and toolchain validation

- Measurement duck tests: orthogonal basis gives D_spec = D_gs = D\* = 0 exactly; imposed ladder spectra (r = 1.05…1.50, n = 16/64) recovered to ≤ 2.2e-16.
- fpylll cross-validated three ways: exact rational LLL (δ = 3/4, Fractions, independent implementation) vs fpylll (δ = 0.99) at n = 16 — ‖b₁‖ identical to all printed digits on both seeds; exact rational Gram–Schmidt check of fpylll outputs: zero size-reduction and zero Lovász violations.

## Results

**Gaussian family.** D_spec(pre) concentrates: mean 1.0436 ± 0.1392 (n = 16) → 1.0262 → 1.0620 → 1.0345 → **1.0081 ± 0.0075 (n = 256)**, while rhf grows 1.0537 → 1.4624. There is progressively less instance information in the defect exactly as n grows toward crypto sizes.

**Marchenko–Pastur duck test (identity-grade).** For square Gaussian X, D_spec(XXᵀ) is the MP functional log E[x] − E[log x] with E[x] = 1. Two independent quadratures agree to machine precision and give **E[log x] = −1 exactly, hence D_MP = 1.0000000000**. The measured Gaussian means converge to this constant from above, within 1% at n = 256. The AM/GM defect of a random basis is a law of the ensemble, not a property of the instance.

**q-ary family — two exact identities.**

1. **D_gs(pre) is a construction constant.** The GS profile of the embedding is deterministically {q² (×k), 1 (×k)}, hence for every A, **D_gs = log((q + q⁻¹)/2) = 7.4172801472495…**, matching all 26 measured instances to ≤ 1e-15. The GS defect of the standard embedding contains exactly zero information about A.
2. **Spectral pairing λ ↔ q²/λ.** The Gram spectrum is invariant under λ ↦ q²/λ (pairing deviation ≤ 4e-12 at n = 16/64/128, float-SVD precision), which forces **D\*_spec = D_spec exactly** on every q-ary instance. For this family the "dual defect" is not an independent statistic at all.

**Correlations (the direct test).** Pre-reduction defect → rhf: D_spec +0.06 / +0.04, D_gs −0.07 / −0.07 (all 52 instances; per-family cuts likewise |ρ| ≤ 0.14) — nothing, in every cut. Post-reduction defect ↔ rhf co-moves weakly (+0.31 / +0.27 pooled; +0.41 / +0.45 q-ary) — both quantities are read off the same reduced profile, so this is co-symptom, not prediction: ANALOGY grade. Dual side: D\*_spec tracks log η only weakly (−0.26…−0.44) and is not the best statistic for it (Gaussian primal D_spec(pre) −0.66, D_gs(post) −0.76 track it better, with the caveat that the Gaussian η estimator is itself coupled to primal conditioning).

## Verdict

- **Hunch as posed (AM/GM defect of a basis predicts reduction quality / smoothing): FALSE** at instance level, both families, all dimensions 16–256. The mechanism is structural: the defect concentrates to a family constant (Gaussian → MP value 1; q-ary GS → construction constant log((q+q⁻¹)/2)) precisely where a per-instance signal would need to live. A statistic that is the same for every instance cannot rank instances.
- **IDENTITY (byproducts):** (i) D_MP = 1 for square Gaussian Grams, E_MP[log x] = −1, by two quadratures to machine precision and numerically to 1% at n = 256; (ii) D_gs ≡ log((q+q⁻¹)/2) for the standard q-ary embedding, exact on 26/26 instances; (iii) q-ary Gram spectral pairing λ ↔ q²/λ, hence D\*_spec = D_spec, exact on 26/26.
- **ANALOGY:** post-reduction defects co-move with rhf (ρ ≈ 0.3–0.45, q-ary); dual-defect ↔ η anti-correlation is weak and dominated by primal statistics in the Gaussian family.

## Scope and honest limits

LLL only (δ = 0.99) — no BKZ, so "reduction quality" means LLL quality. η is a reduction-based proxy whose quality degrades with n: at q-ary n = 256 it saturates — rhf pins at √q for all seeds (‖b₁‖ = q, the trivial vector) and η pins at 3.2880 because the reduced dual basis found nothing shorter than the trivial dual vectors; that row measures LLL's dual weakness, not the lattice's true smoothing parameter. Gaussian bases are σ = 10 rounded integers; q-ary A is a plain Z_q^{k×k} matrix, not a module lattice over the ML-KEM ring. Exact rational arithmetic was used for validation at n = 16 and for reducedness checks; production numbers are float64 (SVD-based spectrum).

## Reproducibility and boundary

Artifacts are deposited additively under `unified/discriminant-12-return/artifacts/`; no existing artifact was overwritten.

- `sandbox_amgm_lattice_probe_lib.py` — SHA-256 `30f14879e248708b6298723b4e45bb39dcfed8cc6c2b255095286eabce9627e1`
- `sandbox_amgm_lattice_probe_run.py` — SHA-256 `96adac6ae771c6db38c2057f2f81b3449ec52f25fda6c93522ad16c78359b863`
- `sandbox_amgm_lattice_probe_results.json` — SHA-256 `e130f902d090069d2f7ede42cbaaabcbcf2290cb169002885c628de9bbdbd403`
- `sandbox_amgm_lattice_probe_analysis.py` — SHA-256 `173f8c3e30b08fbf9c9d03a212c4ea48ccbecdea83b0267e1fc3d81cc78d5359`
- `sandbox_amgm_lattice_probe_analysis.json` — SHA-256 `a80ba9c968ff335c580d2af9088a70ebfe7eba36d425355fc7a465ebe2d2b83f`
- manifest `sandbox_amgm_lattice_probe.sha256` — SHA-256 `75226857a95bda6f5c9baf7f7d856e74bbb13b66287126c4f9ae2eb818aa0af8`

This entry concerns generic Gaussian and q-ary lattice ensembles only. It makes no claim about the ledger's cone construction, no Suzuki/R4 claim, and no RH claim. The two companion deposits in this sequence take up the follow-up questions the user posed from this result: whether cutting-plane tilts restore the signal this probe found absent (the AM/GM tilt probe), and whether the project's own K4 3+1 AM/GM object handles tilt (the K4 tilt test). Independent audit / replay of the deposited producer and results is requested.

## Deposit note

Run in the sandbox on 2026-12-02 (run record `20261202-amgm-lattice-probe`); ledgered on 2026-12-03 on the user's call under the ledger-everything policy. Immediately before publication, live HEAD was re-checked: maximum numbered ledger version v15.1994 (Sandbox Suzuki R4 anchor arc 4009 certification), HEAD commit `89f2da26e6e456c1e8f5d3b7c0aa008db68d3232`; v15.1995 was next-free and all v15.1995 target paths were absent. The two companion deposits follow in sequence.
