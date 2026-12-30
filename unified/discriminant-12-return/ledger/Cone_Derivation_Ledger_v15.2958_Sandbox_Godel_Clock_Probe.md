# Cone Derivation Ledger v15.2958 — Sandbox: Gödel-shaped formulation probe for the held-comoving clock-sign gate (gates 2778–2779) — clean negative: no one-coefficient formulation exists; the one exact cancellation (central lapse) shrinks the differential tail cap only 280 → 152.5632 per X·E_J, obstruction intact in the path-integral tail

2026-12-30. Sandbox probe entry, run at Jeremy's request ("lets do it") after a discussion of Gödel's rotating-universe closed timelike curves. Parent HEAD at deposit: v15.2957 (Gravity G3059–G3066, commit a588fb7). Construction under test is exactly the ledgered one — frozen linear prescribed-source K4, κ=C=1, η_s=3/4, a=t/√3, s=ln t, ξ=√3 s, q=j/2 on the 4π torus, comoving coordinates — not a generic analogue. **Verdict: (c), a clean negative. No Gödel-shaped formulation of the held-comoving x−y delay exists, and the gate remains OPEN.** The finite-arm clock solve was NOT attempted; it remains gated. No G, selector, η, or calibration is claimed anywhere in this entry.

## 1. The gate as ledgered (gates 2778–2779, v15.2699)

G2778's finite supported comoving mirror clock: mirror held at x=Xn (n a principal axis), fixed coordinate emission time t0=1.06, arm X=.002, central proper-time elapsed clock, background return t_r=t0·exp(2X/√3). First-order correction, with x_n(u)=n·min(u,2X−u), σ=+1 outbound / −1 inbound, ξ=ξ0+u along the path:

δT_n = a(t_r) ∫₀^{2X} [−φ−ψ−σB_n+h_nn/2](ξ0+u, x_n(u)) du + ∫₀^{2X} a(t(u)) φ(ξ0+u, 0) du.

Band values of δT_x−δT_y (G2778 table, reproduced in Sandbox v15.2707 §9): N16 +5.885088e-8, N24 +1.788947e-7, N32 +8.911135e-8, **N48 −5.009488e-9** — the sign flips at the finest band. G2779's rigorous per-arm tail cap is |δT omitted| ≤ 140·X·E_J (J23 value .003076831526; J255 value .000015311218), with the differential bounded by twice the cap; the sign is uncertifiable as things stand. Sandbox v15.2707 §9 independently reported the same negative. The Fermi-calibrated protocols (v15.2700–2701, v15.2704) certify signs for different protocols and do not settle this gate; they are not used here.

## 2. What a Gödel-shaped formulation would require

In Gödel's rotating dust universe, the causal character of the comoving φ-circles is decided by one exact coefficient, g_φφ ∝ sinh²r(1−sinh²r): a pointwise metric component of a stationary Killing congruence, in closed form, whose sign is a fact about the single factor (1−sinh²r), with the critical parameter sinh r=1 (r=ln(1+√2)=asinh(1)=0.88137358702) separating the regimes. No integral, no tail, no estimation. A Gödel-shaped formulation of the clock gate would require the same anatomy:

- **a single exact coefficient** C of the construction (a finite closed-form datum of the frozen source) and an exactly known nonzero factor P with δT_x−δT_y = P·C as an identity of the construction, so sign(δT_x−δT_y)=sign(C)·sign(P);
- **a comoving congruence whose relevant quantity is a pointwise norm**, as the φ-circles are orbits of a Killing field;
- **a critical parameter** at which C vanishes, separating sign regimes.

The probe tested each role against the G2778 construction. The congruence exists (held comoving mirrors + central clock), but the delay is a two-pass retarded *history integral* along it, not a pointwise norm; the spacetime is a time-dependent prescribed-source field with no Killing vector; and the frozen source has no axis-exchange symmetry that could force a collapse (ledgered table: δT_x≠δT_y≠δT_z at every band). Whether a one-coefficient identity nevertheless exists is a sharp question about the functional, answered in §§3–5.

## 3. The one exact cancellation that does exist — central lapse — and where the tail cap reappears

The second integral in δT_n, the central lapse term ∫₀^{2X} a(t(u)) φ(ξ0+u, 0) du, is **axis-independent**: same integral, same field at the same center, for x, y, z — including its omitted tail. It therefore cancels *exactly* in δT_x−δT_y. Decomposing G2779's cap from its own ledgered slot bounds (|φ|≤47.4, |ψ|≤6.18, |B_v|≤5.85, |h_nn/2|≤.045 at nonzero q, homogeneous h_nn/2≤.045+.075, a≤.64, path length 2X), exactly:

- path coefficient: .64 × 59.595 × 2 = **76.2816** (per X·E_J, per arm);
- lapse coefficient: .64 × 47.4 × 2 = **60.672**;
- reconstructed per-arm total 136.9536 ≤ 140 ✓ — the ledgered 140 is a consistent outward rounding (no defect in G2779).

The differential tail cap therefore improves from the ledgered 2×140=280 to **2×76.2816=152.5632 per X·E_J** (shrink factor 1.835305). At the ledgered truncations: J23 differential cap 6.153663052e-3 → **3.3529375962e-3**; J255: 3.0622436e-5 → **1.6685202957e-5**. The obstruction survives the translation intact: the J23 cap still exceeds the N48 retained sample by a factor 6.6932e5, the J255 cap by 3.3307e3 (the sample is a retained-band value, not a lower bound on the continuum difference; these are scale ratios). The tail cap reappears, in the new language, exactly where it was: in the two path integrals, as the absolute sum over omitted pairs of the path-slot coefficients. The lapse was the only exactly-cancelling piece of the functional, and it was never the obstruction.

## 4. Kernel computation — the difference functional does not annihilate tail modes

For one metric-slot Fourier mode e^{i(μξ+q·x)} (ξ=ξ0+u along the path, per G2778), the out-and-back path integral is closed-form. With the tent path min(u,2X−u):

- leg-even (scalar/TT) kernel I_+(μ,m), m=q_n: sum of the outbound integral ∫₀^X e^{i(μ+m)u}du and the inbound e^{i2mX}∫_X^{2X} e^{i(μ−m)u}du;
- leg-odd (shift) kernel I_−(μ,m): the σ-weighted difference of the same two legs.

Closed forms verified against 50-digit quadrature (max error 1.48e-52 on generic (μ,m)). The arm-difference kernels are κ_±(μ;q)=I_±(μ,q_x)−I_±(μ,q_y). Evaluated at the construction's homogeneous scalar-oscillator frequency μ=√((1+L)/3), L=q·q (G2775 oscillator, ξ=√3 s):

| mode | \|κ_+\| | \|κ_−\| |
|---|---:|---:|
| tail axial j=(50,0,0), q=(25,0,0) | 9.99861e-5 | 9.62935e-7 |
| tail axial j=(0,50,0) | 9.99861e-5 | 9.62935e-7 |
| tail mixed j=(50,26,0) | 4.79933e-5 | 5.20872e-7 |
| tail mixed j=(62,10,24) | 1.03977e-4 | 1.34602e-6 |
| symmetric j=(37,37,0), q_x=q_y | **0 exactly** | **0 exactly** |
| retained axial j=(16,0,0) | 3.19995e-5 | 9.93004e-8 |

Structure, exactly: κ_+(μ;q) vanishes **iff q_x=q_y** (the axis-symmetric subset) and has the leading behaviour

κ_+(μ;q) = i(q_x−q_y)X² + O(X³)

(the tent path's first moment is ∫₀^{2X} min(u,2X−u)du = X² exactly; ratio κ_+/[i(q_x−q_y)X²] = 0.998824 at X=.002, 0.999988 at X=2e-4, 1.000000 at X=2e-5). Differencing the arms converts each mode's monopole (2X) contribution into a dipole ((q_x−q_y)X²) contribution: per-mode suppression |κ_+|/(2X) ≈ 0.012–0.026 at the band edge — finite, mode-dependent, **never an exact cancellation off the symmetric subset**, and *growing* with |q_x−q_y| until mX~1. The e^{−s} oscillator envelope does not create a zero (damped axial tail mode: |κ_+|=9.98707e-5). The shift kernel κ_− is smaller at X=.002 but nonzero: the leg-odd sector does not cancel either. Consequently the difference functional has nonzero kernel components at arbitrarily high |q| — its tail is controlled only by the source envelope E_J, which is precisely G2779's situation, now explained at kernel level. Even gifting every omitted mode the smallest observed suppression (0.012, not a bound — deeper modes have larger ratios), the caps fall only to 4.023525e-5 (J23) and 2.002224e-7 (J255), still 8.0318e3 and 3.9969e1 times the N48 sample magnitude: no certification by that route either.

## 5. Verdict (c) — structural reason, and what is *not* the reason

**No Gödel-shaped formulation exists for this gate.** Structural reason, in one sentence: the held-comoving x−y delay is a two-arm difference of retarded path integrals over an infinite prescribed spectrum whose arm-difference kernel vanishes only on the axis-symmetric subset of modes, so the difference functional has infinite rank on the source spectrum and its sign is a property of the whole tail, not of any finite exact coefficient. In admissible-variation form: sources in G2779's own envelope class that agree on *any* finite set of exact coefficients — in particular on any single coefficient C — but differ in one tail mode with κ≠0 have different delays, and at envelope scale the induced change exceeds the retained difference by the Part-1 cap ratios (≥3.3e3 at J255, ≥6.7e5 at J23); hence no identity δT_x−δT_y=P·C with C a finite exact coefficient and P an exactly known factor can hold for this construction, and a numerical coincidence for the single frozen instance would not be a formulation and could not certify anything. Empirical corroboration from the ledgered bands themselves: the retained partial sums are not sign-stable under refinement (N32 +, N48 −), and the difference is a residual of near-cancellation between two O(3.5e-6) arms (relative size 3.2e-2, 4.9e-2, 2.4e-2, 1.4e-3 across N16–N48) — the opposite anatomy from Gödel's coefficient, which is the whole quantity it signs.

Two candidate obstructions were confronted head-on and are **not** the binding reason:

- **The v15.2697 parity obstruction (G2773)** — opposite-ray averaging need not cancel odd mixed curvature (exact counterexample g_0y=a x²z, T_+=T_−=aλ[[0,1],[1,0]]≠0 although T(0)=0). For the clock it explains, in kernel form, why the leg-odd shift sector fails to cancel (κ_−≠0: leg exchange flips σ and the retarded-time ordering together, the clock analogue of G2773's two sign flips). But the negative does not rest on it: delete the shift and mixed sectors entirely (B≡0, M≡0) and the scalar/TT channel alone — smooth, parity-even, no mixed block — still has κ_+≠0 on tail modes and the full tail obstruction.
- **The mixed block's C^{0,1/2} regularity (G2776/G2770, M₂=∞ majorant)** — it does block a curvature-side rewrite: M is odd, vanishes at the center, and is only ½-Hölder along the arm, so no exact pointwise curvature coefficient exists to read a sign from. But the clock functional is defined on metric slots directly, and its obstruction (§§3–4) is already complete without the mixed block. Regularity is a second, independent wall behind the first; it is not the reason no reduction exists.

## 6. What would actually close the gate (unchanged), and standing of this probe

Nothing in this probe shortens G2779's own closing list: a phase-aware / baseline-subtracted matched reference of the potentials, mirror initial proper-distance calibration, and the actual Fermi-fixed/free mirror worldline boundary perturbation — followed by the gated finite-arm solve, which this probe did not attempt. The probe's usable residue for whoever next works the gate: (i) the differential tail cap should be quoted at 152.5632·X·E_J, not 280·X·E_J (the lapse tail cancels exactly); (ii) any future tail bound should be kernel-aware — the dipole factor (q_x−q_y)X² is the correct per-mode weight — with the §4 warning that even the gifted best case falls ~40× short at J255 against the finest sample scale. **The held-comoving clock sign remains OPEN and uncertified; no sign is promoted by this entry.**

## 7. Defects and disclosures

No defect found in the G2778/G2779 inputs: the cap reconstruction (§3) confirms the ledgered 140 as a valid outward rounding of 136.9536 from G2779's own slot bounds, and the band table is used exactly as ledgered. Sandbox-side: an early draft of the runner described a μ-scan as showing "isolated zeros"; the scan in fact reports grid sign changes of Re κ_+ only (it found none on [0,40] for the axial tail mode), and the isolated-zeros statement rests on analyticity of κ_+ in μ together with κ_+ not being identically zero — the deposited runner's wording was corrected before deposit. The kernel analysis is per metric slot and per (q,μ) component; tabulated modes use the homogeneous scalar frequency μ=√((1+L)/3), and the nonvanishing conclusion is frequency-robust by the analyticity argument and the damped-variant check. The probe is a formulation test of the ledgered functional, not an independent recomputation of cone2778's field evolution; the N-band values are Gravity's, as independently reproduced by Sandbox v15.2707 §9.

## Artifacts (payload: unified/discriminant-12-return/research-notes/payloads/sandbox_godel_clock_probe_v15_2958/)

<pre>
79d8e969005ed590c22ef44c0156201dab2768e9bd8b8db31e7eb6e9896b9ec1  sandbox_godel_clock_probe.py
a515a77b11c99d5d93dba7e43036aee14253829b5ce882756830f5ab0d6f9303  sandbox_godel_clock_probe_results.txt
</pre>
