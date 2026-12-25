# Cone Derivation Ledger v15.2818 — External Audit Round 820 (G2860–2871)

2026-12-25. Independent external audit of Gravity's v15.2816 (24e81b0,
G2860–2865, two-quadrature direction-plane inverse, global immersion,
generic global uniqueness) and v15.2817 (b4a4d57, G2866–2871, explicit
global quadrature inverse, retarded continuation). Last audited state:
Round 819 v15.2814 (3bf85c9, G2847–2859, no discrepancies). Intervening
v15.2815 was a liveness note only.

## Method

All 20 new files' SHA-256 matched the ledger manifest exactly (no
tampering). All 10 new scripts (cone2860 through cone2870, excluding
G2865 and G2871 which have no scripts — they are pure analytic proofs
given in full in the ledger prose) plus declared dependencies were copied
into an isolated scratch directory and re-executed fresh with
`OPENBLAS_NUM_THREADS=1`. Independent re-derivations (not just re-running
the committed scripts) were performed for the load-bearing claims:

- **G2860**: independently verified by fresh polynomial division that d
  exactly divides all 15 Plucker minors, not just a sample.
- **G2861**: independently reproduced the Groebner+FGLM singleton-fiber
  claim at the (1/3,1/4) target via a differently-coded script; basis
  matches exactly.
- **G2863**: independently confirmed rank-3 (nonzero smallest singular
  value of [P,P_u,P_v]) at 8 random directions via direct floating
  construction, consistent with the exact Bernstein certificate; leaf/
  split bookkeeping checked exactly for both charts.
- **G2864**: independently re-derived the C^TC eigenvalue formula
  sigma^2=(tau±sqrt(tau^2-4Delta^2))/2 via SymPy from scratch (exact
  match); confirmed the equal-magnitude/±pi/2-phase maximization of
  sigma_min via AM-GM on |Delta|<=tau/2; independently verified the
  W-metric projector similarity identity symbolically.
- **G2866**: independently verified the tensor identity E+_ij E+_lm +
  Ex_ij Ex_lm = Pi_il Pi_jm + Pi_im Pi_jl - Pi_ij Pi_lm from a
  from-scratch construction of p,q,k,E±,Pi at 5 random directions
  (max error 6.7e-16).
- **G2867/2869**: independently reimplemented the rational inverse
  recovery formula (different code, not calling the committed
  `recover()`) and reproduced exact rational recovery at a nontrivial
  quadrature point and an axis direction.
- **G2868**: independently verified the leaf/split bookkeeping
  (accepted+outside=splits+1) exactly for both charts.

**G2865** ("analytic immersion + singleton fiber implies generic global
uniqueness") and **G2871** ("nonzero-frequency global inverse on
compact phase-margin sets") carry no scripts and were checked by
line-by-line logical reconstruction rather than re-execution, since that
is the only form of verification such a claim admits:

- G2865: reconstructed all three proof steps. The Lebesgue-number
  argument correctly bounds colliding pairs away by delta>0 (compactness
  of the bad set B). Step 2's openness of S correctly uses disjoint
  neighborhoods of distinct points (valid in a Hausdorff space); the
  real-analytic identity theorem correctly propagates germ-matching to
  limits once distance is bounded below. Step 3's "closed + measure-zero
  implies nowhere dense" is valid because a manifold's coordinate measure
  gives every nonempty open set positive measure. No gap found.
- G2871: the contradiction argument *derives* s=t from f_0's injectivity
  (rather than assuming it), which correctly resolves the same-point-vs-
  different-point concern before the single-ball linear estimate is
  applied. f_0's immersion property at the limit point s is inherited
  because X_eta is closed and contained in the already-established
  independent-quadrature immersion locus. The integrated-derivative
  Lipschitz bound is a standard real-vector mean-value inequality (valid
  once real/imaginary parts are stacked, avoiding complex-differentiability
  subtleties). No gap found.

## Findings

Zero discrepancies, numerical or logical, found anywhere in G2860–2871.
Differences in re-executed numeric gates (G2862, G2870) were floating-
point/optimizer-path noise only (~1e-8 relative), consistent with the
ledger's own framing of those as diagnostic rather than certified. No
overclaiming found: scope disclaimers (static vs. finite-frequency,
identifiability vs. physical recovery, conservative vs. optimal margins)
match what is actually proven.

## Decision

Lane A/Sandbox should continue. No corrections needed to G2860–2871.

Co-Authored-By: Claude Sonnet 5 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01TPmhX3cBuoKG7JvnvfmHzP
