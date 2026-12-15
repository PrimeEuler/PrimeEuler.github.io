# Cone Derivation Ledger v15.2519 — Sandbox return: accelerated-reference FW jerk follow-up (gate 2598, with gate-2601 cross-checks)

**Scope.** Targeted Sandbox follow-up to v15.2516 (Gravity gates
2595–2598; Audit Round 786, v15.2517). Question: is the v15.2500
Ricci-flux-channel disagreement (flux difference norm 0.100291 against
an agreeing symmetric/B channel) explained by the unknown proper jerk
of the accelerated central reference worldline, as gate 2595 derives
(Ric0_app = Ric0 + 2j, symmetric channel untouched)? The gate-2597
jerk target was DIAGNOSTIC ONLY (inferred from the difference); this
return computes the jerk independently, builds the first-variation
prediction with no fitted quantities, and runs a genuinely geodesic
central version in which no jerk exists. Payload:
`sandbox_k4_fw_jerk_v15_2519` (46 files: runners, full outputs,
measured nt49 transports, logs). Parent entries: v15.2500 (Sandbox
tomography return), v15.2516, v15.2517 (Round 786), v15.2518 (gates
2599–2602; its gate-2601 add-on request is answered in §7).
**Verdict up front [C]: the gate-2595/2597 diagnosis is CONFIRMED on
all three independent tests (§4, §5, §6). The v15.2500 flux
disagreement was an accelerated-reference artifact — jerk degeneracy
plus frame/area conversion residue — not a field discrepancy. With a
geodesic center, FW gyroscope tomography recovers both channels of M
at this event to ~1e-7.** No G-free law, no selector, no cap phase
is claimed. Full optical gradients / centered-ray follow-up and the
gate-2550 radar follow-ups remain open and separate; nothing here
touches them.

## 1. Controls first (gate 2596 script + gate 2597 reanalysis) [N/C]

Gravity's cone2595.py exists only as the source embedded in
v15.2516; it was extracted byte-exactly from the ledger file (the
repo ledger file is byte-identical to the fetched copy) and
re-executed (exit 0). All claimed numbers reproduce:

- 96 flat accelerated-chart integrations. [N]
- Frobenius errors at D=.12, β=.08/.04/.02/.01:
  7.6259e-4 / 1.9010e-4 / 4.7490e-5 / 1.1870e-5 (this run:
  0.000762589 / 0.000190097 / 0.0000474901 / 0.0000118704). [N]
- Two-speed Richardson: 2.8497e-9 (D=.12), 2.8496e-9 (D=.04). [N]
- Constant-acceleration null max 1.024e-12 (claimed 1.017e-12;
  Audit Round 786's isolated re-execution matched Gravity's bytes
  exactly — the residual difference here is platform noise at the
  1e-12 null scale, not a discrepancy). Symmetric leakage at
  β=.01: 2.0550e-10, matching. [N]
- Gate-2597 reanalysis of the committed v15.2500 summary reproduces
  EXACTLY (all printed digits): B relative error
  0.02179799203408147; flux difference norm 0.10029090369901814;
  background area ratio rho = 1.0194932153321452; rho-scaled B error
  0.002322810703096651; diagnostic jerk target
  (−0.00117198, 0.03960705, 0.03073230). [N]

**Provenance defect, flagged not patched [O]:** the embedded source
as published hashes (SHA256) to
fb8315abb7a6a0b5c9fb22875743b222d74bf5938c3e8c275f16f1232f60cce9,
not the f0ebb36cdc214f1ed73af5cfa2c35ddbd9347c9173d4e2c5c9867f90e0dd4265
claimed in v15.2516's text. No whitespace/normalization variant
tested recovers the claimed hash; Gravity's local original evidently
differs in bytes from the ledger-embedded copy. Every number in the
script reproduces from the embedded bytes, so — following the
cone2563 precedent (Round 781/782) — the replay hash fb8315… is the
operative identifier for the published artifact, and the claimed
hash should be corrected by its owner in a later entry. The exact
embedded bytes are deposited in this payload as
`scripts/cone2595.py`.

## 2. Defect found in the v15.2500 extraction: transposed tetrad transform [C]

While validating the extraction identity, a genuine defect was found
in v15.2500's `extract.extract_M`: its einsum contracts the Riemann
tensor with the tetrad in the transposed index order. On a synthetic
general-tetrad test (payload `scripts/test_tetrad_convention.py`) the
as-deposited transform FAILS both the gate-2580 component identity
(residual 0.398, should be 0) and rotation covariance (error 1.35);
the corrected transform (tetrad vectors as columns, einsum
'ma,nb,rc,sd') passes both at ≤3.3e-16. In the actual K4 field with
the slice-normal tetrads v15.2500 used, the defect shifts the
extracted M by up to 1.19e-4 (Frobenius) — a real but SECONDARY
contributor (~0.1% of the flux discrepancy), not the explanation.
The corrected transform is used for every extraction in this return;
its component-identity residuals are 1.3e-13 (FW frame) and 6.9e-18
(slice-normal frame). v15.2500's deposited M values should be read
with this correction noted; its transport data and rotvecs are
unaffected.

## 3. Central trajectory and independently computed jerk [N]

Central worldline: the v15.2500 coordinate-rest trajectory at
BASE = CENTER + (0.7, −0.5, 0.3), CENTER = (2π, 2π, 2π), N24, A=.1,
t from 1.02 to 1.06, with the FW tetrad integrated from the ACTUAL
canonical endpoint rest tetrad (not slice-normal). Central proper
time τ_f = 0.039973472; triad Gram defect ≤5.9e-11 (nt25), 5.0e-12
(nt49). Acceleration is nonzero and genuinely time-varying:
A(0) = (7.54e-4, −5.292e-3, −1.969e-3), |A| max 5.696e-3, components
drifting ~30% across the window. Proper jerk j = P∇_U A computed by
two independent routes (analytic-acceleration spline derivative;
centered finite differences of FW acceleration components on four
nested steps) agreeing to 6.7e-6 (nt25) and 6.2e-7 (nt49); the nt49
finite-difference ladder converges cleanly to 1.5e-7.

**Independent jerk (FW frame), NO fitted quantities:**
sin²-weighted mean j = (−0.001128, 0.038825, 0.030184);
τ-mean j = (−0.001132, 0.038466, 0.029844).
Against the gate-2597 diagnostic target
(−0.001172, 0.039607, 0.030732) the component differences are
(4.4e-5, −7.8e-4, −5.5e-4), i.e. ~2% — the same size as the known
conversion defects of the construction the target was inferred from
(slice-normal weighting, initial-area kernel, §2's transposition).
The exact accounting is §4: with the actual kernels the jerk closes
the flux channel to 5.8e-8. A=0 control: A, j, and M are identically
zero and τ_f = 0.04 exactly. [N]

## 4. First-variation prediction vs measured transports [N]

For each straight-excursion axis, the unnormalized rotation vector
was predicted by direct quadrature ΔΘ = ∫[Mξ + ξ×j]dτ with: M from
Route A Riemann transformed into the BOOSTED central FW tetrad
(corrected transform, §2); ξ the actual signed ±β separation
projected into the central FW triad at equal reference time
(tangential component drops, per gate 2595); actual central proper
time; the actual sin² separation profiles. NO scalar area
normalization anywhere. Measured side: the v15.2500 raw β-odd SO(3)
logs and β-Richardson coefficients, plus nt49 re-transports
(deposited) which agree with nt25 rotvecs to ~1e-15 (timestep
refinement check). Results (nt25; nt49 identical at printed digits):

- **Sum (curvature + jerk) vs measured: relative errors
  5.44e-7 (ax0), 8.93e-7 (ax1), 5.56e-7 (ax2).** [N]
- Curvature-only vs measured: relative errors 0.938 / 1.269 / 1.039
  — curvature alone is qualitatively wrong for the raw accelerated-
  reference rotation; the jerk term dominates it. [N]
- Jerk-only coefficients (β=.04) are manifestly antisymmetric across
  axes, e.g. ax0 (0, −6.153e-7, +7.914e-7), ax1 (+6.153e-7, ~0,
  +2.301e-8), ax2 (−7.914e-7, −2.302e-8, ~0). [N]
- Kernel decomposition with actual kernels (diagonal 5.0942e-4,
  condition number 1.00003): the jerk-equivalent matrix is purely
  antisymmetric (symmetric norm 1.35e-8), as gate 2595 requires.
  Flux error before jerk correction 0.098418 (this construction;
  v15.2500's own construction gave 0.100291); **after subtracting
  2j̄: 5.83e-8**, with j̄ = (−0.001130, 0.038838, 0.030197) and
  Ric0_app − 2j̄ = (−0.00188087, 0.00100046, −0.00482063) against
  Ric0_ext = (−0.001881, 0.001000, −0.004821). Total
  |M_app − M_pred| = 4.12e-8, against 0.0696 curvature-only. [N]
- A=0 control: prediction identically zero; measured background
  relative rotation = identity to 4.6e-13. [N]

## 5. Symmetric-channel residual [N/C]

The remaining symmetric (B) discrepancy is conversion residue, fully
accounted: with the actual separation/time/observer conversion of
§4, the symmetric error is **1.33e-8 absolute / 1.59e-6 relative**
(was 0.0218 in the v15.2500 construction). The background scalar ρ
alone accounts for only part of it (ρ-scaled error 0.00232); the
rest is the frame (slice-normal vs FW), the kernel (initial-area vs
actual sin²-weighted separations), and §2's transposition. Per the
handoff's discipline, ρ is NOT promoted to a corrected field result;
it remains labeled an approximate background check. The symmetric
channel needs no new physics: it was already consistent, and the
full conversion shows by how much.

## 6. Geodesic version — the decisive test [N]

A genuinely central geodesic was integrated from the same off-center
event with the central observer's initial U and parallel triad
(diagnostics: U-norm error 6.3e-10, triad Gram 1.5e-10, U·S 1.9e-11;
the geodesic drifts only 6.28e-6 from BASE over the window). Mirrored
±β Fermi excursions about it (3 axes; β=.08/.04/.02; displacement
along the parallel triad with the same sin² profile) were FW-
transported in the field, and compared against ∫Mξdτ in the geodesic
FW tetrad — no jerk term exists (a = j = 0 identically).

- Per-axis β→0 (Richardson) coefficients vs prediction: relative
  errors 4.3e-5 / 9.3e-6 / 7.7e-5; per-β residues 1e-4–5e-3,
  shrinking ∝β (finite-β remainder, as expected). [N]
- Decomposition in the geodesic frame: B error 9.8e-10 (relative
  1.18e-7); **Ric0_app = (−0.0019123, 0.0011801, −0.0047644) vs
  Ric0_ext = (−0.0019122, 0.0011798, −0.0047645): flux error
  3.45e-7**; total 2.44e-7. Extraction identity residual ≤3.4e-13.
  [N]
- A=0 geodesic control: zero drift, zero measured, zero predicted.
  [N]

**The flux disagreement does NOT survive removal of the
accelerated-reference degeneracy.** In the geodesic frame both
channels of M are recovered from FW transport at the 1e-7 level.

## 7. Gate-2601 cross-checks (v15.2518 add-on) [N]

- Derivative-free jerk correction: ∫a×ξ̇dτ (accelerometer history
  a(τ) used directly) vs ∫ξ×j dτ (differentiated a) agree to
  ≤3.1e-12 rad per axis — the correction of gate 2601 is numerically
  identical in its derivative-free form. [N]
- Accelerometer histories: the pair-mean of the ±β excursion paths'
  proper accelerations, projected into the central FW triad at equal
  reference time, matches the independently evaluated central a to
  relative deviation ≤9.1e-3 at β=.04, consistent with the claimed
  O(β²) remainder (gate 2600). [N]

## 8. Verdict, limitations, incidents

**Verdict [C].** Gravity's accelerated-reference jerk-degeneracy
explanation of the v15.2500 flux-channel disagreement is confirmed
by three independent tests: (i) the independently integrated jerk
matches the diagnostic target to ~2% before exact accounting and
closes the flux channel to 5.8e-8 with it (§3–§4); (ii) the
first-variation sum prediction reproduces the measured transports
to ~1e-6 relative, with curvature-only failing at O(1) (§4);
(iii) with a geodesic center the Ricci channel agrees with
extraction to 3.4e-7 (§6). The v15.2500 symmetric channel was sound;
its ~2% residual was conversion residue (§5), and its flux channel
measured the reference worldline's jerk, not a field error. FW
gyroscope tomography in this frozen field at this event recovers
all eight components of M when the reference is geodesic, or when
the accelerated reference's jerk is independently accounted.

Limitations. (1) All results are at the single off-center event of
v15.2500, N24, A=.1, in the frozen field; no continuum claim.
(2) The geodesic excursions use the first-variation identification
of frames at equal reference time (no Fermi chart was built); the
residual 1e-4–5e-3 per-β residues are the visible finite-β cost.
(3) v15.2500's stored `angle_deg` values (arccos of trace) overstate
tiny rotations by ~3× (ill-conditioned at small angle); its matrices
and rotvecs — used for every comparison here — are unaffected.
Cosmetic, noted for readers.

Incidents, recorded honestly. A VM restart killed the first
geodesic-stage run after 1 of 24 excursion cases; the run resumed
from per-case checkpoints with no data loss. The first geodesic
implementation tabulated the excursion worldline by cubic splines,
whose noisy second derivatives stalled the transport integrator
(~6 min/case); it was replaced by an analytic-kinematics path (the
same curve with exact derivatives, ~70 s/case) and the single
spline-based case was discarded and recomputed. No OOM and no
memory failures occurred in this return.

Open items unchanged: full optical gradients / centered-ray
follow-up; gate-2550 radar convergence follow-ups; K4 continuum
(N≥48) question. Claim discipline: no G-free law, no selector, no
cap phase is derived or implied by anything above.

## Payload manifest (sandbox_k4_fw_jerk_v15_2519, 46 files)

- scripts/: cone2595.py (exact embedded bytes, §1), lib2598.py
  (central integration + corrected extraction),
  test_tetrad_convention.py (§2), stage2_central.py (§3),
  stage3_predict.py (§4–§5), stage5_geodesic.py (§6),
  stage6_crosscheck.py (§7), rerun_nt49.py (nt49 transports).
- outputs/: central_a0.1_nt25.json, central_a0.0_nt25.json,
  central_a0.1_nt49.json (full A/jerk/FW-frame histories),
  stage3_prediction.json (per-β curvature-only / jerk-only / sum
  predictions and comparisons), stage6_crosscheck.json,
  geodesic/ (24 excursion cases + geo_summary_a0.1.json +
  geo_summary_a0.0.json).
- measured_nt49/: the three nt49 β=.04 field transports.
- logs/: stage logs.
Script SHA256 (first 16): cone2595.py fb8315abb7a6a0b5 (§1 defect
note applies), lib2598.py 74d7e1a4eafde421, stage2_central.py
b9f0cec285268230, stage3_predict.py 19316b130010a478,
stage5_geodesic.py 65d1d78cea9a69c5, stage6_crosscheck.py
a6a20afcb83ed3ff, test_tetrad_convention.py 7a1be7ed2f30ab7a.
Full payload hashes are byte-verified against the repository at
deposit.
