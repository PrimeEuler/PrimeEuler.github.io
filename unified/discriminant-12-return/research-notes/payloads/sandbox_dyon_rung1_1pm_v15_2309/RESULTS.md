# Dyon Rung 1 — the 1PM amplitude — RESULTS (governing wording)

**Run:** `20261209-dyon-rung1-1pm` (Sandbox, 2026-12-09). The open
deliverable from v15.2132 / EFT_PATH.md Rung 1: amplitude-level string
independence for two-dyon 1PM scattering. Attempted as far as the
worldline EFT honestly supports; the known obstruction faced
directly. Producers `em_string_phase.py`, `kk_transcription.py`,
clean exits, zero assertion failures.

## EM template: amplitude-level string independence DERIVED [D]

Zwanziger-pattern two-potential scattering, in the eikonal (1PM)
frame, computed exactly (sympy) rather than cited:

- Dyon 1 (charge e₁) on the straight eikonal line r(t) = (vt, b, 0)
  past dyon 2's monopole g₂: the azimuthal sweep is exactly −π, and
  the string-dependent eikonal phase is Φ = ∓π e₁g₂ for the two
  string placements (string along ∓z). The placement difference
  ΔΦ = −2π e₁g₂ is a pure string artifact — independent of b and v,
  as it must be.
- The gauge function relating the placements, χ = 2gφ, winds by 4πg
  around a closed azimuthal loop; e^{ieχ} single-valued ⟺
  eg ∈ (1/2)ℤ.
- Assembled two-dyon string phase (the antisymmetric combination,
  the second term's minus sign being the dual potential's string
  orientation): Φ_str = −2π(e₁g₂ − e₂g₁)·W. String independence of
  the amplitude ⟺ the **Dirac–Zwanziger condition
  e₁g₂ − e₂g₁ ∈ (1/2)ℤ** — Input 1's EM half-lattice, now at
  amplitude level, not just charge level.

## Gravity, KK sector: the quarter at amplitude level, conditionally [D]

In the Rung 4b Kaluza–Klein formulation (cross-checked in v15.2132
Task B), the m–l cross interaction at 1PM runs through the KK
photon — an ordinary U(1) sector — whose magnetic source is the NUT
charge with the fibration form ω = 2l cosθ dφ: the monopole
potential carries **fiber weight 2** (v15.2132: ∇×ω = ∇V forces
a = 2l; fiber period 8πl from smoothness). The EM computation
therefore transcribes verbatim with e → ε, g → 2l, giving the
two-dyon KK-sector string phase Φ_str^KK = −2π(ε₁(2l₂) − ε₂(2l₁))·W
and the amplitude-level condition

  **ε₁l₂ − ε₂l₁ ∈ (1/4)ℤ** — Input 1's quarter lattice at amplitude
  level, the quarter traced to the fiber weight exactly as at charge
  level.

This is genuinely amplitude-level content, not a restatement of
Input 1: the charge-level lattice constrains the diagonal products
εᵢlᵢ; the amplitude condition constrains the antisymmetric cross
combination ε₁l₂ − ε₂l₁, which charge-level consistency alone does
not fix. It is, however, **conditional on the KK formulation** — it
is a statement about the KK-photon sector of the 1PM interaction.

## The obstruction, faced [C/scope]

The Rung 1 deliverable as originally posed — the 1PM amplitude from
a two-potential (Zwanziger-pattern) *linearised gravity* action,
h coupled to m and a dual potential h̃ coupled to l, Misner string
as h̃'s Dirac string — was **not** produced, because the action it
would be computed from does not exist as a local covariant
functional: the dual graviton is not a gauge field of Zwanziger
type. Its covariant formulations (Henneaux–Teitelboim
prepotentials; the Curtright mixed-symmetry field) admit no minimal
worldline coupling for l of the required form, and the published
linearised-gravity dyon amplitudes carry specific duality-breaking
terms that a two-potential worldline action would have to reproduce
or explain; this run does neither, and does not route around the
gap by relabelling the KK result as the tensor-sector answer. The
pure (h, h̃) cross sector has no KK-photon analogue and remains
uncomputed.

## Status, stated precisely

- `em_amplitude_string_independence = DERIVED`
- `kk_sector_amplitude_condition = DERIVED (conditional on Rung 4b)`
- `full_1PM_two_dyon_amplitude = NOT DERIVED`
- `two_potential_gravity_action = OBSTRUCTED` (no local covariant
  Zwanziger-type dual action; HT prepotentials do not admit the
  needed worldline coupling)
- **`rung1_1PM = PARTIAL`** — advanced from OPEN (v15.2132) by the
  EM derivation and the KK-sector condition; the tensor-sector
  amplitude remains open behind the documented obstruction.
- Still open in the thread's own order: Input 5 (boost saturation)
  as a matching condition; Rung 3 (one-loop running of the (m, l)
  couplings).

## Scope

`G_derived = false`; `selector_status = UNCHANGED`; NUT unobserved;
`field_layer_EFT = PARTIAL` (unchanged). Parents: v15.2132,
v14.731, EFT_PATH.md Rung 1 / Rung 4b.
