# Ford stack on the prime diameter: do the prime circles fill the tiniest gaps? — RESULTS (governing wording)

Run: `20261208-ford-prime-filling` · Producer: `ford_prime_test.py`
(exact, fractions.Fraction) · Output: `output.txt` · Figure:
`ford_prime_stack.png`.

Setup (Jeremy's sketch, 2026-12-08): on an action-circle diameter of
length D = p + 1 with p prime, our factor stations are d(p) = {1, p}
only (v15.2238) — in axis coordinates [0, p + 1] the stations sit at
X = 1 and X = p, leaving one undivided gap of length p - 1 where no
existing divisions line up. Ford circles divide the same axis at every
rational tangency point, inserted by Farey stage: stage N adds the
fractions of denominator exactly N (lowest terms), each carrying a
circle of radius 1/(2N^2), the smallest in the stack so far.

Claim under test (Jeremy): "the circles stack in a way that the prime
circles fill in the tiniest gaps."

## Verdict: TRUE in the Farey-stage sense, with the mechanism named

Verified exactly for p = 5, 7, 11, 13 (diameters 6, 8, 12, 14), stages
N = 1..30:

1. **Stage counts.** Stage N inserts exactly (p - 1) * phi(N) new
   circles into the gap (asserted in-run for all N >= 2): phi(N) per
   unit interval. Stage 1 inserts the interior integers (q = 1, radius
   1/2, the largest circles in the stack — and not our stations: the
   Ford stack puts its biggest circles in the middle of our bare gap).
   Stage 2 inserts exactly the half-integers — the AM points of each
   unit interval (v15.2262 Part A again).

2. **Prime stages are the complete stages.** phi(N) = N - 1 iff N is
   prime (checked N = 2..30). At a prime stage, every residue a/N is in
   lowest terms, so the stage delivers its full possible count of new
   circles, all at the smallest radius yet, 1/(2N^2). At composite
   stages the count is thinned by reduction: phi(4) = 2 of 3 possible,
   phi(6) = 2 of 5, phi(8) = 4 of 7, phi(9) = 6 of 8, phi(12) = 4 of
   11. The contrast is stark in the gap (p = 11): stage 11 (prime)
   inserts 100 circles; stage 12 (composite) inserts 40, at a smaller
   radius. Stage 13 (prime) inserts 120.

3. **Gap closing.** With the integer stage included, the maximum
   remaining gap after stage N is exactly 1/N (all four primes,
   N = 1..30): the bare gap p - 1 closes uniformly, and the finest
   subdivisions at every point of the closing are made by the highest
   stages — where the prime stages are the ones that arrive in full.

## The honest boundary

Not "only prime circles are in the tiny gaps": composite-denominator
circles are present at every fine scale too (e.g. stage 9 inserts
phi(9) = 6 per unit interval, as many as prime stage 7 — but at a
smaller radius and still short of its own maximum 8). The exact
statement is maximality: a stage fills completely iff its denominator
is prime. Jeremy's intuition is the phi function: primality is exactly
the condition that no fraction at that scale was already claimed by a
smaller denominator, so the prime circles are the ones that fill their
scale in full — and the tiniest gaps are filled at the highest scales.

## Summary sentence

On the prime diameter, where our factor divisions leave one bare gap,
the Ford stack fills it stage by stage; the filling is complete exactly
at prime denominators (phi(N) = N - 1), thinned at composite ones, and
the maximum gap closes as exactly 1/N. The prime circles do fill in the
tiniest gaps — in full count, where composites arrive thinned.

## Scope

Classical Farey / Ford / totient facts, assembled against our
prime-diameter station setup; the assembly and the stage counts against
d(p) are this run's, the ingredients are standard. No cone lift; no
selector or gate content. G_derived = false; selector UNCHANGED.
