# Cone Derivation Ledger v15.2820 — External Audit Round 821 (G2872–2878)

2026-12-25. Independent external audit of Gravity's v15.2819 (3bf94fa,
G2872–2878, quantitative retarded bandwidth, centered phase and angular
conditioning). Last audited state: Round 820 v15.2818 (4bee304,
G2860–2871, no discrepancies).

## Method

All 14 new files' SHA-256 matched the ledger manifest exactly (no
tampering). All 7 new scripts (cone2872 through cone2878) plus declared
dependencies were copied into an isolated scratch directory and
re-executed fresh with `OPENBLAS_NUM_THREADS=1`. This entry is unusually
dense with chained arithmetic constants (Lipschitz bounds L0e, L0k, L1e,
L1k; remainder bounds re, rk, RE, RK; composite constants Kd, Ke, A, B;
final thresholds like "|omega|<=3e-12 eta gives perturbation
<=.480018762"), so every chain was independently re-derived with exact
rational arithmetic rather than accepted from the printed output:

- **G2872**: re-execution reproduced the exact box-covering counts
  (north 1/20000: 76/4/79/depth11; south 1/40000: 141/7/147/depth16)
  giving delta=1/40000; confirmed gamma=delta/4=1/160000 follows the
  same structural derivation as G2869's chord-separation bound.
- **G2873**: rewrote the segment-integration physics from scratch
  (not importing the committed `moments()`) and matched the static/
  first-moment polynomials exactly; reimplemented the Gram-matrix
  Lipschitz bound via a different method (weighted Gram-Schmidt
  projector) and reproduced L0e=401/200, L0k=2869/1000, L1e=37363/1000,
  L1k=72083/1000 exactly. Hand-verified re=48·18²/2+72·18=9072 and
  rk=60·18²/2+48·18·6+144·18+72·6=17928, and confirmed 6·re=54432<55000,
  6·rk=107568<108000 are valid conservative round-ups, not errors.
- **G2874**: independently re-derived Kd=92/(eta·gamma)=14720000/eta and
  Ke=42+289·Kd symbolically; confirmed "289" is a valid round-up of the
  exact 2+(L0k+2L0e)/0.024=288.625. Rebuilt A(eta), B(eta) from scratch
  and matched at eta=1/2, 1/4, 1/10; exact Fraction substitution at
  eta=1/2, |omega|=3e-12·eta gives A|omega|+Bomega²≈0.48001876181,
  matching the claimed .480018762 to the stated precision.
- **G2875**: fully re-executed (not subsampled); every table entry
  reproduced to ~8 significant digits, consistent with this gate's own
  framing as a sampled diagnostic, not a certificate.
- **G2876**: hand-verified re=1296, rk=4104 at the centered |u|<=6 bound
  (confirmed by direct formula substitution, not a naive rescaling of
  the 18-based values, since re has a quadratic u-term); RE=7776,
  RK=24624 and L1e=5059/250, L1k=45109/1000 all reproduced exactly via
  an independent Gram-Schmidt pass on T1-12T0.
- **G2877**: leaf bookkeeping verified exactly for both charts
  (north 7321+376=7696+1; south 16419+675=17093+1); an independent
  finite-difference construction of the normalized Plucker map (fresh
  code, not the committed interval machinery) found sigma_min well
  above 1/10 at random interior and dense boundary points.
- **G2878**: independently recomputed margin=(3/4)(1/20)(17/375)=
  17/10000 and D0=(3/2)(L0k+2L0e)=10.3185; fresh exact-Fraction
  reconstruction of the perturbation chain confirmed margin-upper≈
  0.00095275935 exactly as claimed.

## Findings

Zero discrepancies, arithmetic or logical, found anywhere in G2872–2878.
No overclaiming found: the gates explicitly marked diagnostic (G2875)
versus certified (G2872/2873/2874/2877/2878) are correctly distinguished
in the ledger's own prose, and all "conservative, not maximal" framing
matches what the derivations actually establish.

## Decision

Lane A/Sandbox should continue. No corrections needed to G2872–2878.

Co-Authored-By: Claude Sonnet 5 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01TPmhX3cBuoKG7JvnvfmHzP
