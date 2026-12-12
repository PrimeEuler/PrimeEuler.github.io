# Independent curvature, stress comparison and Jacobi apparatus on the frozen v15.1347 K4 metric — Gates 2534–2536 return payload

Sandbox return for Gravity ledger v15.2426 (handoff gates 2534–2536; parent
entry v15.2424, gates 2530–2533). Ledger returns: v15.2428 (gates 2534+2535)
and v15.2429 (gate 2536). Everything an independent reproducer needs is here:
the frozen pipeline copies (byte-identical to the v15.2405 deposit), the
additive evaluator code, all raw output JSONs, and this results file with
per-number provenance. Frozen sources were never modified.

## Frozen provenance

- `src/k4_common_full_metric_assembly_v15_1347.py` — archived v15.1347 source,
  SHA-256 324d02169b3791f7bf07efa7a8c65450a4c5c7ddb48951880811355b59c995f5
  (blob 9d1f0eec, commit bc093a84), identical to the v15.2405 deposit.
- `src/runner_core.py` — the v15.2403/v15.2405 runner, SHA-256
  ceb452e1a5340d5eabf8e8b2e0c0f4de13feca9df77445e9500e7ab7e1a5577f.
- `src/optics_v152403_reference.py` — the v15.2403 optics module, SHA-256
  8af1d2e05dd1309accd25cc97bbdbd5c50aac75caab220828388eaffb09dc167.
- Equivalence gate: every 2534/2535 run re-executes the frozen runner with a
  point-sampling callback; the runner's own parent row (source_mean, weak-field
  maxima, constraint residuals) matches the deposited v15.2403 outputs with
  max abs diff **0.0** at every configuration where a reference row exists
  (N=24/32 at nt=17/25/49). The archived conditional residuals stay ≤ ~5e-20.

## Conventions (as specified in v15.2424/v15.2426)

Signature −+++; E^R_ij = R_i0j0; E_ij = C_i0j0; B_ij = (1/2)ε_jkl C_i0kl,
ε_xyz = +1; Riemann per the handoff formula. Tetrad: unit normal to t = const
slices first, then spatial Gram–Schmidt in the declared order x, y, z; ALL
tensors (Ricci and source included) are reported in that frame. The time
coordinate of the frozen assembly is background proper time (lapse ≈ 1,
a(t) = t/√3 in the spatial scale factor); the source's closed-form evolution
uses conformal time η with √3 ln t = η − η(1), and the physical stress is
recovered from the conformal stress by T_phys = a^{−4} × (chart-converted
conformal tensor) exactly as in gate 2533 (chart conversion: S'_00 = a^{−2}S_00,
S'_0i = a^{−1}S_0i, S'_ij = S_ij, then T = a^{−2}S', then the event tetrad).
Evaluation convention identical to the verified v15.2403 optics: physical
point X = (2π,2π,2π) + δ, value = Σ_q coeff_q exp(iq·X), spatial derivatives
by iq_a multipliers. Test points δ ∈ {(0,0,0), (.5,0,0), (.3,.4,.2)}; times
t = 1.0, 1.02, 1.04, 1.06 on RK steps of tf = 1.08.

## Gate 2534 — independent full-curvature evaluator

Additive code: `code/curv.py` (point collector, metric-series assembly,
Fornberg time derivatives route A / CubicSpline route B, full and
background-covariant linearized curvature), `code/controls.py`,
`code/run_gate2534.py`. Spatial derivatives analytic (Fourier multipliers);
time derivatives independently controlled; the O(A_EM²) response is isolated
by linearization in h about the FLRW background WITH background-covariant
derivatives of δΓ (the Γ̄·δΓ terms are linear in h and are required; an
earlier flat-style linearization was corrected during this run — see
RUN_LOG). The exact nonlinear evaluation of the prescribed metric is carried
alongside and labeled comparator only.

### Controls (outputs/controls.json) — all pass

- FLRW background: Ric_tet diag = (0, 2, 2, 2)/t²-scaled exactly (err
  ≤ 4.4e-16), R = 6/t², Weyl = 0 (≤ 1.5e-16).
- Static harmonic potential Φ = ε(x²−y²)/2, ε = 1e-3: linearized R_xzxz = ε,
  R_yzyz = −ε exactly; Ricci = 0 linearized, O(ε²) in the full evaluation;
  optical even_xx = +2ε, even_yy = −2ε (the v15.2400 "R_xlxl = 2ε" component).
- TT wave (Aw = 1e-3, kw = 2): Ricci = 0 linearized, E^R = E exactly,
  B_xy/E_x = +1, E_y/E_x = −1 — exactly gate 2531's stated values.

### Identity checks on the frozen field

Full (comparator) evaluation, max over all 12 events, per configuration
(outputs/SUMMARY.json `gate2534_identity_floors`): Riemann pair symmetries,
algebraic Bianchi, Ricci contraction, Weyl traces all ≤ 4.3e-16; trace
O_± = Ric_ll ≤ 1.3e-15; even STF = 2 STF(E_screen) ≤ 6.7e-16; odd
off-diagonal vs B ≤ 5.7e-18.

**Correction to the gate-2531 odd-diagonal identity (finding).** As stated,
odd diag = (−2B_ab, +2B_ab) is a vacuum identity. In the sourced field each
diagonal entry carries the Kulkarni–Nomizu term (1/2)Ric_{0k̂} twice, i.e.

  odd_aa = −2B_ab + Ric_{0k̂},   odd_bb = +2B_ab + Ric_{0k̂},

with k̂ the optical axis. The uncorrected residual equals |Ric_{0k̂}| exactly
(up to 1.7e-2 at the generic point, t = 1.06, where the tetrad momentum
density is largest; it vanishes at the reflection-symmetric points, which is
why gates 2530–2533's vacuum/static examples did not see it). With the
Ric_{0k̂} term included, the identity holds to ≤ 1.0e-16 in EVERY
configuration (SUMMARY `gate2534_corrected_odd_identity_max`). The odd
off-diagonal identity needs no correction (the Ricci terms cancel for a ≠ b).

Linearized-mode floors (expected, reported): identity/optical residuals
≤ 2.0e-2 worst event (typ. ~5e-3), scaling ~ A² between A = .05 and A = .1;
full-minus-linearized Ricci gap ≤ 1.1e-2 (the δΓ² comparator scale). Two
independent time-derivative routes (Fornberg FD vs CubicSpline) agree to
≤ 2.0e-4 in Ricci; stencil width 5 vs 7 to ≤ 5.1e-6.

### Error separation (offcenter, t = 1, linearized Ricci)

- Temporal (nt = 17/25/49 at N = 24): max spread 2.7e-8 — negligible; time
  derivatives are converged at these step counts.
- Spatial: |ΔRic| N24→N32 = 3.3e-2, N32→N48 = 1.8e-2 — the dominant
  truncation, same character as v15.2403's 9–23% grid motion; signs and
  qualitative structure are grid-stable, absolute values carry ~10–25%
  truncation uncertainty at N = 32 (stated, not hidden).
- Amplitude: (Ric − Ric_bg)/A² at A = .05 vs A = .1 agrees to 2.7e-2 in Ric
  units (≈0.3% of the response) — the response is O(A²) as required.
- Representative tensors (Ric_tet, E^R, E, B, optical blocks) for the N = 32
  reference event are in SUMMARY `representative_offcenter_t1_N32` and in
  every g2534 JSON.

Configurations: N = 24, 32 (nt 17/25/49), N = 48 (nt 17; nt 25 OOM — see
failure log), A = .05 at N = 32. Parent-row equivalence 0.0 throughout.

## Gate 2535 — Q_k three routes, matched source comparison

Additive code: `code/maxwell.py` (standalone re-implementation of the
archived source() with the retained-stress reconstruction), `code/run_gate2535.py`,
`code/n64_lite.py`.

**Source-side verification (decisive).** The reconstructed retained stress
reproduces Gravity's gate-2533 table to machine precision at all five grids:
(T_xx − T_yy) at (.5,0,0), t = 1 — N=16: abs err 7.8e-18; N=24: 3.5e-18;
N=32: 1.4e-16; N=48: 3.3e-16; N=64: 3.1e-17 — including the N=64 benchmark
Q_z/L² = −(3/4)(T_xx−T_yy) = **−0.02129565443903839**. (The reconstruction
must restore the homogeneous bin from Th: the archive carries the mean
separately as Tmean, and gate 2533's retained band includes it. The
reconstruction equals the masked Th to 2.5e-21 mode-by-mode otherwise.)
The continuum unprojected −2187/102400 = −0.021357421875 remains a reference
only, not a finite-grid target.

**Q_k at the benchmark event** (offcenter, t = 1, tetrad frame; Q in units
where the tabulated number is Q_k/L² with L the gate-2531 normalization —
values as defined in v15.2424: Q_k = −(Ric_aa − Ric_bb)/12 etc.):

| grid | Q_z metric | Q_z coeff | Q_z source | retained (gate 2533) |
|------|-----------|-----------|-----------|----------------------|
| N=16 | −0.00155537 | −0.00155781 | −0.00155537 | −0.00155680 |
| N=24 | −0.01262815 | −0.01266739 | −0.01262815 | −0.01266702 |
| N=32 | −0.01796344 | −0.01801071 | −0.01796344 | −0.01802002 |
| N=48 (nt17) | −0.02088186 | −0.02093623 | −0.02088187 | −0.02095024 |
| N=64 (nt9 lite) | −0.02122564 | −0.02128088 | −0.02122594 | −0.02129565 |

(Full per-axis values in SUMMARY `gate2535_Q_offcenter_t1` and the g2535
JSONs.)
Metric and source routes agree to ≤ 1.3e-9 (N ≤ 32), 2.1e-8 (N=48),
3.0e-7 (N=64 lite) — the matched Einstein comparison at the anisotropic
level is a null, as the handoff expected. The coefficient route agrees
with the metric route to ≤ 5.7e-5 (linearization floor). Three-axis closure
Q_x + Q_y + Q_z = 0 holds to ≤ 3.5e-18 (metric) / ≤ 2.2e-19 (source).
The residual offset of the tetrad-frame values from gate 2533's retained
(coordinate-frame conformal) numbers, +1.4e-6 … +7.0e-5 growing with N, is
the O(h·T) frame difference between the event tetrad and the coordinate
frame; both frames' source values are reported, not conflated.

Per-axis at N=32, t=1: Q_x = +0.017961, Q_y = +0.000002, Q_z = −0.017963
(metric). At evolved slices the metric-vs-source agreement degrades
smoothly (max |ΔQ| = 8.1e-5 at t=1.02, 1.7e-4 at 1.04, 2.6e-4 at 1.06) —
truncation-level, reported. Factor-four check (A=.05 vs .1, offcenter t=1):
Q ratios 3.9906 (x), 3.9908 (y), 3.9906 (z) vs exactly 4.

**Full Einstein tensor.** G_tet − κT_tet (κ = C = 1) at t = 1 equals the
coasting-background Einstein tensor diag(3, −1, −1, −1)/t² plus a response
residual (diag ≤ 7e-3, off-diag ≤ 4e-3 at N=32). Interpretation, stated
plainly: the frozen construction solves the perturbation equations
δG = κδT on a prescribed coasting background; the background itself is NOT
Friedmann-sourced by the field (mean density ρ̄ ~ 1e-5 ≪ 3/t²). This is a
property of the frozen v15.1347 construction, verified here independently —
not an evaluator defect, and not closure of the full Einstein equations.

**Solid sector (explicit non-closure).** The frozen v15.1347 evolution is
sourced by the Maxwell stress alone (its rhs contains exactly the Maxwell
(r, Fn, Fperp, Tnn, Tnp, Ttt) sector plus the homogeneous Pi built from the
Maxwell mean). The F(M) solid of the parent K4 line is therefore not an
independent source of THIS metric, and at t = 1 its tracefree strain
vanishes (gate 2533). All comparisons above are Maxwell-sector comparisons
at identical grid/band, reported as such. No solid closure is claimed, and
per the handoff's expectation no quarter selector and no G may be inferred
from this null.

## Gate 2536 — Jacobi stage (radar stage blocked, explicitly)

Additive code: `code/jacobi.py`, `code/controls_jacobi.py`. Method and the
radar blocker are stated in the v15.2429 ledger entry and in the jacobi.py
docstring. Controls (outputs/g2536_controls.json): static potential
q(L)/L² → −ε/3 = −3.333333e-4 measured −3.333331e-4 (rel. 1e-7) both
directions, r = 0; TT wave q_+ = 0 exactly, q_-/L² → −2E_x/3 measured
−1.33331e-3 vs −1.33200e-3 (L-trend converging); FLRW background q = 0
exactly and D_aa(L=0.01) = 0.00999984 vs the analytic series 0.00999983.

Field run (N=32, A=.1, vertex at origin, t=1; background run amp=0 with
identical preparation subtracts exactly 0): the Jacobi bundle's leading
coefficient is q_even = −(E_aa − E_bb)/6 at the vertex (derivation: the
O_aa − O_bb screen difference reduces to 2(E_aa − E_bb); the T_free/4 part
of Q_k is a radar timing coefficient and does not enter a Jacobi bundle).
Measured L→0 intercepts vs the independent local values from gate 2534:

| axis | Jacobi intercept | local q_even (2534) | rel. diff |
|------|-----------------|---------------------|-----------|
| x | −0.002206 | −0.002219 | 0.6% |
| y | −0.004640 | −0.004654 | 0.3% |
| z | +0.006867 | +0.006873 | 0.1% |

r(L)/L² = 0 to 3.4e-19 (vertex B vanishes by symmetry); q_+ = q_- at all
printed digits, as the leading-order theory requires.

## Failure log (summary; full detail in RUN_LOG.md)

OOM kills in this ~8 GB environment, all from the frozen runner's internal
source series + spline stack (∝ nt·N³) plus 2N-padded transients, never
from the point samplers: gate-2534 N=48/nt=25 (twice), gate-2535 N=64/nt=17
(twice), Jacobi nt=101 (twice), n64_lite first attempt (concurrent with
another job). Mitigations applied without changing any truncation: nt
48→17 at N=48, Jacobi nt 101→49, N=64 metric side via the nt=9 lite run
(temporal error bounded by the nt17/25/49 spread), strict serialization of
heavy jobs. A first Jacobi field run also contained an assembly bug in the
RAY evaluator only (missing transposed g_0i second-derivative components);
it was caught by the vertex cross-check against gate 2534, fixed, and
rerun — the buggy outputs were discarded and are not in this payload. The
gate-2534/2535 evaluator was unaffected (its identities hold at machine
precision in the full evaluation).

## Audit handoff note

Independent reproducer path: run `code/run_gate2534.py n32`,
`code/run_gate2535.py n32`, `code/controls_jacobi.py`, `code/jacobi.py bg
field` from a copy of this payload with `src/` on the path (the drivers
expect `../src` and `../outputs` relative to `code/`); compare against the
deposited outputs/*.json. Headline claims to check: (1) parent-row
equivalence 0.0; (2) full-mode identity floors ≤ ~1e-15 and the corrected
odd identity ≤ 1e-16; (3) source reconstruction vs the gate-2533 retained
table ≤ 3.3e-16; (4) Q metric-vs-source ≤ 1.3e-9 at N ≤ 32; (5) Jacobi
intercepts vs local q_even ≤ 0.6%. No claim in this return certifies the
Einstein equations beyond the matched Maxwell-sector perturbation
comparison stated above; no selector, no G.
