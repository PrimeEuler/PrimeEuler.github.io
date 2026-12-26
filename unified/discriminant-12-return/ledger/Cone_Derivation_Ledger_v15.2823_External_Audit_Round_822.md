# Cone Derivation Ledger v15.2823 — External Audit Round 822 (G2879–2892)

2026-12-25/26. Independent external audit of Gravity's v15.2821 (195f208,
G2879–2885, odd retarded phase ladder and direct global bandwidth) and
v15.2822 (2002993, G2886–2892, coherent frequency synthesis and joint
inverse). Last audited state: Round 821 v15.2820 (2d2c9f7, G2872–2878,
no discrepancies).

## Method

All 28 new files' SHA-256 matched both ledgers' manifests exactly. All 14
new scripts (cone2879 through cone2892) plus declared dependencies were
copied into an isolated scratch directory and re-executed fresh with
`OPENBLAS_NUM_THREADS=1`. This batch carries two headline "big win"
multiplier claims riding on long chains of Lipschitz/remainder constants,
so those received priority independent re-derivation with exact
`Fraction` arithmetic rather than being accepted from printed output:

- **G2884 ("8000x G2876 halfwidth")**: independently recomputed the
  contraction constant K via exact `Fraction` substitution at eta=1/2,
  |w|=4e-8*(1/2)=2e-8, using the ledger's own stated formula for K;
  obtained K=466215497649/976562500000=0.477404669592576, matching the
  claimed .477404669593. Confirmed 4e-8/5e-12=8000 exactly.
- **G2888/G2890 ("~380000x" at p=8)**: re-executed the p=8 equal-node
  row (c=4159887/1e9) and reproduced K=0.33115264971... and the script's
  own printed "base improvement vs G2884" column of ~381463, which is
  the actual source of the ledger's "lowest node >380000 times" claim.
  Also re-executed the rho=1/2 geometric-design p=8 row (c=348454299/1e9,
  W=.31953400106, S=4.970, Sj=492.231, K=.329130) bit-exact; confirmed
  the ledger makes no specific multiplier claim at that edge beyond
  "much above," which is accurate (actual ratio there is ~124818x).

All other gates were independently checked:

- **G2879**: re-execution matched exactly. The new "(1+x)^2 row norm"
  tensor identity was not independently reconstructed from first
  principles — a first attempt at a from-scratch full-tensor contraction
  computed a different (rotation-invariant) quantity, not the directional
  row norm claimed. This is a gap in independent verification coverage,
  not a found error: the committed script reproduced bit-exact and the
  claim is consistent with all downstream numerics (G2883/2884 build on
  it without contradiction).
- **G2880–2883**: all re-executed exactly; G2883's remainder constants
  hand-verified (48*6^3/6+72*6^2/2=3024, 60*6^3/6+48*6^2*6/2+144*6^2/2+
  72*6*6=12528, scaling by 6*66 to 1197504/4961088 exactly).
- **G2885, G2889, G2891**: numerical diagnostics re-executed in full;
  residual differences from committed output are floating-point order
  noise confined to regimes the ledger's own prose already flags as near
  the numerical floor or solver-iteration-count variation with matching
  final residuals.
- **G2886–2887**: Lagrange bias-cancellation coefficients and derivative
  bound formulas (Te, Tk, Je, Jk, Re, Rk) independently reimplemented
  from ledger prose (not importing the committed module) and matched
  exactly at p=2,3,8.
- **G2892**: the core claim (jointly-constrained least squares has
  residual >= sum of independently-optimized residuals) was verified
  abstractly as an elementary fact — the common-b feasible set is a
  subset of the independent product space, so minimizing the same
  nonnegative sum over a subset cannot beat minimizing over the
  superset — confirming the ledger's PSD restatement is correct.

## Findings

Zero discrepancies found anywhere in G2879–2892, including full exact-
rational confirmation of both headline multiplier claims. One honest
gap: G2879's tensor row-norm identity was not independently
reconstructed from first principles (script output matches, claim is
consistent with everything downstream, but the identity itself was not
re-derived by an independent method). No overclaiming found — the
ledger's own disclaimers (coherent/joint synthesis is a different
inverse problem than single-frequency; eta=0 remains uncertified;
numerical surveys are explicitly distinguished from certificates;
multiplier claims are halfwidth-ratio statements, not noise/sensitivity
claims) are consistent with what is actually derived.

## Decision

Lane A/Sandbox should continue. Recommend that a future gate
independently re-derive G2879's (1+x)^2 row-norm identity by a genuinely
different method (e.g. direct symbolic contraction in a chosen TT basis)
to close the one verification gap noted above; this is a suggestion for
future audit depth, not a finding against the submission.

Co-Authored-By: Claude Sonnet 5 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01TPmhX3cBuoKG7JvnvfmHzP
