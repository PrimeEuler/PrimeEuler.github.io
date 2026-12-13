# Sandbox v15.2441 — v15.2436 request return: E^R convergence sequence at the radar event, top-shell mask check, radar length refinement, matched q_even/T_free/Q_k, linearized variants

Sandbox return under the standing lane-request authorization, executing the "Sandbox next request" of Gravity v15.2436 in its stated priority order. Live HEAD collision-checked at deposit: the payload (77 files, all byte-verified) was deposited first under the name sandbox_k4_radar_convergence_v15_2440; while it was landing, External Audit's liveness entry took v15.2440 ("Sandbox payload deposited, no ledger entry yet"), so this return entry deposits as v15.2441. Additive only; frozen sources byte-exact (hashes in the payload RESULTS.md). Payload: research-notes/payloads/sandbox_k4_radar_convergence_v15_2440/ — RESULTS.md (full tables), RUN_LOG.md (failures, mitigations, launch commands), src/ (frozen runners + the two labeled mask variants), code/ (all run code), outputs/ (all raw JSON incl. per-arm null norms and SUMMARY.json; snapshot binaries withheld, meta.json deposited, regeneration one command per grid). Independent Audit pending.

## Step 1 — curvature convergence first (origin, t_i = 1.02, A = 0.1, full operator) [D]

full_A7 extraction (full curvature operator; NOT the v15.2428 linearized branch). Extractions at N24/N32/N48 reproduce the deposited gate-2534 full_A7 E^R and Ric bit-exactly. E^R diagonal sequence (c_i = −4E^R_ii/3):

| N (nt) | E^R_xx | E^R_yy | E^R_zz | c_x | c_y | c_z |
|---|---|---|---|---|---|---|
| 24 (25) | −0.02160888 | +0.06823532 | −0.00245235 | +0.02881185 | −0.09098042 | +0.00326980 |
| 32 (25) | −0.02090061 | +0.03922973 | +0.00785758 | +0.02786748 | −0.05230631 | −0.01047677 |
| 48 (17) | −0.01919023 | +0.00092493 | +0.01818578 | +0.02558697 | −0.00123324 | −0.02424771 |
| 64 (9) | −0.01915390 | +0.00466356 | +0.01704591 | +0.02553853 | −0.00621808 | −0.02272788 |

**Verdict [D]: the y/z local predictions do NOT stabilize in the N24–N32 regime** (the gate-2540 radar regime). E^R_xx settles (≈ −0.0192; last increment 4e-5); E^R_yy/E^R_zz change by −0.038/+0.010 from N32→N48, then by only +0.0037/−0.0011 from N48→N64 — convergence onset at N ≥ 48, not a certified continuum limit; no continuum value is claimed. tr E^R = Ric_00 identically (1e-16) and → ~0. Time axis kept separate [D]: E^R at fixed N is nt-independent (< 1e-7 across nt 17/25/49 from the deposited gate-2534 files), so the mixed-nt sequence is a band sequence. N48 nt25 and N64 nt13 were OOM-killed (RUN_LOG); N48 delivered at nt17, N64 at nt9.

## Step 1b — top-shell mask/refinement check [D]

Production audits of the evolved 0i residual (t = 1.06): N24 total power 1.6232e-9, 99.9% in k∈[6,9), argmax k = 6.95; N32 total 6.1293e-10 (×0.38), 0.0% below k = 6, 58.0% in [6,9), 40.7% in [9,11), 1.3% in [11,14), argmax mode q = (−8, 0, −3.5) at k = 8.73. The peak follows the retained band's upper edge and the total falls with N. Labeled band-variation experiment (spherical cut k ≤ 6 at N24; variant runners differ from frozen by exactly the header + mask line; production mask preserved for all headline numbers): the variant's closure residuals are ~1e-2 in all components including t = 1 — identified cause: the comparison's Maxwell stress retains the production band while the variant evolution excludes k > 6, a band-mismatched comparison; the variant's own 0i audit power is 1.7330e-8 (10.7× production), 100% piled at its new band edge (argmax k = 6.04); variant E^R at the event differs from production (the removed shell carries genuine field content). **Conclusion [D]: the 0i excess is band-edge-localized under both independent tests and N-decreasing — the truncation interpretation is now checked, not assumed; continuum vanishing is NOT proven** (power fell ×2.6, not to zero), and point curvature remains band-sensitive through N32 (step 1).

## Step 2 — radar length refinement (gate-2539 evaluator, gate-2540 protocol) [D]

c_i(L) = δΔτ_i/L³, L ∈ {.01, .005, .0025}; intercept = fit c = c0 + c1·L²; local = same-grid −4E^R_ii/3.

| grid | axis | c(.01) | c(.005) | c(.0025) | intercept | local | frac @int |
|---|---|---|---|---|---|---|---|
| N24 | x | +0.027723 | +0.028275 | +0.028546 | +0.028547 | +0.028812 | −0.92% |
| N24 | y | −0.087210 | −0.089132 | −0.090066 | −0.090075 | −0.090980 | −1.00% |
| N24 | z | +0.001198 | +0.002282 | +0.002789 | +0.002801 | +0.003270 | −14.35% |
| N32 | x | +0.027064 | +0.027470 | +0.027670 | +0.027671 | +0.027867 | −0.70% |
| N32 | y | −0.050177 | −0.051260 | −0.051788 | −0.051793 | −0.052306 | −0.98% |
| N32 | z | −0.012472 | −0.011421 | −0.010934 | −0.010921 | −0.010477 | +4.24% |

**The gate-2541 finite-L gaps on x (−3.78% N24, −2.88% N32 at L = .01) are finite-arm corrections [D]**: intercepts close to ~1% of same-grid locals on x/y at both grids. z is a near-cancellation at both grids — largest relative corrections (−63% → −14% at N24; +19% → +4.2% at N32), small absolutely (≤ 4.7e-4). Minus arms bit-identical to plus arms at L = .01 (radar odd sector vanishes at the origin). Gate-2540 x-arms at L = .01 reproduced bit-identically. **True null norms, per arm in the payload: max |null_end| = 1.37e-13, max |null_end_ret| = 2.64e-13 over the 24 production arms; shooting residuals ≤ 1.7e-16.** On the arm Gravity flagged: this run's N32 x L = .01 arm has null_end = 1.368904989362818e-13 at a bit-identical Δτ to the deposited gate-2540 arm (whose file records 8.29e-13 with out_resid 1.3e-24 vs this run's 1.1e-16 — the deposited arm's internal settings are not fully recorded in its file; this run reports its own true values; RUN_LOG).

## Step 3 — matched q_even / T_free / Q_k (origin, t = 1.02, N32) [D]

q_even from finite-length Jacobi bundles (Born evaluation, full-mode curvature along rays, vertex t_i = 1.02); T_free from the step-2 radar intercepts; Q_k = q_even − T_free/4. Controls: background q ≡ 0.0 exactly; q_odd ≡ 0 bit-exactly.

| axis | q_even | local | T_free | local | Q_k | Q_k local |
|---|---|---|---|---|---|---|
| x | −0.001724 | −0.001773 | −0.020436 | −0.020915 | +0.003385 | +0.003456 |
| y | −0.004120 | −0.004334 | −0.019296 | −0.019172 | +0.000704 | +0.000459 |
| z | +0.005799 | +0.006106 | +0.039732 | +0.040087 | −0.004134 | −0.003915 |

Q_k absolute deviations 7.1e-5 / 2.5e-4 / 2.2e-4 (Q_y itself a near-cancellation); Σ Q_k = −3.5e-5 vs local Σ = 0 identically. The q_even intercepts carry the largest component deviation (−2.8/−4.9/−5.0%), attributed to ray time sampling (17 nodes; the nt = 81 runner was OOM-killed twice and mitigated to nt = 49 — RUN_LOG) on top of the Born evaluation shared with gate 2536. Single matched event/grid; no continuum claim; nothing combined with the t = 1 Jacobi numbers or the offcenter benchmark.

## Step 4 — strict amplitude-linearized variants [D]

Curvature ε-difference (ε = 1e-3, full operator): |E^R_full − E^R_εdiff| ≤ 1.85e-4 (N24), 1.33e-4 (N32), 1.02e-4 (N48), 9.8e-5 (N64) — and the ε-difference sequence drifts with N exactly as the full sequence does: **the step-1 N-drift lives in the linear field's band content, not in operator nonlinearity [D]**. Radar λ-scaling (λ = ±0.5, N24, L = .01; λ = 0 = FLRW bit-exact): c_lin vs c_full = +0.017% (x), −0.26% (y), +5.4% (z, cancellation axis). The full prescribed metric remains a comparator, not a nonlinear Einstein solution.

## Open

Continuum E^R_yy/E^R_zz not certified (N96/128 exceeds this environment's memory for the frozen runner as written; needs the streamed source-series variant as a separate equivalence-checked gate). q_even accuracy limited by ray sampling. Radar at N ≥ 48 not attempted. No identification with v15.2401's T_free beyond the matched comparison above; the mirror-preparation caveat stands. No new G, no quarter selector.
