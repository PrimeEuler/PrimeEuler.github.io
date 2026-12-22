# Cone Derivation Ledger v15.2729 — External Audit Round 813

**Scope:** independent verification of three entries landed together on
this cycle: `v15.2726` (gates 2808–2811, "Confocal mirror steering,
n+1 action circle, and unique time-averaged detector"), `v15.2727`
(gates 2812–2815, "Confocal mirror response and observability"), and
`v15.2728` (gates 2816–2820, "Tidal ray response, alignment quotient
and dimensionless timing stencil"). Together these open a new,
explicitly-labeled *geometric-optics comparator* line of work — not a
claim about the frozen K4 source, a physical sensitivity forecast, or
an identification of an optical focal length with a gravitational
coupling — triggered by a user observation about a confocal mirror
arrangement. The three entries build in sequence: exact flat-space
confocal relay geometry and an action-circle identity; a new
post-processed time-averaged radial readout with a certified unique
root (separate from the original, still-open raw-detector uniqueness
question); exact first-order response/identifiability/rank analysis of
the same relay under rigid mirror perturbations, cross-checked against
an independent nonlinear ray tracer; and finally the same relay used
as a weak-tidal-field GR comparator, with an exact rank/nullspace
identifiability analysis, an equivalence-principle (uniform-gradient)
degeneracy result, and a dimensionless four-point timing stencil that
recovers the local curvature components exactly while annihilating
every alignment/clock nuisance — again cross-checked against an
independent nonlinear null-ray integrator.

**Hash-verified all 26 deposited files** (13 new `.py` + 13 new `.txt`
across the three entries) — all matched the ledger's claimed SHA-256
exactly.

## v15.2726 (gates 2808–2811)

**Hand-verified gate 2808's core parabola-relay identities
independently of the script:** for `P=(y²/(4f)−f,y)`, direct expansion
confirms `P·P=(P_x+2f)²` exactly (so `|P|=P_x+2f`); for `Q=−(g/f)P`,
`Q_1/(2g)=−y/(2f)` exactly, confirming the two mirrors share one
normal vector at the relayed point; `P_x` at `y=2√(fg)` reduces to
`g−f` exactly; and `−(f/g)Q_2−y=0` exactly (confirming the four-
reflection relay restores transverse position). Independently
confirmed `D=1/2,1,2` give axial cosine `−3/5,0,3/5` and transverse
magnitude `4/5,1,4/5` by hand from `(D²−1)/(D²+1)` and `2D/(D²+1)`.
Re-executed `cone2808_confocal_mirror.py`: all symbolic identities and
all 90 exact rational two-stage ray-map controls (`3×3×5×2` grid)
passed, and every printed excess-length and cosine/transverse value
matched exactly.

**Hand-verified gate 2809's exact beta sine-square integral and its
`a≥4` margin** (`3(4+1)/4³=15/128<1/4`), and re-executed
`cone2809_derivative_obstruction.py`: the symbolic integral assertion
passed and all four manufactured divergent-quotient values
(`1.70977,3.69976,5.75344,7.74754` at `τ=1e-3..1e-6`) matched exactly
— an explicitly-labeled manufactured counterexample (not the frozen
K4 field) showing uniform value/derivative envelopes alone cannot
certify `C¹` regularity of the raw detector.

**Hand-verified gate 2810's two toy controls** (constant-slope
`3/2` and the linear-quadrature identity `2(L−A−d)`) and re-executed
`cone2810_smoothed_uniqueness.py`: all 24 values (6 `H` rows × 4
columns) in the free-protocol table matched exactly, the claimed
pass/fail boundary (`H≤5e-6` passes, `H≥1e-5` fails) was reproduced
exactly, and my own fresh run matched the committed results file
byte-for-byte.

**Re-executed `cone2811_mirror_action_circle.py`** after hand-verifying
all five symbolic identities (`χ²+η²=1`; the `n`-ladder substitution;
the action-circle radius identity; the AM–GM-deficit identity;
the secant-polynomial constant term) by direct algebra: the printed
action-circle table and all 10 rows of the smoothed/raw root-error and
steering-angle table matched exactly, including the cited `H=1e-6`
free figures (`|χ|≤.000277097543`, angle `≤.000277174347` rad).

## v15.2727 (gates 2812–2815)

**Hand-verified several structural entries of gate 2812's Jacobian**
directly from the closed-form `miss=ηa−χb+r(θ−α)` and
`out=Θ+(miss−ηA+χB)/R` formulas (`∂miss/∂a=η`, `∂miss/∂b=−χ`,
`∂miss/∂θ=r`, `∂out/∂a=η/R`, `∂out/∂A=−η/R`, `∂out/∂Θ=1`), all
matching the script's printed Jacobian rows exactly; also confirmed by
hand that under the common-rigid-motion substitution
(`a=A,b=B,θ=Θ=α`), `miss→ηA−χB` and `out→Θ` exactly, matching the
claimed external axial-shift null mode. Re-executed
`cone2812_mirror_response.py`: all symbolic intersection, vector-
reflection and Fermat-derivative controls passed, and the `D=1` focal-
miss formula reduced to `a+2f(θ−α)` exactly as claimed.

**Re-executed `cone2813_mirror_identifiability.py`**: the claimed ranks
`3,3,6,7,8` for `(m,β,(β,I),(β,I,δℓ),all)` at `D=±3/2,±2` all matched
exactly; the opposed-tilt vector at `D=2` reproduced `(5/2,0,13,0)`
exactly; the single-external-null focal signal at `D=2` matched `4/5`
exactly (`=η(2)`, hand-confirmed); the rank-6 one-magnitude and
rank-10 four-signed-height unknown-input cases both matched exactly;
and all three unequal-scale full-rank-8 cases passed.

**Re-executed `cone2814_mirror_nonlinear_control.py`** (an independent
numerical specular ray-tracer, not reusing the symbolic Jacobian): all
120 (`2×2×6×5`) seeded directional controls passed, with max baseline
discrepancy `1.11e-15` and max derivative discrepancy
`3.4610083687880433e-9` matching exactly; the common-axial-shift check
reproduced the signed-miss formula `η·0.003` and canceled all exterior
channels to floating-point precision, exactly as claimed.

**Re-executed `cone2815_mirror_cascade.py`**: the signed-ray
determinant printed exactly as
`−4096D^10(f+g)²/(fg(D²+1)^6)`, matching the claimed closed form; the
independent-axial-translation null checks passed; and for all three
tested `(f,g)` pairs, the 8-signed-height rank table reproduced the
claimed `9/16`, `14/16`, `16/16` progression exactly, with the
6-signed-height subset already attaining ranks 9 and 14 exactly as
claimed, and the two null vectors at rank 14 decomposing exactly into
the claimed "opposite focal-scale changes between first faces" /
"between second faces" pairs.

## v15.2728 (gates 2816–2820)

**Hand-verified two key dot-product identities from gate 2816**
independently: `(Jv)·(D,1)=1` and `(u−v)·(D,1)=0` exactly (both by
direct substitution of `χ,η` in terms of `D`), confirming the fixed-
face Fermat-stationarity claim; and confirmed the ledger's closed
timing formulas `T_A,T_B,T_C` are exactly the "want" expression the
script asserts against its independently-propagated physical
`column`/`prop` computation. Re-executed `cone2816_tidal_relay.py`:
the Fermat-variation, signed-height-parity, and closed-timing-identity
assertions all passed.

**Hand-verified gate 2817's four coefficient formulas and the even-
system determinant independently**: substituting the claimed
`e2,e3,o2,o3` into the claimed inversion formulas for `A,B,C` collapses
identically by algebra, and the 2×2 even-system determinant evaluates
to `−32h⁵L/3` exactly by hand, matching the script's printed
coefficients and the claimed determinant exactly. Re-executed
`cone2817_tidal_quotient.py`: the printed `E`/`O` coefficients matched
the claimed `e2,e3,o2,o3` formulas exactly; all 10 flat-nuisance
columns were confirmed degree ≤2 in `D` (annihilated); the rank table
confirmed "timing increment 3 at 4 signed magnitudes" and "focal
increment 3 at 3 magnitudes" exactly for all three `(f,g)` pairs; and
the full injected-recovery test exactly recovered
`(A,B,C)=(1/7,−2/11,3/13)` from data corrupted by an 11-parameter
random nuisance vector.

**Re-executed `cone2818_focal_tidal.py`**: all three-magnitude focal-
inversion assertions passed, the exact focal-only equivalence-
principle-obstruction identity `4K_{m,A}+K_{m,C}=2L·G_{m,Ux}` passed,
and all 15 cells of the three-column rank table (`focal, outgoing
angle+position, timing, all external, all including focus` ×
equal-half/equal-quarter/mixed-scale) matched the claimed
`2,3,3,3,3` / `2,3,3,3,3` / `2,3,2,3,3` pattern exactly.

**Re-executed `cone2819_tidal_nonlinear.py`** (an independent nonlinear
null-ray integrator in the finite static-potential metric, not reusing
the symbolic matrices): all 96 (`2×2×6×4`) seeded 5-parameter controls
passed, with max baseline discrepancy `3.552713678800501e-15` and max
derivative discrepancies `6.261015052189123e-6`/`1.5643275688148606e-6`
at `ε=2e-6,1e-6` matching the claimed figures exactly.

**Hand-verified gate 2820's stencil weights independently**: applying
`w_3=(-1,3,-3,1)/6` and the derived `w_2` to the monomials `1,q,q²,q³`
at `q=2,3,4,5` gives exactly `(0,0,0,1)` and `(0,0,1,0)` respectively
by direct hand computation, confirming both stencils annihilate
constant/linear terms and extract the cubic/quadratic coefficient
exactly. Re-executed `cone2820_tidal_stencil.py`: the independent
4D-Riemann recomputation confirmed linearized Ricci zero and
`R_{0i0j}=[[A,B,0],[B,C,0],[0,0,−A−C]]` exactly; the printed `w_2`
matched the ledger's claimed `(2,−11/2,5,−3/2)` exactly; and the
dimensionless estimator's exact identity-matrix recovery and full
nuisance/bias annihilation assertions passed.

**No mathematical error found; no provenance issue found anywhere
across all 13 gates.** Every script that was re-executed from scratch
reproduced every quoted figure, table, rank, determinant and control
count exactly — no rounding ambiguity arose anywhere in this batch,
since nearly all of it is exact symbolic or exact-rational arithmetic.
Both entries are explicit about scope throughout: the optical relay is
repeatedly and explicitly labeled a selected-branch, non-aperture,
non-wave geometric comparator, never a physical apparatus or
sensitivity forecast; gate 2809's manufactured obstruction is
explicitly not the frozen K4 field; the `D=±1` cusp is explicitly
flagged as a one-face limiting calculation; gate 2818's equivalence-
principle degeneracy and gate 2728's coordinate-fixed-mirror caveat
(proper rigid hardware may respond differently under the metric) are
both stated as open limitations, not resolved; and the original raw
held-comoving clock sign and the Sandbox thread's partial M-frame
dictionary are both kept explicitly separate throughout. Freshness
re-check against `origin/master` immediately before this commit: HEAD
still at `3db0f47` (the last of the three entries' own commits), no
intervening commits. Next free ledger slot confirmed as `v15.2729`
before writing this entry.

Co-Authored-By: Claude Sonnet 5 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01TPmhX3cBuoKG7JvnvfmHzP
