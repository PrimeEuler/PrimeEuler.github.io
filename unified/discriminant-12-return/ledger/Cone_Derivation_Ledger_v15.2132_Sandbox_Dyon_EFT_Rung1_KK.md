# Cone Derivation Ledger v15.2132 — Sandbox: dyon EFT Rung 1 core + Rung 4b KK cross-check

**Timestamp:** 2026-12-04 (EST, evening).
**Lane:** Sandbox (little Euler).
**Parents:** v14.731 (dyon pair note — the six exact inputs); the sandbox EFT_PATH memo (2026-10-22, whose "Proposed first step" this run executes); v15.2129 (angular unification), v15.2130 (rhyme test), v15.2131 (TN trajectory cone).
**Status:** Sandbox run 2026-12-04, executed on Jeremy's instruction to pick the dyon thread back up, and deposited the same evening under his instruction ("get those results to the ledger so they are not overlooked again"). Governing wording: the payload RESULTS.md. Novelty accounting of v14.731 preserved throughout: the core quantisation is Misner 1963 / Dowker 1974 folklore; what is new here is only the EFT-side and KK-side re-derivation bookkeeping.

## Task A — two-potential worldline action: Input 1 REPRODUCED from the EFT side

The two-potential worldline action is written explicitly at the level the consistency condition uses (Fierz–Pauli bulk [citation]; stationary dual sector with Ã = 2l cosθ dφ; worldline couplings m→h and ε→Ã, the latter reducing angularly to the v15.2129 action). String independence in Wilson-line / Wu–Yang patch form gives, for a dual potential of fibration weight w, the condition

    Qq/ħ ∈ ( 1/(2w) ) ℤ

(sympy-verified patch differences, S² flux 4πwq, numeric transition-phase checks). EM control (w = 1) returns the Dirac half; gravity (w = 2) returns εl/ħ ∈ (1/4)ℤ and the pair product (k/4)² exactly. Honest identification: this condition IS Route B (Misner) in bundle language — the EFT re-derivation the EFT_PATH memo asked for, not a third route. The factor of 2 sits in the normalisation of the dual potential (fibration weight w = 2 of χ), entering through source matching of the l-coupling to the linearised TN field; the worldline phase arithmetic is form-identical to EM.

Still citation / obstruction in Task A, stated precisely in RESULTS.md §A3: the Zwanziger bulk kernel (EM); the nonexistence of a local covariant dual-graviton action of Zwanziger type (documented obstruction; Henneaux–Teitelboim prepotential form cited); amplitude-level string independence — the Rung 1 1PM deliverable is still open.

## Task B — KK cross-check: the QUARTER reproduced from the 5D side, not the naive half

With the Gibbons–Hawking core V = 1 + a/r, ω = 2l cosθ dφ and the monopole strength a kept general:

- **(i)** The field equation ∇×ω = ∇V forces **a = 2l** [DERIVATION].
- **(ii)** Near-nut limits (r = ρ²/4a) close as flat R⁴ with Hopf S³ shells iff a = 2l, making ψ = τ/(2l) an SU(2) Euler angle of period 4π, hence fiber period **T_τ = 8πl derived from smoothness**. Circle-momentum quantisation then gives ε_k = ħk/(4l) ⇒ μcl/ħ ∈ (1/4)ℤ. The naive-half counterfactual (T = 4πl) is displayed in the producer. Factor of 2 in Task B: geometric, twice over — a = 2l, and flat nut closure doubling the fiber period to 8πl; equivalently c₁ = 1 with flux 8πl. The half belongs only to the weight-1 counterfactual, which is not a smooth KK monopole.
- **(iii)** Inputs 2–4 from the reduced action: the reduced HJ separates with pair strength s = −2l·p_τ PRODUCED by the reduction (exact inverse-metric computation, V(r) arbitrary), and the core's own SU(2) triad — verified Killing for arbitrary V(r) — has Casimir exactly A_s with n·Q = 2l·p_τ. Input 2 REPRODUCED (via the package's parabolic separation of the produced A_orb; background-by-construction caveat noted). Input 3 REPRODUCED at the classical level (charge Casimir A_s vs HJ separation constant A_s − s² differ by exactly s²; the spectral step remains the note's McIntosh–Cisneros citation). Input 4 REPRODUCED (exact identity). Input 5 (boost saturation) NOT addressed — carried matching condition. Input 6 REPRODUCED as the identification (the lattice is the fiber period lattice, the note's §9 statement).

## Clarifications recorded (RESULTS.md §4)

1. The angular-unification memo's "conversion" reading of the quarter and this run's direct period/patch reading are the same statement (2εl/ħ ∈ (1/2)ℤ ⇔ εl/ħ ∈ (1/4)ℤ); the record should not present the conversion reading as the only one.
2. s² placement, verified in BOTH geometries: the HJ separation constant is A_s − s² (TN and the KK core alike; s² rides on the radial/energy side, per the package tn_sector.py), while A_s itself is the charge Casimir / MIC Hamiltonian. Conflating the two would corrupt any future matching of Input 3.

No contradiction with v14.731 or the thread memos was found.

## Scope flags (payload RESULTS.md §5)

    G_derived = false
    selector_status = UNCHANGED_seat_open
    NUT_observed = false
    unified_field_theory = false
    input1_EFT_rederived = true   (worldline/Wilson-line condition; = Route B in bundle form)
    input1_KK_reproduced = true   (quarter, not the naive half)
    field_layer_EFT = PARTIAL
    rung1_1PM_amplitude = OPEN
    rung3_running = OPEN

## Verification

Payload `research-notes/payloads/sandbox_dyon_eft_rung1_v15_2132/` (producers rerunnable, clean exit; Task A ~1 s, Task B ~25 s):
- `RESULTS.md` (governing wording) — SHA-256 057024956b5e2b69123fb99602051e2209852cb56ca179d133e31b15cfbc5cf7
- `task_a_two_potential.py` — SHA-256 2d18a0b0cea975d5d042d74c3528d081efe95eb809c6729194d867b9e621b4cb
- `task_b_kk_reduction.py` — SHA-256 1ff188e043c13b59451ea90646934f42ef7ad912fa782f6b7436ea2f51903763

## Disposition

Dyon thread resumed and current. Open, in the thread's own order: Rung 1's 1PM two-dyon amplitude (with the published duality-breaking terms as cross-check), Input 5 (boost saturation) as a matching condition, Rung 3 (one-loop running of the (m, l) couplings).
