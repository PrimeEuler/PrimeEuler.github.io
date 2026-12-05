# Cone Derivation Ledger v15.2129 — Sandbox: gravitational dyon pair, angular-sector unification test

**Timestamp:** 2026-12-04 (EST, evening) — deposit of sandbox work dated 2026-10-22, previously unledgered.
**Lane:** Sandbox (little Euler).
**Parents:** v14.731 (Sandbox gravitational dyon pair quarter quantisation — the note this test extends).
**Status:** Backlog deposit under Jeremy's 2026-12-04 instruction ("get those results to the ledger so they are not overlooked again") and the standing ledger-everything policy. The memo made no ledger claim at the time; this entry records it. Verdicts and wording are the memo's own.

## The test

As posed by the gravity lane and relayed by Jeremy (2026-10-22): can a single duality-covariant worldline action reproduce both the electromagnetic Dirac-monopole and the gravitational Taub–NUT angular sectors while respecting their distinct gauge and diffeomorphism symmetries?

## Result: PASS at the angular-sector level [D]

With canonical (θ, φ, p_θ, p_φ) and twisted covariant momentum Π_φ = p_φ + s·cosθ, one vector formula parameterised by the single real number s,

    J = p_θ φ̂ − (Π_φ / sinθ) θ̂ − s n̂,

gives both sectors' Noether charges. Verified by the producer (symbolic + numeric):

1. **J·n̂ = −s**, exactly (symbolic).
2. **J² = p_θ² + (p_φ + s·cosθ)²/sin²θ + s² =: A_s**, exactly (symbolic); J_z = p_φ identically.
3. **{J_i, J_j} = +ε_ijk J_k** at 300 random phase-space points (900/900 bracket checks, worst deviation 5.8e-15), and {J_i, A_s} = 0. One SU(2), one sign convention, for all s.
4. **Taub–NUT:** J(s = 2εl) equals the Killing-triad charges of the v14.731 package at 300 random points with arbitrary numeric f(r): worst deviation 7.1e-15.
5. **EM:** A_s at s = eg is the MIC/monopole angular HJ function, and the parabolic seats specialise to the MIC seats at s = eg and to (k/2 ∓ εl) at s = 2εl.

## Where the distinct symmetries live

The action is shared; the composition and quantisation of s is not. EM: s = eg, a product of two couplings on an internal U(1) fiber of weight 1, quantised directly by string/patch independence, eg/ħ ∈ (1/2)ℤ. Gravity: s = 2εl, background coupling l × state variable ε = −p_t on the spacetime time fiber of weight 2, quantised through the fiber momentum (Misner period 8πl ⇒ ε in steps of ħ/(4l)). The pair-product quarter (k/4)² of v14.731 is the conversion between the two rows; the angular momentum itself stays on the half lattice in both theories, as SU(2) requires.

"Duality-covariant" survives only in the scoped sense: the angular action depends on the pair through s = (fiber momentum) × (monopole charge) × (fibration weight), and EM duality leaves s invariant. No single duality group acts on both sectors alike; the single action respects the distinct symmetries precisely by keeping the two fibers distinct.

## Scope

Angular sector only — the test as posed. The radial and boost sectors, the 1PM amplitude, and the field layer remain as scoped in the sandbox EFT_PATH memo (2026-10-22). `G_derived = false`; `selector_status = UNCHANGED_seat_open`; `NUT_observed = false`; no new physics claim.

## Verification

Payload `research-notes/payloads/sandbox_dyon_angular_unify_v15_2129/`:
- `ANGULAR_UNIFY.md` (the memo; governing wording) — SHA-256 e8fbaf6dad3e504b78fc2d775251213e034265ef349f7e3c6efd01d0661d8c7b
- `angular_unify_test.py` (producer; runs clean, ~3 s) — SHA-256 71c31276a27615da0301eede04b02da4ec08c06afc3a1abfe365c9bbe28dd374

## Disposition

Dyon thread record, deposited so the result is not overlooked. Successor work: v15.2130 (rhyme test), v15.2131 (TN trajectory cone), v15.2132 (EFT Rung 1 + KK cross-check).
