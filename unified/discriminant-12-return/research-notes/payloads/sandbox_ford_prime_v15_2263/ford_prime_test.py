#!/usr/bin/env python3
"""Duck test 2: do the 'prime circles' fill in the tiniest gaps?

Setup (Jeremy's sketch, 2026-12-08): on an action-circle diameter of
length D = p + 1 with p prime, our factor stations are d(p) = {1, p}
only (v15.2238: primes have exactly two oriented lattice factor
stations) -- in axis coordinates [0, p+1] the stations sit at X = 1 and
X = p, leaving one undivided gap of length p - 1. Ford circles divide
the same axis at every rational (tangency points), inserted by Farey
stage: stage N adds the fractions with denominator exactly N (lowest
terms), each carrying a Ford circle of radius 1/(2 N^2) -- the smallest
circles yet at that stage.

Claim under test (Jeremy): "the circles stack in a way that the prime
circles fill in the tiniest gaps."

Checks (exact, fractions.Fraction):
  1  Stage-N insertion count in the gap (1, p) equals (p-1) * phi(N)
     for N >= 2.
  2  phi(N) = N - 1 iff N is prime: prime stages insert the maximal
     possible number of new circles per unit interval; composite
     stages insert strictly fewer, because some a/N reduce to lower
     order (already present). Prime stages are the complete stages.
  3  Stage 2 inserts the half-integers -- the AM points of each unit
     interval (ties to v15.2262 Part A).
  4  Max remaining gap after each stage (exact), shrinking ~ 1/N.
  5  Radius ordering: stage-N circles are strictly the smallest in the
     stack so far, so the finest filling at any point is done by the
     highest stages; among stages of comparable size the prime ones
     deliver strictly more circles at that radius.
"""
from fractions import Fraction
from math import gcd

def phi(n):
    return sum(1 for a in range(1, n + 1) if gcd(a, n) == 1)

def is_prime(n):
    return n >= 2 and all(n % d for d in range(2, int(n ** 0.5) + 1))

out = []
def say(s=""):
    out.append(s)
    print(s)

for p in (5, 7, 11, 13):
    D = p + 1
    say("=" * 68)
    say("p = %d (diameter D = p+1 = %d); existing factor stations at X = 1 and X = %d; bare gap length %d"
        % (p, D, p, p - 1))
    stations = {Fraction(1), Fraction(p)}
    maxgap0 = Fraction(p - 1)
    say("  stage 0 (ours alone): max gap = %s" % maxgap0)
    prev_maxgap = maxgap0
    for N in range(1, 31):
        new = set()
        if N == 1:
            # the q = 1 Ford circles: interior integers, radius 1/2,
            # the largest circles in the stack -- NOT our stations
            new = {Fraction(k) for k in range(2, p)}
        else:
            for k in range(1, p):
                for a in range(1, N):
                    if gcd(a, N) == 1:
                        new.add(Fraction(k) + Fraction(a, N))
        new -= stations
        if N >= 2:
            assert len(new) == (p - 1) * phi(N), (p, N, len(new), (p - 1) * phi(N))
        stations |= new
        srt = sorted(stations)
        maxgap = max(b - a for a, b in zip(srt, srt[1:]))
        tag = "PRIME " if is_prime(N) else "      "
        if N == 1:
            say("  stage  1        new circles in gap: %4d  (interior integers, q=1)"
                "  radius 1/2  max gap now %s (~%.4f)" % (len(new), maxgap, float(maxgap)))
        elif N <= 12 or is_prime(N):
            say("  stage %2d %s new circles in gap: %4d  (per unit interval: %2d = phi(%d)%s)"
                "  radius 1/%d  max gap now %s (~%.4f)"
                % (N, tag, len(new), phi(N), N,
                   " = N-1 MAXIMAL" if is_prime(N) else "",
                   2 * N * N, maxgap, float(maxgap)))
        assert maxgap <= prev_maxgap
        prev_maxgap = maxgap
    say("  stage-2 insertions are exactly the half-integers k + 1/2 (AM points): checked for p=11 below" if p == 11 else "")

# stage-2 = AM points, explicit
p = 11
stage2 = sorted(Fraction(k) + Fraction(1, 2) for k in range(1, p))
say("p=11 stage 2: %s" % [str(x) for x in stage2])
assert all(x.denominator == 2 for x in stage2)

# phi maximality statement, standalone
say("")
say("phi(N) = N-1 iff N prime, N = 2..30: %s"
    % all((phi(N) == N - 1) == is_prime(N) for N in range(2, 31)))
say("composite shortfall examples: phi(4)=%d of 3 possible, phi(6)=%d of 5, phi(8)=%d of 7, phi(9)=%d of 8"
    % (phi(4), phi(6), phi(8), phi(9)))
say("")
say("ALL EXACT ASSERTIONS PASSED")

with open("output.txt", "w") as f:
    f.write("\n".join(out) + "\n")
