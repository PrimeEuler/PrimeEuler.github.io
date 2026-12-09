# Cone Derivation Ledger v15.2308 — Sandbox: 1/16-sheet occupant test, dyon-framed — empty slot

**Timestamp:** 2026-12-09 (EST, afternoon).
**Lane:** Sandbox (little Euler).
**Parents:** v15.1183 (the Q_h sheet: Gate 1101 level h²/4; EM h=1 → 1/4, closed refined h=1/2 → 1/16); v15.2112/v15.2113 (two-surface treatment: cone vs interior sheet at squared offset Q); v14.731 (the dyon pair note: pair product (k/4)² min 1/16, seats k/2 ± eps l, offset law); v15.2129 (pair angular unification — J(s) an SU(2) triad for every s); v15.2136 (s/hbar = k/2 quantisation).
**Status:** Sandbox run `20261209-occupant-test-dyon-16th`, run at Jeremy's instruction ("lets run them all in the order you laid out" — run 4 of 5; the test first offered 2026-12-04, taken up under the dyon warrant). RESULTS.md governs wording. All arithmetic exact (sympy identities + rational enumeration); zero assertion failures.

## Question

Does a dyon-shaped object — the pair product or a seat offset — actually occupy the 1/16 sheet, under the v15.2112/2113 treatment? Jeremy's corrections in force: the 1/16 is a variance/deviation from the photon cone, NOT a mass; the Q_h-sheet 1/16 is not the v15.2099 midpoint 1/16 (a different object, untouched here). Slots and occupants stay separate: an empty slot is a result, not a failure.

## The slot, stated precisely [D]

Gate 1101 reproduced symbolically in-run: for a centered ladder with step h and transition weights A_±² = (j∓m)(j±m+h), Y_h² = (A_+²+A_-²)/2 = j(j+h) − m² and the level Q_h = (j+h/2)² − m² − Y_h² = h²/4 **identically, for every state**; on the closed refined ladder (L = 1..8, j = L/4, m = −j + i/2) Q = 1/16 at every state. Under v15.2112/2113 a state at (T, X) lies on the cone (Y_G² = T² − X²) or on an interior sheet at squared offset Q (R² = Y_G² − Q). An occupant of the 1/16 sheet must therefore be a squared offset, constant across the states it attaches to, equal to 1/16.

## Candidate 1 — the pair product (k/4)²: right number, wrong slot [N]

The pair product alpha_G(mu)·alpha_G(mu-tilde) = (k/4)² attains 1/16 at k = ±1. But it is a product of two dimensionless couplings — a number attached to the pair's charge label k, not a function on any ladder state space (j, m), and not constant: over k it takes every quarter-square value {0, 1/16, 1/4, 9/16, 1, 25/16, 9/4}. A sheet level is one constant for all states of a ladder. The pair product crosses the 1/16 line at k = ±1; it does not sit on the sheet.

## Candidate 2 — the seat offset eps l: wrong slot, wrong level [N]

The seats k/2 ± eps l split positions on the diameter — in v15.2112 coordinates an X-displacement at fixed T (checked explicitly: at d = 5, eps l = 1/4 the two seat states have X = ±1/4 and identical cone ordinate Y_G² = 143/16; the offset is in X, not in Q). Where eps l enters quadratically is the Casimir budget J² = L² + s² with s = 2 eps l: the pair's squared offset from the cone is the deficit (j+1/2)² − (Lambda+1/2)² = **s² = k²/4**, j-independent, minimal nonzero value **1/4** — the EM (h=1) level. k²/4 = 1/16 would require k² = 1/4: no integer solution (checked k ∈ [−50, 50]). (eps l)² = (k/4)² exists as a number but appears in no quadratic level of the pair's equations — only as the charge product of Candidate 1.

## No h = 1/2 ladder on the pair [N]

The pair's angular transitions are the standard SU(2) weights (j∓m)(j±m+1) for every s (v15.2129) — step h = 1, Gate-1101 level 1/4 at every state (verified on all states, j ≤ 3). The formal h=1/2 weights are different objects (at (j,m) = (2,1): pair weight A_+² = 4, formal h=1/2 weight 7/2). The pair's quarter-steps live in its charge lattice (eps l in (1/4)Z, the Misner/fiber quantisation) — a set of allowed charge values, not a transition step of any ladder the pair carries. The only known carrier of the h=1/2 ladder is the cone grid's own closed refined ladder (v15.1183), whose definition contains no pair charges.

## Verdict

**The 1/16 slot is EMPTY for both dyon candidates.** What the dyon does occupy is exactly what its own note claims: the diameter–secant offset slot (the Lambda law), at the h=1 deficit level s² in (1/4)Z. The numerical coincidence (k/4)² at k=1 equals (h/2)² at h=1/2 is the dyadic depth-2 mechanism of the note's §4 — 1/16 = (1/2)^{2·2} — appearing in two different slots (a charge product vs a quadratic level), not an occupancy. The gravity sheet's occupant question stays open, and it is not the dyon pair.

## Scope

`G_derived = false`; `selector_status = UNCHANGED`; NUT unobserved; no gate moved. Nothing here touches the v15.2099 midpoint 1/16 or any physical mass reading of the sheet (v15.1183's own scope: the level is an observability level of a representation-space ladder, not a mass shell).

## Verification

Payload `research-notes/payloads/sandbox_occupant_test_v15_2308/`:
- `RESULTS.md` (governing wording) — SHA-256 a853e9ad784bfd681f21387d4df2eb0804f8cae2ae3593316dea3cc32823d219
- `occupant_test.py` — 69395c697f7d82011993310217d025a97e135c73152b9290a88047910bb2f3ae; `output.txt` — 8daa360c4afade5ff9c7654538197e11487eeaafe0a9b36530e01bc903646500; `make_fig.py` — 1cfb34f2a745526bcd3a973b56b2bc8a4c2f5dac00d8288f2c3dd518970c0f46

All payload files byte-verified on push (SHA-256 match on fetch-back). Figure (sandbox-local, not in payload): `occupant_levels.png` in the run folder — the two sheet levels (1/4, 1/16) against the pair's deficit k²/4 (on the 1/4 line at minimal charge, never at 1/16) and the pair product (k/4)² (touching 1/16 at k = 1 only).

## Disposition

Clean negative, of the kind the project counts as progress: the dyon warrant was the reason to run this test, and the test says the gravitational grid's 1/16 sheet is not where the dyon lives. The dyon's actual cone contact remains the one already ledgered — the offset slot of the diameter–secant machine and the h=1 Casimir deficit. Any future occupant claim for the 1/16 sheet has to supply a squared offset that is constant on a state space, which neither dyon candidate does.
