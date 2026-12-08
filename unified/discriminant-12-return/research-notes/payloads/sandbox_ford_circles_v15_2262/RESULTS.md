# Ford circles vs the AM/GM ratios — duck test RESULTS (governing wording)

Run: `20261208-ford-circles-amgm` · Producer: `ford_test.py` (sympy exact +
mpmath 50-digit scan) · Output: `output.txt` · Figure: `ford_amgm.png`.

Question (Jeremy, 2026-12-08): what relation do Ford circles bear to our
X AM/GM ratios — the family gamma_j = AM/GM = (j+1/2)/sqrt(j(j+1)) =
cosh(psi_j), psi_j = (1/2) ln((j+1)/j), with AM^2 - GM^2 = 1/4
(v14.620/621, v15.1997)?

## Verdicts

**A — AM placement: IDENTITY (classical Ford/Descartes theory, reproduced
exactly; not new mathematics).** For Farey neighbours the tangency point of
C[p/q], C[p'/q'] is ((pq + p'q')/(q^2 + q'^2), 1/(q^2 + q'^2)), and the
circles are tangent iff |pq' - p'q| = 1 (proved in-run:
dist^2 - (r1+r2)^2 = (det^2 - 1)/(q^2 q'^2)). For the integer pair
j/1, (j+1)/1 the tangency point is (AM, 1/2): the tangency abscissa IS the
arithmetic mean. The mediant (2j+1)/2 has value AM, and the Descartes gap
circle tangent to both integer circles and the axis sits at AM with
curvature 8, radius 1/8 (centre distances 5/8 = 1/2 + 1/8, exact).

**B — GM placement as a Descartes axis point: FALSE as posed.** A circle
tangent to the axis at x0 = GM and tangent to C[j/1] must have radius
r_left = (GM - j)^2/2 = j*(AM - GM); tangent to C[(j+1)/1] it must have
r_right = (j+1)*(AM - GM). These differ by the exact factor (j+1)/j, and
they agree iff AM = GM, which never holds (AM^2 - GM^2 = 1/4). So no
single axis-tangent circle at GM touches both neighbours: the Ford /
Descartes picture selects the AM (mediant) point of the gap, and GM is
not a Ford point of the pair. Both failed radii are controlled by the
same defect delta = AM - GM.

**C — gamma_j as a Ford invariant of the integer pair: OBSTRUCTED.**
The integer-pair configuration (two Ford circles + mediant circle) at
level j is the translate z -> z + j of the j = 0 configuration, so every
Euclidean or hyperbolic invariant of it is j-independent (radii 1/2, 1/2,
1/8; centre distances 1, 5/8, 5/8; tangency heights 1/2, 1/5, 1/5;
hyperbolic centre distance arcosh 3). But gamma_j^2 = 1 + 1/(4j(j+1))
is strictly decreasing in j (gamma_1 = 3/(2 sqrt 2) ~ 1.0607,
gamma_2 ~ 1.0206, gamma_j -> 1). A translation-invariant configuration
cannot produce a j-dependent ratio. gamma is invisible at the integer
level.

**D — Reciprocal pair: tangency data carries AM, gamma only by hand.**
C[1/j] and C[1/(j+1)] are Farey neighbours (det = 1). Their tangency
point is ((2j+1)/(2j^2 + 2j + 1), 1/(2j^2 + 2j + 1)) with
x_t / y_t = 2j + 1 = 2*AM exactly, and their mediant is 2/(2j+1) = 1/AM.
A 50-digit scan (j = 1..50) of 12 natural Ford quantities of both pairs
(radii ratios, tangency coordinates, mediant data, hyperbolic centre
distances) found NO identity with gamma_j. The one exact bridge,
gamma_j^2 = 1 + (1/j - 1/(j+1))/4, is partial-fraction bookkeeping: the
Ford side contributes only the reciprocal placement (axis separation
1/(j(j+1))), and the 1/4 is our own offset constant. Weak contact, not a
Ford invariant. Likewise psi_j = (1/4) ln(r(1/j)/r(1/(j+1))) is generic
log-ratio bookkeeping [I], not a Ford theorem.

## Summary sentence

The Ford picture sees exactly the arithmetic half of our AM/GM split —
the AM station is a Ford tangency abscissa and mediant — and is blind to
the geometric half: GM is not a Ford point of the pair, and gamma_j has
no Ford invariant at the integer level (translation obstruction) and
none among the natural quantities of the reciprocal pair (scan).

## Scope

Classical Ford-circle / Descartes / Farey theory only; Part A is
reproduction of known mathematics, not a new result. No cone lift was
performed; no relation to the cone's X stations is asserted beyond the
AM/GM family tested. G_derived = false; selector UNCHANGED; no gate
moved.
