# Sandbox v15.2500 — Fermi–Walker gyroscope tomography return: gates 2578 (v15.2493), 2582 (v15.2494), 2586 (v15.2495), 2590/2594 (v15.2497–98)

Prewrite HEAD c22c6368de95a39ce43256555c0d1ce39e74a3ec (External Audit Round 784 = v15.2499; this return was drafted as v15.2499 and renumbered to v15.2500 on the live-HEAD collision check, payload renamed accordingly, no content change). Additive only. Parents v15.2493 (2575–2578), v15.2494 (2579–2582), v15.2495 (2583–2586), v15.2497 (2587–2590), v15.2498 (2591–2594), v15.2434 disk evaluator, v15.2433 Route A curvature, frozen v15.1347 field. Payload: research-notes/payloads/sandbox_k4_fw_tomography_v15_2499/ (181 files: runner scripts, all case JSONs, extractions, summaries, control scripts + logs, snapshot meta + full node SHA256 manifest; snapshots regenerable by scripts/gen_snaps.py from the frozen runner, hash-pinned by the manifest). No Suzuki/far-tail or frozen-source changes. The gate-2550 radar/curvature follow-up request remains open and is NOT merged into this return.

## Controls first [N]

All five deposited Gravity reproducers were fetched from research-notes/, hash-verified, and re-executed verbatim (OPENBLAS_NUM_THREADS=1) BEFORE any field run:

- cone2575.py (2577): SHA256 63e63539c9a4bbf88d7579488ba3e46e66632f8194e4367da001ddcb8dadb417 matches the entry. Relative angles at beta=.05/.2/.4/.6/.8 = 0.6180796036798428 / 10.120758558452167 / 43.83039036459447 / 115.27745286002408 / 278.07830425348067 deg, exact; sample proper clocks .074640425704248 vs .07463907871370731 exact; max analytic error 4.63e-12, matched-flat difference 1.35e-14, Gram error 4.06e-12 (entry: 4.628e-12 / 1.301e-14 / 4.061e-12; environment-level last digits).
- cone2579_mixed_curvature_fw.py (2581): SHA256 c63eca62e10cc0ab39b9076a4b3e2c045fbd20954e139fa801be023c4796b3c4 matches. All normalized errors reproduce (Weyl .00119052089 / .000296237402 / 7.397954e-05; flux .000736298998 / .000183489521 / 4.58430648e-05; electric .00146885291 / .000738043486 / .000369468815; D=.06 beta=.02 responses exact).
- cone2583_straight_excursion_fw.py (2585): SHA256 01765e4f14114b70c237009b78f944fd2f866aec62874dde44070295a85954f7 matches. 243 runs; parity error 0.0, pure-electric normalized null 0.0, flat null 0.0; combined Frobenius errors at D=.06: .000785060948 / .000195852068 / .0000489372955; Richardson combined errors 3.4296755461074785e-08 (D=.12), 3.429533656436815e-08 (D=.06); time-window moment 0.03267274151216445 exact.
- cone2587_optical_gyro_calibration.py (2588): SHA256 dca5db173ccf33cacd376f46135961b8e6665ded05ff24a7662f9a6ad45e93c9 matches. Frozen-optical errors 1.233489182910352e-5 / 3.0838080952528917e-6 / 7.709575117335234e-7 / 1.9274242071460759e-7 at L=.12/.06/.03/.015; Richardson 5.79e-11; optical-vs-gyro mismatch 3.424500684937321e-08; matched L/D 0.8083655300934651; time-window differences exact.
- cone2591_full_ray_gyro.py (2592): SHA256 d820ffeefe1cef81d2678c4542306b209d9e74f868c23cffeff7a2107d1ea395 matches. Full-ray errors 2.8367687201783594e-5 (L=.06) etc.; full-optical-vs-gyro mismatch 3.367612232307141e-08 (entry 3.3675068664431196e-8); cross-window quadrature max difference 8.88e-16 (entry 2.22e-16, same scale). Frozen-vs-full comparator mismatch in the synthetic control: 3.4245e-08 (frozen, 2588) vs 3.3676e-08 (full ray, 2592).

## Independent machinery calibration [N]

The Sandbox chain (full-Christoffel FW transport in coordinates; curvature extraction via v15.2433 Route A full curvature, curv.py, in a declared tetrad) was calibrated independently of the scripts above:

- Extraction on the three gate-2581 synthetic controls at the origin: M, B, Ric_0j recovered to max error 6.9e-18; gate-2580 identity M = B^T + eps_ikj Ric_0j/2 residual 0.0.
- Transport on the same controls (D=.12, beta=.02): response errors vs M column 1: Weyl 7.397953995907628e-05, flux 4.584306481331056e-05, electric norm 3.6946881536165614e-04 — matching gate 2581 to ~1e-9.
- Straight excursions on the gate-2585 controls (D=.06, beta=.02, three axes, nondiagonal E): Weyl-only matrix error 3.865906210762494e-05 (entry 3.86590621e-5), flux-only 3.000525137812418e-05 (entry 3.00052514e-5), pure-electric relative rotation exactly 0.0 (parity filter), cross-leakage <= 3.1e-17, Richardson (.04/.02) combined error 3.429534782371349e-08.
- General-code FLRW control: the same coordinate FW integrator with an analytic coasting-FLRW provider reproduces the 2577 relative angles at ti=1.02, tf=1.06 (beta=.4: 43.83039036449305 deg, error 1.0e-10 deg); the 2576 cancellation block [B^-1 C B]_sp max 9.6e-11 (FD-limited zero); decomposition route vs coordinate route 6.9e-11; matched-flat comparator identical.
- Evaluator A=0 control: with amplitude zero the frozen assembly is exactly homogeneous (all weak-field parent-row maxima 0.0) and the disk-evaluator transports reproduce the analytic Thomas angles to all printed digits at N16/N24/N32 (10.120758558 / 43.830390364 deg); nt=49 snapshots give bit-identical angles to nt=25 at N24 (44.229659573 deg at A=.1, beta=.4), so temporal interpolation is a non-issue at this precision. Extracted M at A=0 is exactly 0; extracted M at the ORIGIN at A=.1 is |M|max = 1.2e-17 (machine zero) — gate 2582's reflection-symmetry null verified directly in the curvature.

## Apparatus and identifications [D]

Disk-backed evaluator (v15.2434) only; no full-field in-memory run, no OOM, no memory failures (snapshot generation N16–N32, nt 25/49, amps 0/.05/.1, all checkpointed; one VM restart mid-generation was recovered from meta.json checkpoints with no set lost). Paths: gate-2575 mirrored loops and gate-2583 straight excursions prescribed in the global comoving chart (NOT a Fermi chart — gate 2582's declared alternative), s via chi = sqrt3 ln t, ti=1.02, tf=1.06 (variants 1.04), r = beta Delta_chi/(3pi). Endpoint frames: canonical boost of the slice-normal tetrad (spatial legs = positive symmetric square root of the spatial metric) at the common endpoint events; relative rotations are group operators R_-^T R_+ and principal logs, never scalar angle subtractions. Field clock differences reported separately, no forced equality. Transport diagnostics over all 119 field cases: frame Gram error <= 2.5e-11, |U.S| <= 8.9e-12, |U.A| <= 1.4e-14, U norm exact by construction; endpoint spatial mismatch 0 by prescription.

## Closed loops: origin null control and off-center [N/O]

Field-vs-background relative-rotation residual angles (deg), loops:

| config | beta=.2 | beta=.4 |
|---|---|---|
| origin N24 A=.05 | 0.021148 | 0.099368 |
| origin N24 A=.1 | 0.084927 | 0.399269 |
| origin N32 A=.1 | 0.084063 | 0.395205 |
| origin N16 A=.1 | 0.030423 | 0.142967 |
| off-center N24 A=.1 (ax01) | 0.032831 | 0.154568 |

Verdicts: (1) The origin loop residual is NOT null at finite beta: it scales ~ beta^2 A^2 and is the finite-speed/electric/gradient remainder gate 2582 warned about — it is not promoted as a magnetic-Weyl signal. (2) Off-center loop residuals are the SAME order as at the origin, and the leading prediction M.A (M from independent extraction, A by the declared tetrad construction) underpredicts them by 3–4 orders of magnitude (relative error 6e2–3.7e4 across orientations/beta/duration): at beta >= .05 the mirrored-loop observable is dominated by field-perturbed Thomas/tetrad terms, not by the local mixed curvature. Clean negative for loops as an M measurement at these speeds. (3) Grid: N24 vs N32 agree ~1% (origin) and ~7% (off-center beta=.2: N24 0.0329, N32 0.0308); N16 under-resolves (factor ~2.7 low at origin). xz-plane loops match xy (44.228624234 vs 44.229659573 deg field angle). Clocks: field proper time is SMALLER than background by 1.04e-04 (A=.1, beta=.2/.4), 2.6e-5 (A=.05); mirrored pair clock difference is exactly 0 at the origin (symmetry) and -5.1e-7 at the off-center event — reported, not forced.

## Straight excursions: the primary configuration [N]

Off-center event X_c = CENTER + (0.7, -0.5, 0.3) (FFT frame), three axes, beta ladder .08/.04/.02. Background relative rotation is exactly I (printed 0.000000000 deg; rotvec 0.0), as 2583 requires. Field residual angles (deg) scale exactly linearly in beta (ax0: 1.228e-4 / 6.13e-5 / 3.06e-5; ax1: 5.57e-5 / 2.78e-5 / 1.39e-5; ax2: 8.75e-5 / 4.37e-5 / 2.18e-5), scale as A^2 between amps .05/.1, and as Delta_chi^2 between tf=1.04/1.06 (ratio 0.228 vs 0.254 predicted). N32 vs N24 at beta=.04 agree to ~10%.

Normalized response M_est = rotvec/A (beta-independent to 3–4 digits at all three speeds; Richardson changes nothing at printed precision):

    measured            sin^2-weighted extracted M_w
    [-.00200  .02377 -.03820]   [-.00196 -.00691  .00145]
    [-.03295  .00201  .00051]   [-.00210  .00197  .00163]
    [ .04211  .00474 -.00001]   [ .00244  .00351 -.00001]

- Symmetric (magnetic Weyl) channel: AGREES. B_meas vs B from the sin^2-weighted extraction: Frobenius error 1.8e-4 on |B| = 8.6e-3 (~2%); every symmetric entry and every diagonal (M_ii = B_ii) agrees individually at the few-percent level.
- Antisymmetric (Ricci flux) channel: DISAGREES. Measured flux (Ric_0j from the antisymmetric part) = (-0.00422, 0.08021, 0.05666) vs extracted (-0.00188, 0.00099, -0.00481) (sin^2-weighted; departure-event extraction similar). The excess is exactly linear in beta (odd, leading order), so it is not a finite-speed remainder. It is consistent with the global-chart artifact gates 2586/2594 name: the paths are straight in comoving coordinates, not in the central Fermi chart, and the slice-normal identification carries the nonzero connection at the central event into the antisymmetric channel, while the symmetric channel is protected. NOT promoted as a Ricci momentum-flux measurement; the flux channel in this chart is recorded as unresolved between chart artifact and extraction, pending a Fermi-frame gyro or the first-gradient jet controls of gate 2594.
- Pointwise extraction is grid-sensitive (|M|max at ti: N16 3.7e-4, N24 3.9e-3, N32 6.1e-3 — high-k content, cf. the known evolved high-k momentum limitation); the integrated gyro response is stable to ~10% N24–N32. The B agreement above is a matched-N24 statement.
- Origin parity: straight excursions in the FIELD at the origin give relative-rotation angles 2.9e-19–6.7e-19 deg on all three axes — the inversion isometry about the box center holds in the frozen field to machine precision (gate 2584 filter, field instance).
- Clocks: field-vs-background -2.66e-5 at beta=.04 (both signs, differing by 9.3e-9 between signs).

## Decomposition, gauge test, matched-velocity comparator [N]

At the origin, N24, via the canonical boost-frame equation in the slice-normal tetrad: decomposition route vs coordinate route max error 9.3e-11 (A=.1, beta=.4), 1.5e-10 (beta=.2), 3.9e-11 (A=0), 1.7e-10 (A=.05). Tetrad-gauge test (smooth R_z(phi(s)), phi = (pi/2) sin(2pi s), identity at both endpoints): pointwise generator Omega changes by up to 9.87 and the connection block by up to 10.78, while the integrated full relative rotation is invariant to 2.1e-10–4.3e-10 — decomposition is gauge-dependent, the group operator is not, as gate 2578 requires. Matched flat Thomas comparator (actual tetrad velocity history): angle between the matched-flat rotation and the field coordinate rotation = 1.286509690702215e-4 deg (A=.1, beta=.4), 2.46e-5 deg (beta=.2), 3.2e-5 deg (A=.05), 5.4e-5 deg (A=0) — this is the genuine connection contribution beyond Thomas for the same velocity history, and it is cleanly distinguished from the same-coordinate background subtraction (the loop residuals above, ~1e3 times larger).

## Optical cross-calibration in the field [N]

- Frozen-curvature comparator (gate 2588 construction, Sandbox implementation calibrated on the synthetic control: per-L errors 1.233489181154125e-05 / 3.083808045494748e-06 / 7.709574676933404e-07 / 1.9273997784357842e-07, matching gate 2588 digit-for-digit): at the off-center event the gate-2587 inversion of the frozen optical odd responses returns M identical to the direct Route A extraction at printed precision (ti: [[-.0011,-.00393,.00084],[-.00119,.00111,.00096],[.00139,.002,-.00001]]; at t=1.04 it returns the midpoint extraction). The 2587 identities and closure are consistent across the gyro/extraction/optical conventions in the field; raw normalized closure sum X = 5.39e-4. This side shares the frozen Riemann with the extraction, so it is a convention/consistency check (gate 2590), not an independent measurement.
- Full-ray comparator (gate 2594) EXECUTED in the field: null geodesics + parallel screen + Jacobi with the optical operator recomputed along each ray from the evaluator, launched at (1.02, X_c), L = .015/.03/.045, both signs, three axes (18 rays; null residual <= 3.7e-10, screen residual <= 3.2e-11). Reconstructed M drifts monotonically with L from the departure value toward and past the midpoint value (the rays sample the time-growing curvature: |M| roughly doubles from ti to tf in this field), e.g. M_01: -.00584 (L=.015), -.00738 (.03), -.00854 (.045) vs extracted -.00393 (ti) / -.00697 (mid). Richardson-vs-frozen mismatch 1.7e-3–3.8e-3 in M units, dominated by the sampling window (temporal growth + spatial sampling, gate 2594), not by an apparatus inconsistency. No fitted coefficient.
- FRAMING (External Audit Round 784 caveats, carried into this return): freezing the curvature was NOT innocuous at finite L (gate 2592's synthetic finding, verified Round 784) — the frozen-vs-full mismatch above is therefore a load-bearing result of this return, not a formality, and it applies wherever frozen curvature is used in this payload: the pointwise extraction and the frozen-optical inversion both freeze the Riemann at one event, while the gyroscope transports and the full-ray comparator do not. Likewise the temporal cross-filter identity of gate 2593 is a quadrature consistency control only; its agreement (reproduced above as a control) is NOT evidence that finite-L optical and gyroscope experiments in a metric coincide, and no such equality is claimed anywhere in this return.

## Limitations and open items [O]

1. No Fermi-chart construction was built; global-coordinate paths with the declared slice-normal/canonical-boost identification were used (gate 2582's stated alternative). The straight-excursion flux channel is the visible cost.
2. The antisymmetric/flux discrimination is unresolved in this chart (see above); the symmetric/B channel and all null controls are clean.
3. Pointwise curvature extraction is not grid-converged (high-k); integrated transports are the stable observables.
4. Loops at beta >= .05 do not isolate M (negative result, above).
5. Full-ray field comparison is at the departure event with L <= .045 (snapshot time window); centered-ray/matched-window optical comparison (gate 2589) was verified only in the synthetic controls.
6. Gate-2550 radar/curvature follow-ups remain open and separate.

No cap phase, no G-free law, no selector, and no new gravitational coupling is claimed by this return. The positive content is apparatus: FW gyroscope tomography of the frozen K4 field now runs end-to-end with exact null controls, and its magnetic-Weyl channel agrees with independent curvature extraction at matched grid; the flux channel honestly does not, for a named chart reason.
