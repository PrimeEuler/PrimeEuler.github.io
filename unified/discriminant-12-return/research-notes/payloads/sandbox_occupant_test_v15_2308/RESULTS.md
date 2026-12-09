# 1/16-sheet occupant test, dyon-framed — RESULTS (governing wording)

**Run:** `20261209-occupant-test-dyon-16th` (Sandbox, 2026-12-09). The
test offered 2026-12-04 and taken up under the dyon warrant: does a
dyon-shaped object — the pair product or a seat offset of the v14.731
pair note — actually occupy the 1/16 sheet, under the v15.2112/2113
two-surface treatment? All arithmetic exact (sympy identities +
rational enumeration); producer `occupant_test.py`, zero assertion
failures.

## The slot, stated precisely [D]

v15.1183 Gate 1101: a centered ladder with step h and transition
weights A_±² = (j∓m)(j±m+h) has Y_h² = (A_+²+A_-²)/2 = j(j+h) − m² and
the quadratic level Q_h = (j+h/2)² − m² − Y_h² = **h²/4, identically,
for every state** (reproduced symbolically in-run). EM h=1 gives the
1/4 level; the closed refined ladder h=1/2 gives 1/16. Under
v15.2112/2113, a state at (T, X) lies on the null cone
(Y_G² = T² − X²) or on an interior sheet at squared offset Q
(R² = Y_G² − Q). An occupant of the 1/16 sheet must therefore be a
**squared offset, constant across the states it attaches to, equal
to 1/16**. The 1/16 here is the Q_h-sheet level of v15.1183 — a
variance/deviation from the photon cone, not a mass (Jeremy's standing
correction) — and is not the v15.2099 midpoint 1/16, a different
object that this test does not touch.

## Candidate 1 — the pair product (k/4)²: right number, wrong slot [N]

The pair product α_G(μ)α_G(μ̃) = (k/4)² attains 1/16 at k = ±1. But it
is a **product of two dimensionless couplings** — a number attached to
the pair's charge label k, not a function on any ladder state space
(j, m), and not constant: over k it takes every quarter-square value
{0, 1/16, 1/4, 9/16, 1, …}. A sheet level is one constant for all
states of a ladder. The pair product crosses the 1/16 line at k = ±1;
it does not sit on the sheet.

## Candidate 2 — the seat offset εl: enters in the wrong slot, at the
## wrong level [N]

The seats k/2 ± εl split **positions on the diameter** — in the
v15.2112 coordinates, an X-displacement at fixed T (verified: the two
seat states at d=5, εl=1/4 have X = ±1/4 and identical cone ordinate
Y_G² = 143/16; the offset is in X, not in Q). Where εl enters
quadratically is the Casimir budget J² = L² + s² with s = 2εl: the
pair's squared offset from the cone is the deficit
(j+½)² − (Λ+½)² = **s² = k²/4**, j-independent, minimal nonzero value
**1/4** — the EM (h=1) level. k²/4 = 1/16 would need k² = 1/4: no
integer solution. (εl)² = (k/4)² exists as a number but appears in no
quadratic level of the pair's equations — only as the charge product
of Candidate 1.

## No h = 1/2 ladder on the pair [N]

The pair's angular transitions are the standard SU(2) weights
(j∓m)(j±m+1) for every s (v15.2129: J(s) is an SU(2) triad) — step
h = 1, Gate-1101 level 1/4 at every state (verified on all states,
j ≤ 3). The formal h=1/2 weights (j∓m)(j±m+1/2) are different objects
(e.g. at (j,m)=(2,1): pair weight 4, formal h=1/2 weight 7/2). The
pair's quarter-steps live in its **charge lattice** (εl ∈ (1/4)ℤ, the
Misner/fiber quantisation) — a set of allowed charge values, not a
transition step of any ladder the pair carries. The only carrier of
the h=1/2 ladder is the cone grid's own closed refined ladder
(v15.1183), whose definition contains no pair charges.

## Verdict

**The 1/16 slot is EMPTY for both dyon candidates.** What the dyon
does occupy is exactly what its own note claims: the diameter–secant
offset slot (the Λ law), at the h=1 deficit level s² ∈ (1/4)ℤ. The
numerical coincidence (k/4)²|_{k=1} = 1/16 = (h/2)²|_{h=1/2} is the
dyadic depth-2 mechanism of the note's §4 — 1/16 = (1/2)^{2·2} —
appearing in two different slots (a charge product vs a quadratic
level), not an occupancy. Per the standing rule, the empty slot is
the result: the gravity sheet's occupant question stays open, and it
is not the dyon pair. Nothing here touches the v15.2099 midpoint 1/16
or any physical mass reading of the sheet.

## Scope

`G_derived = false`; `selector_status = UNCHANGED`; NUT unobserved;
no gate moved. Parents: v15.1183 (sheet), v15.2112/v15.2113
(treatment), v14.731 (pair note), v15.2129/v15.2136 (pair angular
structure and s/ħ = k/2 quantisation).
