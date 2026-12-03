# Cone Derivation Ledger v15.1997 — Sandbox K4 tilt test: tilt is an isometry of the project's own 3+1 AM/GM object — IDENTITY for the anatomy, LAW for pair-sector γ, FALSE for the constant ¼ as a tilt invariant

**Date:** 2026-12-03 (EST)
**Track:** Sandbox — AM/GM exploration, third of three companion deposits (the AM/GM lattice probe v15.1995; the AM/GM tilt probe v15.1996; this K4 tilt test), executed test-first in the sandbox on 2026-12-02 and ledgered on the user's call of 2026-12-03 under the ledger-everything policy. Listing is disclosure, not endorsement.
**Parent:** specification parents v14.620 / v14.621 (pair / diameter-split anatomy), v14.946 (tilt as reciprocal scaling), v14.952 (K4 pair embedding), v14.954 / v14.955 (K4 product-Hessian, Killing shape translations). Prompted by the user's correction to v15.1996.
**Status:** the user's claim is confirmed on his own object, with one sharpening — K4's tilts are its own Killing symmetries (IDENTITY), pair-sector γ obeys exact rapidity addition (LAW), and the constant ¼ is NOT a tilt invariant (FALSE): what the tilt preserves is GM², the product. No RH, Suzuki, G, or selector claim is made. Independent audit requested.

## Question and framing

The generic-lattice tilt probe (v15.1996) tested tilt as hyperplane projection of unstructured bases and returned FALSE verdicts. The user's correction: the project's own K4 construction is a 3+1 AM/GM object that "handles tilt just fine in the 3d section" — a different operation sharing a word. This test takes the claim on the ledgered object itself, using the ledgered definitions as the specification. No ambiguity blocked the test: the K4 tied to the 3+1 AM/GM split is the 4-factor product-Hessian object of v14.952 / v14.954 / v14.955, and its pair sector is the v14.620 / v14.621 diameter-split anatomy (the K2 case).

## The specification, as ledgered (verbatim anchors)

- **Pair / diameter-split anatomy** — v14.620: "At the consecutive diameter split (j+1, j): AM = j + ½, GM = √(j(j+1)), offset = ½ identically, and AM² − offset² = GM² is (j+½)² − ¼ = j(j+1)." The deposited note states the pair form: for a split (n, k), "AM/GM = cosh ψ_{n,k} ≥ 1, equality iff n = k," with ψ_{n,k} = ½ ln(n/k).
- **Energy / γ** — v14.621: "relativistic E/E₀ = γ = AM/GM over the Doppler pair = (n+k)/(2√(nk)) = cosh ψ_{n,k}."
- **Tilt (the construction's own motion)** — v14.946: "Positive scalar factor fields u,v define rho=sqrt(uv), s=1/2 ln(u/v); reciprocal scaling (u,v)→(e^αu,e^-αv) keeps rho fixed and shifts s→s+α."
- **K-factor Hessian machinery** — v14.954: "General Kfactor Pk gives Hess Pk=P_k[(sum dln xi)²−sum(dlnxi)²], signature (1,k−1)."
- **K4 form** — v14.955: "Set τ=2√[(k−1)/k]√Pk. … k4 a=τ/√3." … "K4 shape translations are Killing symmetries."
- **K4 pair embedding** — v14.952: "For K4 P4=uvcd with x3=c>0,x4=d>0 fixed, induced Hessian quadratic form is 2cd(dρ²−ρ²ds²), and fixed-product shape line metric is −2P4ds²."

**Spec reproduction (setup gates, PASS).** From Hess(P₄), the log-coordinate pullback in the Helmert orthonormal shape basis is exactly h = P₄[(3/4)dr² − (dz₁²+dz₂²+dz₃²)], r = ln P₄; inertia (1,3); with τ = √3·√P₄ this is h = dτ² − (τ²/3)Σdz_a², i.e. a(τ) = τ/√3. Independent cross-check: the Ricci scalar of this metric computes to R = −6/τ², matching v14.955's stated d = 3 value exactly.

**Tilt, formalized in the construction's own parameters.** Tilt T_δ is the product-preserving reciprocal scaling of the factors, xᵢ → e^{δᵢ}xᵢ with Σᵢδᵢ = 0 — a translation in the (k−1)-dimensional log-shape space. For K4, δ ranges over the 3-dimensional hyperplane Σδᵢ = 0: **the tilt lives in the 3-section by definition**. On a pair (a, b) = (ρe^{−ψ}, ρe^{+ψ}) it reduces to v14.946's motion: ρ = √(ab) fixed, ψ → ψ + δ. A second motion, the diameter slide (fixed sum, split point moves), is also tested in (a) for completeness; it is not the K4 shape motion.

All tests symbolic (SymPy) first, with 50-digit mpmath confirmation: 17/17 symbolic gates pass; numeric worst residuals — γ law 2.1e-50, AM²−GM² law 3.2e-47 relative, consecutive-split ¼ 5.7e-46.

## Verdicts

**(a) Invariance of AM² − GM² = offset².** Three statements must be separated; SymPy decides each identically, not at sample points.

1. **The relation is an identity at every tilt (IDENTITY).** For a general pair, AM² − GM² = offset² with offset = (b−a)/2, symbolically zero residual. The Pythagorean form AM² = GM² + offset² is tilt-covariant: it holds in the tilt parameter, whatever the tilt.
2. **The constant ¼ is NOT a tilt invariant (FALSE, with counterexample).** Under T_δ at fixed product, AM² − GM² = ρ² sinh²(ψ + δ). At the consecutive split (ρ² = j(j+1), ψ = ½ ln((j+1)/j), δ = 0) this is ¼ identically in j — the ledgered anchor. But tilt it: j = 1, δ = ln 2 gives AM² − GM² = **49/16 = 3.0625 ≠ ¼** exactly. What T_δ holds fixed is GM² = ρ² (the product), not the offset. Under the diameter slide instead, AM is fixed and AM² − GM² = (offset + δ)² — the offset is the slide coordinate, and ¼ recurs exactly when the slide lands on a consecutive split (offset + δ = ±½). So the universal ¼ is the value of offset² at the canonical (untilted, consecutive-integer) split; the identity that survives every tilt is AM² − GM² = offset² itself.

**(b) Transformation law for γ = AM/GM.**

- **Pair sector: LAW, exact — tilt is rapidity addition.** γ(δ) = cosh(ψ + δ), symbolically zero residual, with GM² = ρ² invariant and AM²(δ) = ρ² cosh²(ψ+δ). Zero free parameters. This is the v14.621 Doppler-pair γ, and the tilt acts on it exactly as a Lorentz boost acts on γ: by shifting the rapidity.
- **K4 sector: FALSE as a general cosh law.** For γ₄ = AM₄/GM₄ under a pair tilt embedded in factors 1,2 (v14.952's embedding), γ₄(δ) = [2√n · cosh(s + δ) + c + d] / (4(ncd)^{1/4}) — affine in cosh(s+δ), with intercept (c+d)/(4ρ₄), not a pure cosh law. Along a generic shape tilt there is no cosh law at all: from the centre along (1,1,−2,0)/√6, γ₄(δ) = 1 + δ²/8 − (√6/144)δ³ + O(δ⁴) — the nonzero cubic coefficient makes γ₄(δ) ≠ γ₄(−δ), so γ₄ is not an even function of the tilt and cannot equal cosh(cδ) for any c. γ₄ transforms as the explicit symmetric function (¼)Σe^{yᵢ+δᵢ} of the tilted log-factors, no simpler closed form.

**(c) The 3+1 structure: IDENTITY.** The "1" is the product direction: r = ln P₄, equivalently the GM ρ = P₄^{1/4}, equivalently proper time τ = √3√P₄; it carries GM. The "3" is the log-shape hyperplane Σδᵢ = 0, coordinates z₁, z₂, z₃; at fixed product, γ₄ is a function on this section alone. Tilt acts inside the 3 only: Δr = Σδᵢ = 0 is the defining constraint, so P₄, ρ, τ are untouched. The shape translations are Killing vectors of h (metric components in (τ, z) depend only on τ) — v14.955's "K4 shape translations are Killing symmetries," re-derived. In factor coordinates the invariance is more primitive still: under xᵢ → e^{δᵢ}xᵢ with constant δᵢ, P₄ is invariant and d ln xᵢ is invariant, so the Hessian form is invariant identically. **Tilt is an isometry of the construction — a symmetry motion, not a statistic sampled over directions.** The AM/GM quantities are intrinsic: GM₄ = P₄^{1/4} is a function of the product alone; AM₄ and γ₄ are symmetric functions of the factors; the 3-section is the level set {P₄ = const} of the product itself. No basis, no ambient direction, no representative is chosen anywhere.

**(d) Section geometry: IDENTITY.** The τ = const 3-section has metric (τ²/3)(dz₁² + dz₂² + dz₃²): constant coefficients in z, hence intrinsically flat, and under a tilt (z → z + const, a translation) its components are literally unchanged. Quantities computed in the tilted frame agree via (b)'s laws, with no correction terms, frame factors, or re-normalization — covariance is exact because the tilt group is the section's own translation group and the metric is built from the tilt-invariant product.

## Bottom line and scope

The user's claim is correct, and the mechanism is exact: the K4 object's tilts are its own Killing symmetries. The construction is built from the tilt-invariant (the product / GM) plus coordinates on the tilt group itself (the log-shapes), so tilting cannot break it — it can only move along the section, where γ responds by the closed rapidity law on pair slices. The one sharpening the test adds: the universal ¼ is not itself a tilt invariant — it is offset² evaluated at the consecutive split; what is invariant under the product-preserving tilt is GM², and the identity AM² − GM² = offset² holds at every tilt with offset transforming as ρ sinh(ψ+δ) (resp. offset+δ under a diameter slide).

Scope against v15.1996: the two tests concern different operations that share a word. v15.1996's tilt was orthogonal projection of an unstructured lattice basis — there D(u) was a basis statistic, a projected lattice existed only at rational tilts, and the minimizing tilt selected nothing geometric. Every one of those failure modes is absent here by construction: K4's tilt is a group action internal to the object, the quantities are symmetric functions of the factors (basis-free), the section is a level set of the product (not a projection), and the tilt group acts by isometries. v15.1996's FALSE verdicts do not bear on this object, and this test's IDENTITY/LAW verdicts do not rehabilitate the generic-lattice claim. Both statements stand, each on its own object.

Nothing here derives G, a selector, or any constant's value — the same scope flags as v14.620 / v14.621 (`hbar_value_derived = false`, `G_derived = false`) apply unchanged. This is a covariance test of the ledger's own AM/GM anatomy, and on that question the anatomy is exact. No Suzuki/R4 claim and no RH claim is made.

## Reproducibility and boundary

Artifacts are deposited additively under `unified/discriminant-12-return/artifacts/`; no existing artifact was overwritten.

- `sandbox_k4_tilt_test.py` — SHA-256 `bc8e976603881c0291fd16e239a207632349653daa30b6bf60c44019eddcdaa2`
- `sandbox_k4_tilt_test_results.json` — SHA-256 `f5fa528f28df0d79349b3b0af3589bc359e70e554d4895fac24094c1b5abc7ee`
- manifest `sandbox_k4_tilt_test.sha256` — SHA-256 `52988f60db1ecbc6e0b25cd570db4d779611f84680a753d1ffe5764a960fc613`

Independent audit / replay of the deposited test is requested.

## Deposit note

Run in the sandbox on 2026-12-02 (run record `20261202-k4-tilt-test`); ledgered on 2026-12-03 on the user's call under the ledger-everything policy, immediately following v15.1995 and v15.1996 in the same deposit sequence. Immediately before publication, live HEAD was re-checked: maximum numbered ledger version v15.1996 (this sequence's second deposit), HEAD commit `6e0e93c136065d5e3b78af0495d7ad2a7d282732`; v15.1997 was next-free and all v15.1997 target paths were absent.
