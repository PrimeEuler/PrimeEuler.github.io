# Cone Derivation Ledger v15.2814 — External Audit Round 819 (G2847–2859)

2026-12-25. Independent external audit of Gravity's v15.2812 (c53be20,
G2847–2853, complex conic continuation, oblique vacuum transfer, directional
rank) and v15.2813 (ecb5bd6, G2854–2859, direction/polarization inverse,
antipodal obstruction, uniform Bernstein gain certificate). Last audited
state before this round: v15.2740 Round 818 (e165020, G2842–2846, no
discrepancies). Intervening v15.2741–2811 were liveness notes only.

## Method

All 26 new files' SHA-256 matched the ledger manifest exactly (no
tampering). All 12 new scripts (cone2847_*.py through cone2859_*.py) plus
their declared dependencies (G2833/2838/2839/2840/2841/2843) were copied
into an isolated scratch directory and re-executed fresh with
`OPENBLAS_NUM_THREADS=1`. For the five crux claims, independent re-derivations
were written from scratch rather than trusting the committed scripts:

- **G2847**: independently verified the exact identity Z_+Z_-=r² for
  P=(h(D²-1),2hD), r=h(1+D²), and that (D+i)/(D-i) has unit modulus for real D.
- **G2852**: wrote a fresh SymPy script rebuilding p,q,k and E=A(pp^T-qq^T)+
  B(pq^T+qp^T) independently from G2849's definitions, substituted into the
  stated H4/H5 formulas, and confirmed det H - kz(1+kx)P(kx,ky) ≡ 0 symbolically.
- **G2853**: independently called SymPy's `groebner()` (fresh script) on
  {x²+y²+z²-1, P(x,y), P(y,z), P(z,x)} in both grevlex and lex orders;
  basis is [1] in both — no common solution over any extension of ℚ,
  exactly as claimed.
- **G2858**: independently rebuilt M(k,E) at 20,000 random real unit
  directions (self-caught and fixed a frame-construction bug in the first
  attempt) and confirmed sigma_min never drops below 0.7586, consistent
  with the proven bound sigma_min(M)>3/4; the Bernstein convex-combination
  argument itself is sound (positive coefficients over a convex basis force
  positivity throughout the patch).
- **G2859**: independently re-derived the weighted-LS residual fractions
  14648519/6953463036 and 2357973/285047695 from the stated q=2..7 weight
  recipe (exact match), confirmed both exceed (17/375)² via exact fraction
  comparison, re-derived the 48/72/936/1404/7020 bound chain from the stated
  geometric estimates, and confirmed 0.034-7020×2e-6=0.01996 exactly.

All other gates (G2848, G2849, G2850, G2851, G2854, G2855, G2856, G2857)
were re-executed and cross-checked at least once against an independent
construction rather than accepted on script output alone — including an
independent quaternion-to-rotation-matrix rebuild for G2856's fourth-plane
orientation, which matched the stated R to machine precision.

## Findings

Zero discrepancies. Every re-executed script's output matched the
committed `*_results.txt` files and the numbers quoted in ledger prose,
with differences only at floating-point-noise level (1e-6 to 1e-16,
attributable to optimizer path or BLAS nondeterminism, not logical error).
All five independently-rederived crux claims check out exactly. No
overclaiming found: the disclaimers throughout v15.2812/2813 (complex D
formal not physical; rank is identifiability not direction recovery;
static-profile bound not a physical strain/noise model; conditional on
known direction; no global uniqueness claimed) are accurately scoped to
what the math shown actually supports.

## Decision

Lane A/Sandbox should continue. No corrections needed to G2847–2859.

Co-Authored-By: Claude Sonnet 5 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01TPmhX3cBuoKG7JvnvfmHzP
