# Cone Derivation Ledger v15.2298 — Sandbox: Dbar_{a,theta} theta-hunt — gate passed, density obstruction reproduced, low gammas pinned at lambda = 0

**Timestamp:** 2026-12-09 (EST, afternoon).
**Lane:** Sandbox (little Euler).
**Parents:** Suzuki arXiv:2606.09096 v3 (Thm 1.5, Cor 1.6, §7.8) and Kim et al. arXiv:2607.24830 (R7, R8) as read in the sandbox deep-read `20260930-divisor-tension/suzuki_v3_kim_read_comparison.md`; the Oct 1 boundary-triplet plan Jeremy greenlit (direction 4′ of that read), never run until now.
**Status:** Sandbox run `20261209-dbar-theta-hunt`, run at Jeremy's instruction ("lets run them all in the order you laid out" — run 1 of 5). RESULTS.md governs wording.

## Question

Suzuki's Hilbert–Pólya candidate is the family Dbar_{a,theta} — self-adjoint extensions of i d/dx on the form-completion H(T_a), T_a = A_a − lambda — whose eigenvalues are the zeros of the characteristic function W(a,theta;z), all real unconditionally (Thm 1.5). Cor 1.6 conjectures a choice theta(a) (with lambda, phi) making e^{phi}W → xi/(xi+xi') (v3 target) as a → infinity. Kim's Paley–Wiener constraint: W has exponential type a, zero density a/pi, so theta(a) would have to cancel a density-a/pi zero set down to density log T/2pi; Kim found no such theta(a). The three operators are kept separate throughout: A_a (positivity) ≠ Dbar_{a,theta} (H–P candidate) ≠ the spring.

## Build [N]

Independent FEM build (P1, Kim's assembly of A_a; v± via Kim R8's reduction (Q − lambda M)c± = load of e^{±x}). Validation: screw function from Suzuki (1.3) reproduces c1 = 0.707546 (Suzuki's A), c2 = −7/8 exactly, and the t = 12 threefold cancellation (total g(12) = −0.0292; Kim −0.029); lambda_1 aperture fit mu_1 = 0.2298, d_1 = +3.391 (Kim: 0.2347, +3.38227 — the anomalous k=1 aperture slope reproduced); lambda_1(0.35) = 1.1774e-3 (gauge/Kim 1.198e-3); R1 ladder at a = 0.1 to ≤ 2.8e-2. Two defects found and fixed in-run: (1) the float64 second difference of the kernel antiderivative G2 cancels catastrophically for mesh h <~ 1.25e-4 — element-pair integrals must be formed in 80-bit longdouble; (2) a rise/fall swap in the e^{±x} load vector, caught by an mpmath hat-integral check. The v3 kernel-sign flag (read note I.5(8)) is bypassed, not resolved: Kim's reduction uses the FEM matrices of T_a directly.

## Gate (i) [N]: all zeros of W real — PASS

Argument principle on [−40,40]×[−2,2] vs the real-axis count: MATCH in all 10 gated configurations (a ∈ {0.5, 1.0, 2.0}, lambda ∈ {0, −0.5}, theta ∈ {0.7, pi}). One counting subtlety repaired in-run: for generic theta the spectrum is not symmetric under z → −z (reflection maps theta → −theta); at theta = 0.7 the half-axes differ by exactly one zero in every case (e.g. 6 positive + 5 negative = 11 = rectangle count at a = 0.5). Counted correctly, every zero in the box is real — Thm 1.5 confirmed in an independent build. No non-real zero appeared; the build proceeded.

## Hunt (ii) [N]: no theta dents the density — FALSE as posed

24 theta values × five (a, lambda) cases, zeros in (0, 60]: counts and mean spacing are theta-invariant up to boundary effects (counts 8–10 / 18–19 / 18–19 / 35–38 / 38–39; mean spacing vs pi/a within 3% in every case). No theta(a) on the grid moves the density from a/pi toward log T/2pi. Kim's Paley–Wiener obstruction is reproduced quantitatively in our own build, not merely cited. Shifted families (lambda = −0.5) stay comparatively rigid (adjacent-ratio r mean 0.748 at a = 1, 0.730 at a = 2; zeta r = 0.612).

## Contact (iii) [N]: the low gammas are already in the zero set at lambda = 0 — pinned, theta-invariant; the obstruction is the surplus

At (a = 1.0, lambda = 0), for EVERY theta on the grid, W's zero set contains a zero within 1.5e-3 of each of gamma_1..gamma_6 (worst case over theta: gamma_1: 1.0e-4; gamma_2: 4.4e-4; gamma_3: 7.9e-4; gamma_4: 6.0e-4; gamma_5: 2.7e-4; gamma_6: 1.5e-3), while the remaining zeros circulate with theta (median displacement ≈ one full spacing). Mechanism identified: the pinned zeros are near-zeros of V_+ itself — |V_+(gamma_k)|/median|V_+| ≤ 3.7e-3 for k ≤ 8 at (1.0, 0) — and W(gamma) ≈ 0 for all theta follows since V_-(z) = conj(V_+(z)) on the real axis. Controls: at lambda = −0.5 the ratios are ≥ 0.09 and no pinning occurs (gamma distances over theta reach ~1.0); at (a = 0.5, lambda = 0) pinning is partial (gamma_1 only: ratio 0.073; zero within 0.073 of gamma_1 at every theta). At theta = pi (Suzuki's §7.8 choice) the (1.0, 0) zero set reads 3.3199, 6.6533, 10.0321, 14.1348, 16.3024, 21.0225, 22.8832, 25.0103, … — gamma_1, gamma_2, gamma_3 in place to ≤ 6e-4, interleaved with non-gamma zeros.

So the finite-a failure of (1.12) is located precisely: at lambda = 0 the zeros of W do not fail to see the gammas — the first several are present, theta-invariantly, at 1e-3 accuracy already at a = 1. What cannot be shed is the ~50% surplus of non-gamma zeros (18–19 vs 12 gammas in (0, 60] at a = 1) carrying all the theta-motion. The density obstruction (ii) and the gamma contact (iii) are facts about two disjoint parts of the same zero set. [I: the pinning is the finite-a shadow of ground-state dominance — at lambda = 0, v_+ is dominated by A_a's near-null ground state, whose transform is the CCM/Suzuki approximant to xi; the identification rests on the lambda-contrast and the |V_+| vanishing, not on a separate spectral decomposition.]

## Caveats

FEM lambda_1 at working resolution is slightly negative at a ∈ {0.5, 1.0} (true lambda_1 positive but below resolution — Kim R7); the (a = 2, lambda = 0) case is artifact-dominated and used only as contrast. The contact claim rests on (a ≤ 1, lambda = 0) with lambda = −0.5 controls and is validated a posteriori by the gamma-matches (an artifact vector does not vanish at gamma_1..gamma_8 to 1e-3). The gammas are external inputs (mpmath), used as targets. (1.12) remains unproved; per Suzuki v3's own circularity note it is not advanced by this run. What the run adds: the theta(a) search space at finite a is now measured, and the zero set at lambda = 0 is separated into a pinned gamma component and a circulating lattice component, with the obstruction assigned entirely to the second.

## Scope

`G_derived = false`; `selector_status = UNCHANGED`; no gate moved. No C4/C16, no RH claim.

## Verification

Payload `research-notes/payloads/sandbox_dbar_theta_hunt_v15_2298/`:
- `RESULTS.md` (governing wording) — SHA-256 fd35e25573127b592891786030656668504863b2756334e74ec39c00652432db
- `screw.py` — 898404fc1d0ac196b9b5f6948aefe58dfb75a900351ccdc04ca6e8ac7a1837a2; `fem.py` — 2b44768b9e388370b2240d088e8bd37995a0e41bccfd2ac0f1a217c541b77bd6; `wfun.py` — e10e2e132815a3406029320d3351bc4fcfbdc5e871064935901e81aa5eb6a101
- `validate_screw.py` — 2283b73b0d2772c0f99761bb9513fa18e9b7401da2dfa0706228c2026eaf3989; `validate_fem.py` — a4bc41d32325902e795419f96960bc4f49da8e7b95e00d8b1a2d816d11792370; `validate_w.py` — 564b6f36f571b02bc14c4d1412b01ed795edf7e8e8d405c24c1aa0243041a6f6
- `sweep.py` — 53d089f2721463e5cffab355294a4961be37f941b5adbbaae831aaffee1cafd1; `analysis.py` — cab3fc8d9c93a607e827242bcfab881916cf580e71f36f86f201f5a4e8af1016; `analysis2.py` — 857f9d53546598c3dcdd0791945a35bd053b1497fd39449013df4e7adbf76a74; `theta_motion.py` — 3e9e0a6131e9e4adfa935088dbf4185063aae17d91e71de8122de956b1c8a80f; `vplus_ratios.py` — 78c741f979e3175e1eeee585d1fbd48825770ca5055cc1638dd3b5dd2bc861b0; `make_fig.py` — fc9a8f12ee04d01ceb214264981371c2574ca53029bf042775b359c5ee16184f
- Outputs: `output.txt` — 1c0ba1cc952714c184d6a310c4c41199a154ddc92896d220463bb850c6efeac0; `validate_fem_output.txt` — 9b5ab0d55a961ca6a2f0952b2bc7d3e7674640160d9948f01002678c0743a99e; `sweep_output.txt` — 32fd0144840f6d70c6373432b130cfce2b1ff84cb7787d9f4ba381957d633eac; `analysis_output.txt` — c31cd40d6b805ff22b3efc7e11bb2b1cc98b2e99d5749a3f8e5ab7c4d869ff0b; `analysis2_output.txt` — 39bf8cdc1d2256df74d258fb28fd44e20c3d6cc855a84393e5ca775279540abd; `theta_motion_output.txt` — e0dc640f77f7ae391654c456488d46cd563570a9b75245fa132e63b6eaab5f64; `vplus_ratios_output.txt` — 2ff8f932512d3ac2ad55c86ff0d73ca0332ac1b7154b5cffad5e90906e272513; `sweep_results.json` — 9cd9d307cbb5461af24b4ffc7580c338616dda9c3b2346ecbb16d56972c22415; `analysis_summary_part2.json` — 20b00702f72f3ed77687a7c50b44c60692a19f48daa79dc576eb6d53674d81be

Figure (sandbox-local, not in payload): `dbar_theta_hunt.png` in the run folder — (a) zeros of W(a, pi; z) at lambda = 0 vs the zeta ordinates; (b) gamma-pinning audit at a = 1: max distance from gamma_1..gamma_6 to the nearest zero vs theta, lambda = 0 (pinned ≤ 1.5e-3) vs lambda = −0.5 control (~1.0 excursions).

## Disposition

Clean split verdict. The build gate passed (Thm 1.5 reality, independently). The hunt's stated target — a theta(a) producing zeta-like spacing at zeta-like density — is FALSE at finite a, with Kim's density obstruction reproduced in our own build. And the contact with the v3 target is real but partial in a newly precise way: at lambda = 0 the gamma component of the zero set is already present and theta-invariant at a = 1; the entire obstruction lives in the circulating surplus. Any future attack on Cor 1.6 from this side has to delete surplus zeros, not find gammas.
