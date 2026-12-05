# Dyon EFT — Rung 1 core + Rung 4b cross-check: RESULTS

Sandbox run 2026-12-04, executing the "Proposed first step" of
`explorations/nut-pair-test/EFT_PATH.md` (2026-10-22, never run until now).
Governing wording for this run's claims. Producers (rerunnable, clean exit):

- `task_a_two_potential.py` — Task A (sympy; ~1 s).
- `task_b_kk_reduction.py` — Task B (sympy; ~25 s, Lie-derivative checks dominate).

Inputs are the six exact results of the dyon pair note (ledger v14.731),
as listed in EFT_PATH.md. Novelty accounting of the note is preserved
throughout: the core quantisation is Misner 1963 / Dowker 1974 folklore;
nothing below claims it as new. What is new here is only the EFT-side and
KK-side re-derivation, i.e. Rung 1 / Rung 4b bookkeeping.

---

## Verdicts in one paragraph

**Task A: Input 1 REPRODUCED from the EFT side.** The two-potential
worldline action is written explicitly at the level the consistency
condition uses (linearised bulk + stationary dual sector + worldline
couplings). String independence, in its Wilson-line / Wu–Yang patch form,
returns εl/ħ ∈ (1/4)ℤ exactly, hence the pair product (k/4)². The phase
arithmetic is identical in form to the EM Dirac argument; the entire
difference is the fibration weight w = 2 of the dual potential. What
remains citation is stated precisely in §A3 — most importantly, no local
covariant Zwanziger-type action for a dual graviton exists, and
amplitude-level string independence (the 1PM deliverable) is not derived
here.

**Task B: the QUARTER is reproduced from the 5D side, not the naive KK
half.** The fibration coefficient 2 is derived twice over from 5D data
(field equation, and nut smoothness / Hopf normalisation), forcing the
fiber period T_τ = 8πl; circle-momentum quantisation over that period
gives ε_k = ħk/(4l), i.e. μcl/ħ ∈ (1/4)ℤ. Inputs 2–4 are reproduced
(Input 3 at the classical level, with its spectral step remaining the
note's own citation). Input 5 is not addressed by this run and stays a
carried matching condition. No contradiction with the note or the memos
was found; two wording clarifications are recorded in §4.

---

## Task A — two-potential worldline action and string independence

### A1. The action (as far as this run constructs it)

EM template [CITATION: Zwanziger 1968]:

    S = S_Zw[A, B; n]  +  Σ_worldlines ∫ ( e A_μ + g B_μ ) dx^μ  −  m ∫ dτ ,

where S_Zw is the n-dependent two-potential bulk action whose equations
of motion are the Maxwell equations with both electric and magnetic
sources. Only its worldline/patch content is used below; the bulk kernel
is cited, not re-derived.

Gravity, linearised:

    S = S_FP[h]  +  (dual sector)  +  S_wl ,
    S_FP[h] = ∫ d⁴x ½ h^{μν} Ê_{μν}^{ρσ} h_{ρσ}        [CITATION: Fierz–Pauli /
                                                       linearised Einstein–Hilbert]
    S_wl    = −m ∫ dτ − (m/2) ∫ h_{μν} u^μ u^ν dτ  +  Q ∫ Ã_μ dx^μ ,
              Q = ε (specific energy) for the dual coupling   [DERIVATION level:
              this Wess–Zumino term is the coupling the consistency
              condition constrains; its angular reduction is exactly the
              ANGULAR_UNIFY action, Π_φ = p_φ + s cos θ]

Dual sector: there is **no** local covariant S[Ã] of Zwanziger type for
gravity [CITATION / documented obstruction: the dual graviton is a
mixed-symmetry field; a two-potential form exists as Henneaux–Teitelboim
prepotentials in Hamiltonian form; Bunster–Henneaux et al. for dual
charges]. What the consistency condition needs, and what is explicit
here, is the dual potential of a NUT source in the stationary sector:

    Ã = 2l cos θ dφ ,

the connection part of the linearised Taub–NUT fibration one-form
χ = dt + 2l cos θ dφ [matching to the background solution; Task B derives
the coefficient 2 geometrically]. A source with NUT charge l couples to
the dual field so as to produce this Ã at linear order — that matching
is where the 2 enters Task A (see §A4).

### A2. The consistency condition [DERIVATION, `task_a_two_potential.py`]

For a dual potential of general fibration weight w and strength q,
Ã = wq cos θ dφ (strings at both poles), take the regular patches
Ã_N = wq(cos θ − 1)dφ, Ã_S = wq(cos θ + 1)dφ. On the overlap,

    Ã_N − Ã_S = −2wq dφ = d(−2wq φ) ,

so a probe of dual charge Q has transition function
g(φ) = exp(iQ(−2wq)φ/ħ). Single-valuedness under φ → φ + 2π — the
Wilson-line statement that the string is unobservable — requires

    Q · 2wq · 2π/ħ ∈ 2πℤ    ⇔    Qq/ħ ∈ ( 1/(2w) ) ℤ .

Stokes form of the same condition: flux of dÃ through S² is 4πwq
(sympy-verified), and a full string relocation changes the probe phase
by Q·flux/ħ. Specialisations (sympy + numeric phase checks in the
producer):

- w = 1 (EM): eg/ħ ∈ (1/2)ℤ — the Dirac half [control].
- w = 2 (gravity): **εl/ħ ∈ (1/4)ℤ — Input 1's lattice**, and with
  μ̃ = c²l/G the product algebra α_G(μ)·α_G(μ̃) = (μcl/ħ)² = (k/4)²,
  min 1/16, is verified symbolically against EM's (k/2)², min 1/4.

Cross-check [package DERIVATION, cited not redone]: ANGULAR_UNIFY's
J·n̂ = −s = −2εl with J an SU(2) generator puts 2εl/ħ on the half
lattice, the same quarter for εl/ħ. The angular momentum itself stays
half-lattice in both theories; the quarter is the lattice of the fiber
momentum at fixed l, equivalently of the pair product — the note's
§4/§9 statement.

Honest identification: this patch condition **is** Route B (Misner) in
bundle language — the transition function is the Misner identification
of the fiber. EFT_PATH asked for "the EFT re-derivation of Route B";
that is what this is. It is not a third, independent route.

### A3. What remains citation / obstruction in Task A (precise)

1. The EM bulk kernel S_Zw: cited (Zwanziger); only its worldline and
   patch content is exercised.
2. A local covariant dual-graviton action of Zwanziger type: does not
   exist (documented obstruction). The EFT's dual sector at this rung
   is the stationary-sector potential Ã plus the worldline coupling.
3. The coefficient 2 in Ã: within Task A it is a **matching** coefficient
   (fixed by the linearised TN solution the EFT must reproduce). Its
   derivation is Task B's job, and Task B does it.
4. Amplitude-level string independence (n-independence of two-dyon
   scattering amplitudes, including the duality-breaking terms in the
   recent literature): **not** derived. That is Rung 1's first
   deliverable proper (tree-level 1PM), still open. The condition
   derived here is the worldline/Wilson-line one — the one that
   returns Input 1.

### A4. Where the factor of 2 is, in the Task A formalism

In the normalisation of the dual potential — the fibration weight
w = 2 of χ — entering through source matching of the l-coupling to the
linearised TN field. The worldline phase arithmetic (patch difference
2wq, winding 2π, single-valuedness) is form-identical to EM; with
w = 1 it returns the half, with w = 2 the quarter. Nothing else in the
formalism differs.

---

## Task B — KK cross-check (Rung 4b)

Setup [CITATION for the identification: Gross–Perry 1983, Sorkin 1983,
Gibbons–Hawking 1978]: 5D = flat time × Gibbons–Hawking core,

    ds₄² = V d**x**² + V⁻¹ (dτ + ω·d**x**)² ,   V = 1 + a/r ,   ω = 2l cos θ dφ ,

τ the KK circle. The monopole strength a in V is kept **general**; the
checks ask what forces it. Signature note: the core is Euclidean, as in
the standard KK-monopole statement; ε as 4D energy is the Wick-rotated
reading with the note's own convention ε = −p_τ (parallel to ε = −p_t
in TN). Flagged, standard (Misner/Dowker), not hidden.

### B1. The field equation forces a = 2l [DERIVATION]

∇×ω = ∇V (Gibbons–Hawking / self-duality condition): the radial
components are (∇×ω)_r = −2l/r² and (∇V)_r = −a/r² (sympy), equal for
all r iff **a = 2l**; θ/φ components vanish on both sides. The monopole
ansatz is a solution only when the strength of V equals the connection
coefficient — the same 2 as in χ.

### B2. Nut smoothness forces the same a = 2l, and T_τ = 8πl [DERIVATION]

Near-nut limit under r = ρ²/(4a) (sympy limits, general a):

    g_ρρ → 1 ,   g_θθ/ρ² → 1/4 ,   g_ττ/ρ² → 1/(4a²) ,
    g_τφ/ρ² → l cos θ/(2a²) ,   g_φφ/ρ² → sin²θ/4 + (l²/a²) cos²θ .

Flat R⁴ closure means the ρ = const shells are round S³ in Hopf form
dρ² + (ρ²/4)[dθ² + sin²θ dφ² + (dψ + cos θ dφ)²] with ψ = τ/a. Matching
the cross term (needs l/(2a²) = 1/(4a)) and the φφ term (needs
l²/a² = 1/4) both give **a = 2l**. Then ψ = τ/(2l) is an S³ Euler angle
with the SU(2) period 4π, so the fiber period is

    T_τ = 4π · 2l = 8πl ,

the Misner period, here **derived** from 5D smoothness rather than
assumed. At a ≠ 2l the nut closes squashed/orbifold, not as flat R⁴.

### B3. Circle-momentum quantisation: the quarter [DERIVATION]

ε is fiber momentum (this is the structural KK fact behind the note's
§2 remark that energy is the pair's electric member). Single-valuedness
of e^{iετ/ħ} over T_τ = 8πl:

    ε_k = 2πħk / T_τ = ħk/(4l)   ⇒   resting mass on the ladder:
    μcl/ħ = k/4 ∈ (1/4)ℤ .   **The quarter, from the 5D side.**

Counterfactual (in the producer): a weight-1 fiber with T = 4πl would
give ε_k = ħk/(2l), the naive KK half. The factor of 2 is exactly the
period doubling 4πl → 8πl, forced by B1/B2.

### B4. The reduced angular sector produces s = 2εl [DERIVATION]

Exact inversion of the core metric (V(r) arbitrary) gives the geodesic
HJ separation (sympy residual 0):

    V r² (2H) = r² p_r² + V² r² p_τ² + A_orb ,
    A_orb = p_θ² + (p_φ − 2l p_τ cos θ)²/sin²θ .

The pair strength s = −2l p_τ (raw sign = fiber orientation) is
**produced by the reduction** — fiber momentum × connection
coefficient — not posited. With ε = −p_τ, s = 2εl, the package form.
Placement note: the separated angular function is A_orb = A_s − s²;
the +s² is not in the separation constant. This matches TN's own HJ
(package `tn_sector.py`: TN − MIC = −(2mr + l²)p_r² − s², i.e. TN also
carries s² on the radial/energy side).

### B4b. The core's triad: Casimir = A_s, budget and offset core [DERIVATION]

The GH core's SU(2) Killing triad (the TN triad form with t → τ) is
verified Killing for arbitrary V(r) (sympy Lie derivatives = 0). Its
charges obey (sympy, exact):

    n·Q = 2l p_τ   (the pair term; = −2εl in the note's convention,
                    the charges.py object),
    Q² = p_θ² + (p_φ − 2l p_τ cos θ)²/sin²θ + (2l p_τ)² = A_s .

So the KK geometry produces **both** sides: charge Casimir A_s
(eigenvalue j(j+1) after quantisation) and HJ separation constant
A_s − s² (eigenvalue Λ(Λ+1)), differing by exactly s² = (2εl)². That
difference is the classical core of the offset law (Input 3), and read
as J² = (orbital)² + (2εl)² it is the Casimir budget (Input 4).

### B5. Bundle statement [DERIVATION]

∮_{S²} dω = −8πl (sympy), so |flux| = 8πl = T_τ and c₁ = 1: the Hopf
bundle. The factor of 2 in bundle language: at fixed connection
strength the KK fiber period is twice the weight-1 value.

### Per-input table (Task B)

| Input | Status from the KK side | Basis |
|---|---|---|
| 1. Quarter lattice μcl/ħ ∈ (1/4)ℤ, product (k/4)² | **REPRODUCED** | B3 (period 8πl from B1/B2); product algebra in Task A |
| 2. Seats k/2 ± εl; MIC ((k∓s)/2)² | **REPRODUCED** | B4 produces A_orb at s = 2εl; parabolic separation of that angular function is the package's `mic_sep.py` / `tn_sector.py` identities [package DERIVATION, applied not redone]. Caveat: the background is the TN/GH geometry by construction, so this reproduces the geodesic data of the constructed background, not an independent prediction. |
| 3. Offset law Λ + ½ = √((j+½)² − s²) | **REPRODUCED (classical core)** | B4 + B4b: Casimir − separation constant = s² exactly. The spectral step (eigenvalues Λ(Λ+1), j(j+1)) is the note's own citation [CITATION: McIntosh–Cisneros], applied unchanged. |
| 4. Casimir budget J² = (orbital)² + (2εl)² | **REPRODUCED** | B4b identity, exact, V(r) arbitrary |
| 5. Boost saturation γ_max, tower n ≤ 2√(j(j+1)) | **NOT ADDRESSED — carried matching condition** | A statement about TN states under fiber-momentum boosts (note §8). The KK run neither derives nor contradicts it. |
| 6. Lattice = period lattice of the pair's HJ action in units of ħ | **REPRODUCED as identification** | The lattice of B3 is literally the fiber period lattice; the note's §9 phrasing is this statement. |

### Where the factor of 2 is, in the Task B formalism

In the geometry, twice over: the monopole strength of V must equal the
connection coefficient (a = 2l, B1), and flat closure at the nut then
makes ψ = τ/(2l) an SU(2) Euler angle of period 4π, doubling the fiber
period to 8πl (B2). Circle-momentum quantisation over the doubled
period is the quarter. There is no step at which a half is "corrected";
the half belongs to the weight-1 counterfactual, which is not a smooth
KK monopole.

---

## 4. Consistency with the note and the memos; clarifications

No contradiction with v14.731, EFT_PATH.md, ANGULAR_UNIFY.md, or
TN_CONE.md was found. Two clarifications the run makes explicit:

1. **Two readings of the quarter.** ANGULAR_UNIFY describes the
   pair-product quarter as a *conversion* (the J·n̂ half-lattice
   statement divided by the α_G conversion). Tasks A and B produce the
   quarter *directly* as a period/patch lattice for ε at fixed l.
   These are the same statement (2εl/ħ ∈ (1/2)ℤ ⇔ εl/ħ ∈ (1/4)ℤ);
   the direct reading is the note's own §9 framing. No disagreement,
   but the record should not present the conversion reading as the
   only one.
2. **s² placement.** "The angular Hamiltonian is A_s" (ANGULAR_UNIFY)
   is correct for the charge Casimir and for MIC's Hamiltonian (where
   the Zwanziger term puts +s² in H). For TN and for the KK core, the
   HJ *separation constant* is A_s − s², with s² carried on the
   radial/energy side (B4, and package `tn_sector.py`). Both
   placements are now verified in both geometries; conflating them
   would corrupt any matching of Input 3.

Also recorded: EFT_PATH's Rung 1 first deliverable (tree-level 1PM
two-dyon amplitude, comparison against published linearised-gravity
dyon amplitudes) remains undone — this run executed the memo's
"Proposed first step" (action + consistency condition; KK sketch),
which is the core that deliverable presupposes, not the deliverable
itself. Rung 3 (one-loop running of the (m, l) couplings) is untouched.

---

## 5. Scope flags (style of the v14.731 deposit)

    G_derived = false
    selector_status = UNCHANGED_seat_open
    NUT_observed = false            (solution-space / representation
                                     structure only; no detection claim)
    unified_field_theory = false
    input1_EFT_rederived = true     (worldline/Wilson-line consistency
                                     condition; = Route B in bundle form)
    input1_KK_reproduced = true     (quarter, not the naive half)
    field_layer_EFT = PARTIAL       (worldline + stationary sector
                                     explicit; local covariant dual
                                     action = cited obstruction)
    rung1_1PM_amplitude = OPEN
    rung3_running = OPEN
    novelty = none claimed for the quantisation core
              (Misner 1963 / Dowker 1974 accounting preserved);
              new here is only the re-derivation bookkeeping of
              EFT_PATH Rungs 1 and 4b.
