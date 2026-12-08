# Cone Derivation Ledger v15.2262 — Sandbox: Ford circles vs the AM/GM ratios — duck test

**Timestamp:** 2026-12-08 (EST, late morning).
**Lane:** Sandbox (little Euler).
**Parents:** v14.620/v14.621 (hbar unit-circle note: AM/GM halves and quarters at consecutive integers, 1/4 = offset^2); v15.1997 (K4 tilt test: gamma(delta) = cosh(psi + delta) law on the record's own K4).
**External prompt:** Jeremy asked what relation Ford circles bear to our X AM/GM ratios. No Ford-circle entry existed anywhere in the record before this test.
**Status:** Sandbox run `20261208-ford-circles-amgm`, deposited at Jeremy's instruction ("lets test it and ledger the results"). RESULTS.md governs wording.

## Question

For consecutive integers j, j+1, our AM/GM family is AM = j + 1/2, GM = sqrt(j(j+1)), AM^2 - GM^2 = 1/4, gamma_j = AM/GM = cosh(psi_j) with psi_j = (1/2) ln((j+1)/j). Ford circles: C[p/q] (lowest terms) is the circle of radius 1/(2q^2) tangent to the x-axis at p/q. Does the Ford picture contain AM, GM, or gamma_j for the pair (j, j+1)?

## A [D, classical]: AM is a Ford point — tangency abscissa and mediant

For Farey neighbours the tangency point of C[p/q] and C[p'/q'] is

    ( (pq + p'q') / (q^2 + q'^2),  1 / (q^2 + q'^2) ),

and the circles are tangent iff |pq' - p'q| = 1 — proved in-run from dist^2 - (r1 + r2)^2 = (det^2 - 1)/(q^2 q'^2), symbolic, residual 0. For the integer pair j/1, (j+1)/1 the tangency point is (AM, 1/2): the tangency abscissa IS the arithmetic mean. The mediant (2j+1)/2 has value AM, and the Descartes gap circle tangent to both integer circles and the axis sits at AM with curvature 8, radius 1/8 (centre distances 5/8 = 1/2 + 1/8, exact). This is classical Ford/Descartes/Farey theory reproduced exactly, not a new result.

## B [N]: GM is not a Ford point of the pair — FALSE as posed

A circle tangent to the axis at x0 = GM and tangent to C[j/1] must have radius r_left = (GM - j)^2/2 = j*(AM - GM); tangent to C[(j+1)/1] it must have r_right = ((j+1) - GM)^2/2 = (j+1)*(AM - GM) (both simplifications exact, residuals 0). The two differ by the exact factor (j+1)/j and agree iff AM = GM, which never holds (AM^2 - GM^2 = 1/4). So no single axis-tangent circle at GM touches both neighbours: the Ford/Descartes picture selects the AM (mediant) point of the gap, and both failed GM radii are controlled by the same defect delta = AM - GM.

## C [N]: gamma_j at the integer level — translation obstruction

The integer-pair configuration (the two Ford circles plus their mediant circle) at level j is the translate z -> z + j of the j = 0 configuration, so every Euclidean or hyperbolic invariant of it is j-independent: radii 1/2, 1/2, 1/8; centre distances 1, 5/8, 5/8; tangency heights 1/2, 1/5, 1/5; hyperbolic centre distance arcosh 3. But gamma_j^2 = 1 + 1/(4j(j+1)) (exact identity, residual 0) is strictly decreasing: gamma_1 = 3/(2 sqrt 2) ~ 1.0607, gamma_2 ~ 1.0206, gamma_j -> 1. A translation-invariant configuration cannot produce a j-dependent ratio: gamma is invisible at the integer level.

## D [N]: reciprocal pair — tangency data carries AM, gamma only by hand

C[1/j] and C[1/(j+1)] are Farey neighbours (det = 1). Their tangency point is ((2j+1)/(2j^2 + 2j + 1), 1/(2j^2 + 2j + 1)), with x_t / y_t = 2j + 1 = 2*AM exactly, and their mediant is 2/(2j+1) = 1/AM. A 50-digit scan (j = 1..50) of 12 natural Ford quantities of both pairs (radii ratios, tangency coordinates, mediant data, hyperbolic centre distances) found no identity with gamma_j. The one exact bridge, gamma_j^2 = 1 + (1/j - 1/(j+1))/4, is partial-fraction bookkeeping: the Ford side contributes only the reciprocal placement (axis separation 1/(j(j+1))) and the 1/4 is our own offset constant — a weak contact, not a Ford invariant. Likewise psi_j = (1/4) ln(r(1/j)/r(1/(j+1))) is generic log-ratio bookkeeping [I], not a Ford theorem.

## Summary

The Ford picture sees exactly the arithmetic half of our AM/GM split: the AM station is a Ford tangency abscissa and a mediant value. It is blind to the geometric half: GM is not a Ford point of the pair, and gamma_j has no Ford invariant at the integer level (translation obstruction) and none among the natural quantities of the reciprocal pair (scan). Slots and occupants stay separate: the Ford slot at the gap is occupied by AM; the GM/gamma slot is empty, not failed.

## Scope

Classical Ford-circle / Descartes / Farey theory only; Part A is reproduction of known mathematics. No cone lift was performed; no relation to the cone's X stations is asserted beyond the AM/GM family tested. `G_derived = false`; `selector_status = UNCHANGED`; no gate moved.

## Verification

Payload `research-notes/payloads/sandbox_ford_circles_v15_2262/`:
- `RESULTS.md` (governing wording) — SHA-256 bf23aadaeaeab3907e9a0fcc9f6300141cd3a617258308cb03fb69ad47db91cc
- `ford_test.py` (producer; all symbolic assertions pass, clean exit) — SHA-256 89c341af84e88d5ee14f860c98cd382735467afb9edeaf4768caa2d93b9ce0d2
- `output.txt` — SHA-256 3f427bfc1590dacae0f25bdf2d13cb84bc279df99233f61569e36c74c51adb8d
- `make_fig.py` (figure producer) — SHA-256 8e84207c0e1ff7c6c8eed07563392c4831f953d4533be184f8db282a3de0433f

Figure (sandbox-local, not in payload): `ford_amgm.png` in the run folder — j = 2 panels: integer pair with tangency at (AM, 1/2), the mediant circle at AM, and the two unequal dashed GM circles; reciprocal pair with tangency (5/13, 1/13).

## Disposition

Clean split verdict: AM — yes, exactly, and classically; GM and gamma — no, with the obstruction named (translation invariance at q = 1) and the reciprocal-pair scan negative. The Ford circle family is a Farey/mediant (arithmetic-mean) machine; our gamma lives on the geometric side, which the Ford picture does not reach.
