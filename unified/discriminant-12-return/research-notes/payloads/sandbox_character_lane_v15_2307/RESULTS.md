# Character lane (chi_12) — RESULTS (governing wording)

**Run:** `20261209-character-lane-ch12` (Sandbox, 2026-12-09). Run 3 of
the five-run program Jeremy ordered. Takes Suzuki's operator A_a off
the zeta-only lane — where it sits in all of print (Suzuki
arXiv:2606.09096; Kim et al. arXiv:2607.24830) — onto the project's own
character screw function: the exact g for L(s, chi_12) from v13.258
(Phi_12 = A_12 − R_12; conductor 12, nu = 1/4, no pole term), plus the
Dedekind channel zeta_K = zeta · L(s, chi_12) via v13.258 §7–8.

## Build and validation [N]

- **Gauge identity:** the gauge-form g_chi equals −Phi_12 (v13.258's
  own formula, independently evaluated) to ≤ 4.1e-15 at
  t ∈ {0.3, 1, 2, 4, 7, 12} (mpmath, 40 digits).
- **Head constant:** c1^chi = c1^zeta − (log 12)/2 = **−0.534907**
  predicted from the linear-coefficient shift alone (same nu = 1/4
  Lerch head; the pole contributes no linear term); the small-t
  estimate converges to it monotonically (−0.528666, −0.532408,
  −0.533657, −0.534282, −0.534657 at t = 0.05 … 0.002).
- **G2 antiderivatives:** second differences of G2_chi_ld and of
  G2_K_ld (the latter built from v13.258 §7's own formula, not as a
  sum) reproduce g_chi and g_zeta + g_chi respectively to ≤ 3.6e-7
  (h = 1e-3 finite-difference scale).
- **Assembly defect found and repaired in-run:** the first assembly
  on disk (fem_chi.py — Toeplitz(rho)/h² on nodes, lumped mass) does
  NOT discretize A_a: it returns lambda_1^zeta(0.1) = −5.2e5 against
  the validated +0.456361. Superseded by fem_gen.py (Run 1's
  validated P1 assembly, Q = DᵀRD/h², consistent mass, generalized
  to an arbitrary G2), gated before use: check_fem_gen.py reproduces
  Run 1's zeta values EXACTLY (lambda_1(0.05) = 0.979950,
  lambda_1(0.10) = 0.456361, mu_1 = 0.22975, d_1 = 3.39115,
  lambda_1(0.35) = 1.177356e-03). All operator numbers below are
  fem_gen numbers. fem_chi.py is retained in the payload for the
  record, marked as not-an-A_a-assembly in its replacement's
  docstring.

## A. Archimedean offset law: mu_1^chi − mu_1^zeta = log 12 — CONFIRMED [N]

Run 1's aperture protocol (two-point fit lambda_1(a) = log(1/a) + b_1
+ d_1 a at a = 0.05, 0.10, N = 1200; mu_1 = b_1 + log(2pi) + gamma),
applied identically to both channels: mu_1^zeta = 0.22975 (Run 1's
value, recovered), mu_1^chi = 2.71311. **Difference 2.48336 against
log 12 = 2.48491 — agreement to 1.6e-3**, inside the protocol's own
accuracy (Run 1's mu_1^zeta sits 4.9e-3 from Kim's 0.2347). At these
apertures the chi ramp is empty (first atom at log 5), so this is a
pure archimedean measurement: the conductor enters the ground-state
constant exactly as Kim's R1 law B_0 = log q − 2 log 2 says it should,
now verified on the character channel in our own build. (d_1 flips
sign: +3.391 for zeta, −0.440 for chi — the anomalous aperture slope
is a pole-term effect, absent without the pole.)
Also measured, no prediction attached: mu_1^K = 4.21572,
mu_1^K − mu_1^zeta = 3.98597 — equal to neither log sqrt(12) = 1.24245
nor 2 log 12 = 4.96981; the degree-2 archimedean shift is its own
number, recorded as data.

## B. lambda_1^chi positivity curve: the signed ramp is load-bearing [N]

lambda_1(a) at N = 1200 (a ≤ 1.6) / 1800 (a ≥ 1.8); the three chi
modes coincide exactly for 2a < log 5, as they must:

| a | chi | arch | abs | zeta |
|---|---|---|---|---|
| 0.35 | 1.187957 | 1.187957 | 1.187957 | 0.001180 |
| 0.8047 | 0.162372 | 0.162372 | 0.162372 | −0.000123 |
| 0.90 | 0.077120 | 0.014098 | −0.088461 | −0.000238 |
| 1.00 | 0.023083 | −0.127699 | −0.391432 | −0.000414 |
| 1.20 | 0.000835 | −0.377534 | −1.119748 | −0.001336 |
| 1.50 | −0.000001 | −0.688603 | −2.527137 | −0.006058 |
| 2.20 | −0.000302 | −1.220304 | −7.937240 | −0.118749 |
| 3.00 | −0.018674 | −1.624345 | −20.334806 | −0.156000 |

(Full grid in experiments_output.txt + finish_output.txt; refinement
spot-checks: lambda_1^chi(1.0) = 0.023016 at N = 2400;
lambda_1^chi(2.2) = −0.000302 at N = 3600, unchanged from N = 1800.)

Reading: the first chi atom is NEGATIVE (prime 5, weight
chi(5) log 5/sqrt 5 = −log 5/sqrt 5) and enters at a = log(5)/2 =
0.8047 without breaking positivity — lambda_1^chi stays cleanly
positive through a = 1.2. Beyond that it hovers at zero (within
3e-4 at a = 2.2, refinement-stable; −0.019 at a = 3.0) while BOTH
controls plunge: the archimedean-only operator (no ramp) is at
−1.22 by a = 2.2, and the |chi| control (support kept, signs
removed) at −7.94. So on the character channel, as on zeta in Kim's
finding, the arithmetic input is load-bearing for positivity — and
here it is specifically the SIGNS: the negative atoms at
5, 7, 17, 19, … are part of what holds lambda_1 at zero instead of
letting it fall with the archimedean part. Honest boundary: whether
the continuum lambda_1^chi(a) is ≥ 0 for all a — as Weil positivity
for L(s, chi_12) would require — is NOT decided at FEM resolution
for a ≳ 1.5, where the computed values are small negatives of the
same character as zeta's known resolution artifacts (Run 1 caveat);
what is decided is the separation between the signed operator and
its two controls, which is two to three orders of magnitude.

## C. Dedekind additivity at FEM level: CONFIRMED [N]

v13.258 §8's g_K = g_zeta + g_chi, tested at the operator level:
Q_K assembled from §7's own G2_K (independent formula: pole as zeta,
ramp weights Lambda(n)(1 + chi(n)), linear coefficient and Lerch
weight from §7) against Q_zeta + Q_chi at (a = 1.0, N = 800):
max matrix deviation 1.6e-12 against max|Q_K| = 1.7e-2 (assembly
roundoff), and lambda_1^K agrees between the two builds to 7e-16
(0.02730751). The Dedekind zeta operator of Q(sqrt(−3)) is, at FEM
level, exactly the sum of its two factor operators — the form-level
shadow of zeta_K = zeta · L(s, chi_12).

## Scope

`G_derived = false`; `selector_status = UNCHANGED`; no gate moved.
No RH/GRH claim: lambda_1^chi ≥ 0 is the Weil-positivity statement
for L(s, chi_12) and is reported here as finite-aperture FEM data
with the resolution boundary stated, not as a proof. Parents:
v13.258 (exact screw functions), v15.2298 (Run 1 build and protocol),
Kim et al. arXiv:2607.24830 R1 (archimedean law).
