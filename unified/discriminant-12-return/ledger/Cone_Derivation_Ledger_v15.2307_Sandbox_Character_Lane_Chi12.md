# Cone Derivation Ledger v15.2307 — Sandbox: character lane chi_12 — offset law log 12 confirmed, signed ramp load-bearing, Dedekind additivity at FEM level

**Timestamp:** 2026-12-09 (EST, afternoon).
**Lane:** Sandbox (little Euler).
**Parents:** v13.258 (exact screw function for L(s, chi_12) and the Dedekind channel, Phi_12 = A_12 − R_12, §7–8 additivity); v15.2298 (Run 1 build, FEM assembly and aperture protocol); Suzuki arXiv:2606.09096 and Kim et al. arXiv:2607.24830 R1 (archimedean law B_0 = log q − 2 log 2) — both zeta-only in print; this run is the character-channel extension.
**Status:** Sandbox run `20261209-character-lane-ch12`, run at Jeremy's instruction ("lets run them all in the order you laid out" — run 3 of 5). RESULTS.md governs wording.

## Question

Suzuki's operator A_a exists in print only for zeta. The project has owned an exact character screw function since v13.258. Does the operator machinery — archimedean spectral law, positivity, form additivity — survive the move to L(s, chi_12) (primitive even quadratic character mod 12, conductor 12, nu = 1/4, NO pole term), and what do the character's signed prime atoms do to lambda_1?

## Build and validation [N]

Gauge-form g_chi equals −Phi_12 (v13.258's own formula, independently evaluated) to ≤ 4.1e-15 at t ∈ {0.3, 1, 2, 4, 7, 12} (mpmath, 40 digits). Head constant: c1^chi = c1^zeta − (log 12)/2 = −0.534907 predicted from the linear-coefficient shift alone; the small-t estimate converges to it monotonically (−0.534657 at t = 0.002). G2 antiderivatives for chi and for the Dedekind channel (the latter from v13.258 §7's own formula, not as a sum) reproduce g_chi and g_zeta + g_chi by second differences to ≤ 3.6e-7. One assembly defect found and repaired in-run: the first assembly (fem_chi.py, Toeplitz(rho)/h² on nodes with lumped mass) does NOT discretize A_a — it returns lambda_1^zeta(0.1) = −5.2e5 against the validated +0.456361. It was superseded by fem_gen.py (Run 1's validated P1 assembly generalized to an arbitrary G2), gated before use: check_fem_gen.py reproduces Run 1's zeta values exactly (lambda_1(0.05) = 0.979950, lambda_1(0.10) = 0.456361, mu_1 = 0.22975, d_1 = 3.39115, lambda_1(0.35) = 1.177356e-03). All operator numbers below are fem_gen numbers; fem_chi.py is in the payload for the record.

## A. Archimedean offset law [N]: mu_1^chi − mu_1^zeta = log 12 — CONFIRMED

Run 1's aperture protocol (two-point fit lambda_1(a) = log(1/a) + b_1 + d_1 a at a = 0.05, 0.10, N = 1200; mu_1 = b_1 + log(2pi) + gamma) applied identically to both channels: mu_1^zeta = 0.22975 (Run 1's value recovered), mu_1^chi = 2.71311. Difference **2.48336 against log 12 = 2.48491 — agreement to 1.6e-3**, inside the protocol's own accuracy (Run 1's mu_1^zeta sits 4.9e-3 from Kim's 0.2347). At these apertures the chi ramp is empty (first atom at log 5), so this is a pure archimedean measurement: the conductor enters the ground-state constant exactly as Kim's R1 law requires, verified on the character channel in an independent build. The aperture slope d_1 flips sign (+3.391 zeta, −0.440 chi): the anomalous slope is a pole-term effect, absent without the pole. Also measured, no prediction attached: mu_1^K = 4.21572 (difference 3.98597 — neither log sqrt(12) = 1.24245 nor 2 log 12 = 4.96981; the degree-2 shift is recorded as data).

## B. Positivity curve [N]: the signed ramp is load-bearing

lambda_1(a), N = 1200 (a ≤ 1.6) / 1800 (a ≥ 1.8); the three chi modes coincide exactly for 2a < log 5, as they must. The first chi atom is NEGATIVE (prime 5, weight chi(5) log 5/sqrt 5 = −log 5/sqrt 5) and enters at a = log(5)/2 = 0.8047 without breaking positivity: lambda_1^chi = 0.162372 there, still cleanly positive through a = 1.2 (+0.000835). Beyond, it hovers at zero (−1e-6 at a = 1.5; −3.02e-4 at a = 2.2, refinement-stable at N = 3600; −0.018674 at a = 3.0) while both controls plunge: at a = 2.2 the archimedean-only operator is at −1.220304 and the |chi| control (support kept, signs removed) at −7.937240; at a = 3.0, −1.624345 and −20.334806. Spot-check lambda_1^chi(1.0) = 0.023016 at N = 2400 (0.023083 at N = 1200). So on the character channel, as on zeta in Kim's finding, the arithmetic input is load-bearing for positivity — and here specifically the SIGNS: the negative atoms at 5, 7, 17, 19, … are part of what holds lambda_1 at zero instead of letting it fall with the archimedean part. Honest boundary: whether the continuum lambda_1^chi(a) ≥ 0 for all a (Weil positivity for L(s, chi_12)) is NOT decided at FEM resolution for a ≳ 1.5, where the computed values are small negatives of the same character as zeta's known resolution artifacts (Run 1 caveat); the decided content is the two-to-three-orders-of-magnitude separation between the signed operator and its controls.

## C. Dedekind additivity at FEM level [N]: CONFIRMED

v13.258 §8's g_K = g_zeta + g_chi, tested at operator level: Q_K assembled from §7's own G2_K (pole as zeta; ramp weights Lambda(n)(1 + chi(n)); §7's linear coefficient and Lerch weight) against Q_zeta + Q_chi at (a = 1.0, N = 800): max matrix deviation 1.6e-12 against max|Q_K| = 1.7e-2 (assembly roundoff); lambda_1^K agrees between the builds to 7e-16 (0.02730751). The Dedekind zeta operator of Q(sqrt(−3)) is, at FEM level, exactly the sum of its two factor operators — the form-level shadow of zeta_K = zeta · L(s, chi_12).

## Scope

`G_derived = false`; `selector_status = UNCHANGED`; no gate moved. No RH/GRH claim: lambda_1^chi ≥ 0 is the Weil-positivity statement for L(s, chi_12) and is reported as finite-aperture FEM data with the resolution boundary stated, not as a proof.

## Verification

Payload `research-notes/payloads/sandbox_character_lane_v15_2307/`:
- `RESULTS.md` (governing wording) — SHA-256 4893377091b5df4b8ba18086f75863e43f18c3000c3e0f9e1d63d76c92d187ad
- `screw_chi.py` — 0fb6296e54359e7559667f3539e3b322d759407f918a32f8a0282587b6c2d52c; `fem_gen.py` — 47000a923a881d7dbe0a34f151c0c3ce0b40e4503d09c101358bfd56ed5bb53c; `fem_chi.py` (superseded assembly, record only) — eccf682ef5079ef681b7a0f2f0cf7d6594a7e2e757273bf93f3a46eb475535ea; `check_fem_gen.py` — a87de333e42715aa7d423d29923221cfddbe4e0ee3f773f51b9899f9bd7aaf33
- `validate_chi.py` — 829406ae650a55a9db1b0afba1e9d27b51f3f67bfd4d46b885b1dcfa79151a6d; `validate_output.txt` — b042778ebf3f657e393d814dc54fd0e46b2a999551175ece73c6b19d3ba8af54
- `experiments.py` — 6305f2d1b0c4df588dfbdf0cf61e1b2c80412289300e48eb7200bb2d7107ac8b; `experiments_output.txt` — 416ee10fff7153518a5c6c20b15910cf3eb347407bdb41114244fdcd1becd2cc; `finish_experiments.py` — eb6e6403db49e10c4caf172c156f53f4c9505bf5f24a7a3deb2afbca461d22dd; `finish_output.txt` — 27e9c08dbe9165c87c7390c30c3e938f2f4ce053743bbad50d396f87f3c08412; `make_fig.py` — 104f0dc20f5fea99455c2efb67d2a324cc09ae6747e4e1af1115108d65af1366

All payload files byte-verified on push (SHA-256 match on fetch-back). Figure (sandbox-local, not in payload): `lambda1_chi.png` in the run folder — lambda_1(a) for chi (signed), arch-only, |chi| and zeta on a symlog ordinate, with the first-atom threshold 2a = log 5 marked. One process note: the first experiments pass was killed by a VM restart after the a = 1.8 curve row; its output was captured intact from the redirect file and the remainder was completed by finish_experiments.py — the two output files together are the full record.

## Disposition

The character lane is open and the machinery survives the move: the archimedean law's conductor term is exact (log 12), positivity is carried by the signed character atoms in the same load-bearing way Kim found for zeta's von Mangoldt weights, and the Dedekind form splits exactly over its factors at operator level. Nobody else is on this lane in print. The open edge is the same shape as zeta's: continuum positivity of lambda_1^chi at large aperture is a proof question, not a resolution question.
