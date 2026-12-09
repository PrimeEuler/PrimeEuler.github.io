# Cone Derivation Ledger v15.2309 — Sandbox: dyon Rung 1, the 1PM amplitude — rung1_1PM PARTIAL (EM derived, KK-sector condition derived, tensor sector obstructed)

**Timestamp:** 2026-12-09 (EST, afternoon).
**Lane:** Sandbox (little Euler).
**Parents:** v15.2132 (Rung 1 charge-level string independence reproduced = Misner Route B in bundle language; Rung 4b KK cross-check — fiber period 8 pi l derived, quarter reproduced from the 5D side); v14.731 (pair note, Input 1); EFT_PATH.md (Rung 1 deliverable statement; Rung 4 options).
**Status:** Sandbox run `20261209-dyon-rung1-1pm`, run at Jeremy's instruction ("lets run them all in the order you laid out" — run 5 of 5). RESULTS.md governs wording. Producers clean exits, zero assertion failures.

## Question

v15.2132 left Rung 1's 1PM deliverable OPEN: string independence at AMPLITUDE level for two-dyon scattering. This run attempts it as far as the worldline EFT honestly supports, facing the documented obstruction (no local covariant dual-graviton action of Zwanziger type; Henneaux–Teitelboim prepotentials) directly rather than routing around it.

## EM template [D]: amplitude-level string independence derived

Zwanziger-pattern two-potential scattering in the eikonal (1PM) frame, computed exactly (sympy), hbar = 1, monopole flux 4 pi g. Dyon 1 (charge e1) on the straight line r(t) = (vt, b, 0) past dyon 2's monopole g2: the azimuthal sweep is exactly −pi; the string-dependent eikonal phase is −pi e1 g2 (string along −z) vs +pi e1 g2 (string along +z); the placement difference Delta-Phi = −2 pi e1 g2 is a pure string artifact, independent of b and v. The gauge function relating the placements, chi = 2 g phi, winds by 4 pi g around a closed azimuthal loop; e^{i e chi} single-valued iff e g in (1/2)Z. Assembled two-dyon string phase Phi_str = −2 pi (e1 g2 − e2 g1)·W (the second term's minus sign is the dual potential's string orientation): string independence of the amplitude iff the **Dirac–Zwanziger condition e1 g2 − e2 g1 in (1/2)Z** — Input 1's EM half-lattice at amplitude level, not just charge level.

## Gravity, KK sector [D, conditional]: the quarter at amplitude level

In the Rung 4b Kaluza–Klein formulation (v15.2132 Task B), the m–l cross interaction at 1PM runs through the KK photon — an ordinary U(1) sector — whose magnetic source is the NUT charge with fibration form omega = 2l cos(theta) dphi: the monopole potential carries **fiber weight 2** (nabla x omega = nabla V forces a = 2l; fiber period 8 pi l from smoothness). The EM computation transcribes verbatim with e → eps, g → 2l: Phi_str^KK = −2 pi (eps1 (2 l2) − eps2 (2 l1))·W, and amplitude-level string independence in this sector is **eps1 l2 − eps2 l1 in (1/4)Z** — Input 1's quarter lattice at amplitude level, the quarter traced to the fiber weight exactly as at charge level. This is genuinely amplitude-level content: charge-level consistency (Input 1) constrains the diagonal products eps_i l_i; the amplitude condition constrains the antisymmetric cross combination, which the charge level alone does not fix. It is conditional on the KK formulation — a statement about the KK-photon sector of the 1PM interaction.

## The obstruction, faced [scope]

The deliverable as originally posed — the 1PM amplitude from a two-potential (Zwanziger-pattern) LINEARIZED GRAVITY action, h coupled to m and a dual potential h-tilde coupled to l, Misner string as h-tilde's Dirac string — was NOT produced, because the action it would be computed from does not exist as a local covariant functional: the dual graviton is not a gauge field of Zwanziger type. Its covariant formulations (Henneaux–Teitelboim prepotentials; Curtright mixed-symmetry field) admit no minimal worldline coupling for l of the required form, and the published linearized-gravity dyon amplitudes carry specific duality-breaking terms that a two-potential worldline action would have to reproduce or explain; this run does neither, and does not relabel the KK-sector result as the tensor-sector answer. The pure (h, h-tilde) cross sector has no KK-photon analogue and remains uncomputed.

## Status, stated precisely

- `em_amplitude_string_independence = DERIVED`
- `kk_sector_amplitude_condition = DERIVED (conditional on Rung 4b)`
- `full_1PM_two_dyon_amplitude = NOT DERIVED`
- `two_potential_gravity_action = OBSTRUCTED` (no local covariant Zwanziger-type dual action; HT prepotentials do not admit the needed worldline coupling)
- **`rung1_1PM = PARTIAL`** — advanced from OPEN (v15.2132).
- Still open in the thread's own order: Input 5 (boost saturation) as a matching condition; Rung 3 (one-loop running of the (m, l) couplings).

## Scope

`G_derived = false`; `selector_status = UNCHANGED`; NUT unobserved; `field_layer_EFT = PARTIAL` (unchanged); no gate moved.

## Verification

Payload `research-notes/payloads/sandbox_dyon_rung1_1pm_v15_2309/`:
- `RESULTS.md` (governing wording) — SHA-256 96e4d8b2000ba512ae7cf0da5a14eb88bc65380e384b89a00f88af13e62eee25
- `em_string_phase.py` — 99c6c92e7f2b1d25b78c4b425b9e914d814e356c1a2bee17a70ed82607b0bda4; `em_output.txt` — d3de2db4c3a7c7af4cf00492037c57c0ec745aa77e9bb6637e358aba81f38d91
- `kk_transcription.py` — ec9168d8d573a3b9a5404a3330b7d806fd6ed3d54fd4a2fd7989e9327991c958; `kk_output.txt` — 5f086b9026935b14de7aa9abab180e0fb6ac598230b9a809f4754b3dde27c680

All payload files byte-verified on push (SHA-256 match on fetch-back). No figure for this run (the results are phase identities and a status statement; no cone figure applies).

## Disposition

Rung 1 is as far along as the available formulations honestly take it: the amplitude-level consistency condition exists and is derived where a gauge sector exists to carry it (EM fully; gravity's KK-photon sector with the fiber-weight quarter), and it is blocked exactly where the literature said it would be — the covariant dual-graviton sector. The remaining dyon-thread items are Input 5 as a matching condition and Rung 3's one-loop running; neither is gated on a two-potential action existing.
