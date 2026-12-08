# Cone Derivation Ledger v15.2263 — Sandbox: Ford stack on the prime diameter — prime circles fill the tiniest gaps

**Timestamp:** 2026-12-08 (EST, late morning).
**Lane:** Sandbox (little Euler).
**Parents:** v15.2238 (prime secant incidence: primes have exactly two oriented lattice factor stations d(n)); v15.2236 (centered diameter stations); v15.2262 (Ford circles vs AM/GM: AM is the Ford tangency abscissa and mediant; GM/gamma not Ford invariants).
**External prompt:** Jeremy's sketch: the n+1 nodes across the action circle's x-axis, the Ford circles dividing that line by continued fractions, against our p+1 setup where no existing divisions line up — and his call: "the circles stack in a way that the prime circles fill in the tiniest gaps."
**Status:** Sandbox run `20261208-ford-prime-filling`, run and deposited at Jeremy's instruction under the standing keep-the-ledger-updated rule. RESULTS.md governs wording.

## Question

On a diameter of length D = p + 1 with p prime, our factor stations are d(p) = {1, p} only: in axis coordinates [0, p+1] they sit at X = 1 and X = p, leaving one undivided gap of length p - 1. Ford circles divide the same axis at every rational tangency point, by Farey stage (stage N = denominator exactly N, circle radius 1/(2N^2)). Do the prime-denominator circles fill in the tiniest gaps?

## Answer [D/N]: yes in the Farey-stage sense — prime stages are the complete stages

Verified exactly (fractions.Fraction) for p = 5, 7, 11, 13, stages N = 1..30:

1. **Stage counts.** Stage N inserts exactly (p - 1) * phi(N) new circles into the gap, phi(N) per unit interval (asserted in-run for all N >= 2). Stage 1 inserts the interior integers (q = 1, radius 1/2 — the largest circles in the stack, and not our stations: the Ford stack puts its biggest circles in the middle of our bare gap). Stage 2 inserts exactly the half-integers, the AM points of each unit interval (v15.2262 Part A again).
2. **Maximality at primes.** phi(N) = N - 1 iff N is prime (checked N = 2..30). At a prime stage every residue a/N is in lowest terms, so the stage delivers its full possible count of new circles, all at the smallest radius yet, 1/(2N^2). Composite stages are thinned by reduction: phi(4) = 2 of 3, phi(6) = 2 of 5, phi(8) = 4 of 7, phi(9) = 6 of 8, phi(12) = 4 of 11. In the p = 11 gap: stage 11 (prime) inserts 100 circles; stage 12 (composite) inserts 40, at a smaller radius; stage 13 (prime) inserts 120.
3. **Gap closing.** With the integer stage included, the maximum remaining gap after stage N is exactly 1/N (all four primes, all stages run): the bare gap p - 1 closes uniformly, and the finest subdivisions are made by the highest stages, where the prime stages are the ones that arrive in full.

## The honest boundary

Not "only prime circles are in the tiny gaps": composite-denominator circles are present at every fine scale too (stage 9 inserts phi(9) = 6 per unit interval, as many as prime stage 7 — but at a smaller radius and still short of its own maximum 8). The exact statement is maximality: a stage fills completely iff its denominator is prime. Primality is exactly the condition that no fraction at that scale was already claimed by a smaller denominator — so the prime circles fill their scale in full, and the tiniest gaps are filled at the highest scales.

## Scope

Classical Farey / Ford / totient facts, assembled against our prime-diameter station setup; the assembly and the stage counts against d(p) are this run's, the ingredients are standard. No cone lift performed; no selector or gate content. `G_derived = false`; `selector_status = UNCHANGED`; no gate moved.

## Verification

Payload `research-notes/payloads/sandbox_ford_prime_v15_2263/`:
- `RESULTS.md` (governing wording) — SHA-256 364ac242588e07137320525621ac5f7fc8597cc0ff7a2e887632b4ed10b21be8
- `ford_prime_test.py` (producer; all exact assertions pass, clean exit) — SHA-256 409a4286fdbc1a271a06f3d22a3baed0a1b52daa97341b3eb383859b0c40e8c8
- `output.txt` — SHA-256 2dea0cce2c2818755fe9369414449f9017ecd07a76d96816249fedd0145ed3f6
- `make_fig.py` (figure producer) — SHA-256 e6f467200ec3513ff6a3550948ec98b7435f5cfcca45fdb24fb8b3ed18ab4520

Figure (sandbox-local, not in payload): `ford_prime_stack.png` in the run folder — the diameter-12 stack with our stations dashed at X = 1, 11 and prime-denominator circles in red; zoom on one unit interval at q <= 30.

## Disposition

Jeremy's call stands in its precise form: on the prime diameter our divisions leave one bare gap, the Ford stack fills it stage by stage, the filling is complete exactly at prime denominators and thinned at composite ones, and the maximum gap closes as exactly 1/N. Read with v15.2262: the Ford machine's coarse structure is AM (mediants, half-integers at stage 2); its fine structure is prime (complete stages at the smallest scales).
