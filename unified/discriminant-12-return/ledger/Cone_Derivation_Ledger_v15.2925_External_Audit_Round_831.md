# Cone Derivation Ledger v15.2925 — External Audit Round 831

2026-12-29. Independent external audit of Gravity's v15.2923 ("certified global static minimum",
G3002–G3010) and v15.2924 ("retarded minimum curvature, strong-mode gap, and finite-frequency
absolute gain", G3011–G3020), continuing from Audit Round 830 (v15.2922, f210aec), which cleared
G2987–G3001 with zero errors and confirmed every global minimizer is confined to a small chart2
collar B.

Method: all scripts and C++ binaries re-executed fresh in isolated scratch copies, each scoped to
its actual transitive dependency chain via grep import/#include tracing — no bulk copy. SHA-256
of all 38 new research-notes files re-checked against the ledger manifests: all match. Given the
significance of these claims, two independent verification passes were run, each re-deriving the
key mathematical arguments from first principles rather than only reproducing output.

## v15.2923: the global static minimum is now exactly certified (G3002–G3010)

This entry closes the open gate left by Round 830: it proves the certified Krawczyk-root q_*
(G2988) is the UNIQUE global representative of the static minimum throughout collar B, not merely
confined to it. **CONFIRMED in full**, including the capstone logical argument.

**G3002–G3003** (tighten the floor inside collar B itself to 9.15e-5). CONFIRMED. The resume
chain reproduced byte-identical to committed output at every stage ("FULL YES"), and the exact
accounting script's internal disjointness/containment/volume assertions all passed independently,
confirming the combined covered volume is exactly 1/2^33 with minimum guarded lower
9.150000025554472e-5.

**G3004–G3005** (exact fixed-point-interval Taylor expansion of the shifted determinant
polynomial, with rigorous L1-norm tail bounds). CONFIRMED. The degree-96 total-degree bound was
independently confirmed correct from the chart numerator's actual exponent table (per-coordinate
degree bounds 8,8,8,4, giving degree <=24 per Gram entry and <=96 for the 4x4 determinant); the
tail-bookkeeping multiplication routine was independently read and confirmed to correctly
implement L1-norm submultiplicativity for truncated polynomial products (summing the three
tail-contribution cases without double-counting); re-execution at both d=8 and d=12 reproduced
the committed tail bounds (89249.13<=89250, 0.3368<=0.336781) byte-identical.

**G3006** (strictly positive determinant on an explicit radius-1/256 neighborhood of the root).
CONFIRMED. The quadratic-form decomposition was independently verified to be an exact
polarization identity; the K-shift algebra (absorbing normal-direction coupling via
c_t·u_t − K·u_t^2 = |u_t|·(a−K|u_t|)) was independently confirmed to give the claimed linear
lower bound; the row-sum-based Gershgorin argument for positive-definiteness of the
congruence-transformed matrix, combined with Sylvester's law of inertia to transfer this back
through the (numerically-proposed, independently re-verified) congruence transform, was confirmed
sound. Re-execution reproduced the PASS conclusion exactly; the four row-sum certificate values
differed from the committed run beginning around the 17th significant digit, consistent with the
entry's own disclosure that the congruence frame is a numerically-proposed, platform-dependent
proposal whose accuracy is irrelevant to soundness — only the independently-reproduced `<1`
interval certificate is load-bearing, and it held in both runs. One cosmetic nit: the ledger's
prose quotes one row-sum value to one fewer matching digit than the script's own printed output;
not a correctness issue.

**G3007–G3009** (exact interval-subdivision exclusion of every other stationary point on the top
face and in the interior of B). CONFIRMED. Both covers reproduced byte-identical to committed
output with matching breakdowns (face: 6678 tests/3371 accepted/0 unresolved; interior-corrected:
73482 tests/36773 accepted/0 unresolved), both "FULL YES". The disclosed under-capped interior
run's bug symptom (a genuinely nonzero open-box count from an incomplete "FULL NO" run) was
independently reproduced exactly, confirming the disclosed bug was real and is absent from the
corrected, final committed source. The critical soundness point — that a nonzero component of a
*preconditioned* gradient proves the true gradient is nonzero regardless of whether the
preconditioner itself is accurate (since preconditioner·0 = 0 for any preconditioner) — was
independently confirmed to be exactly the logic implemented, a trivial but correctly load-bearing
fact requiring no accuracy assumption on the proposed frame.

**G3010** (the final global-uniqueness argument). CONFIRMED as logically airtight on independent
re-derivation: (i) positive-definiteness on non-top faces is correctly inherited from the
already-audited G3001 complement certificate, which explicitly includes shared faces; (ii) the
extreme-value argument — any negative value of the shifted determinant on compact B must occur at
an interior or top-face stationary point, both excluded by G3007–G3009, or on a face/neighborhood
already excluded by (i)/G3006 — is a standard, correctly-applied Lagrange-style exclusion with no
gap; (iii) the continuity/segment argument extending positive-definiteness from a neighborhood of
q_* to every other point of the convex collar B, via the nonsingularity of the shifted Gram matrix
along the whole open segment and Sylvester's law of inertia preserving constant signature on the
connected nonsingular locus, is sound and correctly applied. The claim is correctly scoped
throughout as the static compact minimum "up to established chart symmetries," with no
overstatement into frequency-dependent or physical-detection claims.

## v15.2924: finite-frequency curvature, a new rigorous retarded floor, and numerical branch
diagnostics (G3011–G3020)

**CONFIRMED in full.** This entry extends the now-certified static minimum into frequency
dependence.

**G3012** (second-order-in-frequency curvature of the minimizing eigenvalue). CONFIRMED. The
claimed decomposition G(omega)=H+i·omega·K+omega^2·L (with K real and skew-symmetric) was
independently re-derived from the stated frequency-domain Taylor expansion of the transfer
matrix; v^T K v=0 for real v and real skew K was confirmed via the trivial two-line argument;
the second-order coefficient formula (a Schur-complement-corrected resolvent-sum identity from
standard non-degenerate perturbation theory, needed because the first-order term vanishes
identically in the direction of v but not in the orthogonal complement) was independently
re-derived from the eigenvalue equation and confirmed to match the entry's formula and the
committed code exactly. Re-execution reproduced the exact bracket
C≈0.0038477872149965484 byte-identical.

**G3013** (even-in-frequency local analytic branch, second-order coordinate shift). CONFIRMED.
The reality condition A(q,−omega)=conj(A(q,omega)) was confirmed to correctly imply even-in-omega
singular values; the coordinate-shift formula X_2=−H_tan^{-1}·grad_X(C) was independently
re-derived from the implicit function theorem applied to the stationarity condition and confirmed
correct; re-execution reproduced the committed gradient and shift values exactly. The qualitative
conclusion ("for sufficiently small nonzero omega the worst-case gain strictly increases") was
confirmed to follow validly from C>0, and is correctly scoped as local/qualitative with no claim
of a specific radius.

**G3015/G3017** (second-smallest static singular-value floor, s2=0.01, via a 3-dimensional
Courant–Fischer subspace bound). CONFIRMED. The Courant–Fischer dimension-counting (an
(n−k+1)-dimensional subspace bound for the k-th smallest singular value of an n-column matrix,
here n=4,k=2 giving dimension 3) was independently confirmed correctly applied. Both resume
chains (targets 0.005 and 0.01) reproduced byte-identical, closing to zero unresolved with the
committed minimums.

**G3016** (sharper cubic-order Taylor remainder bound replacing a cruder quadratic-only bound).
CONFIRMED. All arithmetic combination constants (rE=3024, rk=12528, final factor 373248) were
independently recomputed term-by-term and confirmed exact; the Bernstein covering bounds (<10,
<31, giving a combined norm bound <34) reproduced byte-identical on re-execution.

**G3018** (rigorous finite-frequency absolute lower-bound certificate — the main new proven
result). CONFIRMED. The weak-mode orthogonal-decomposition argument was independently re-derived
from the SVD structure of the static operator (Parseval's identity on the left singular basis,
combined with the already-certified second-smallest-singular-value floor from G3015/G3017) and
confirmed to validly bound the orthogonal-complement component's norm; re-execution against
independently-regenerated upstream dependencies reproduced every embedded exact-Fraction
assertion and the committed pass/fail frequency thresholds (.000105 passes, .000107 passes,
.000108 fails) and both the absolute floor (7.395e-6 at |omega|<=.00015) and relative-retention
(>=.50024798034 at |omega|<=7.63e-6) results byte-identical. The disclosed re/Fraction
module-shadowing bug was confirmed absent from the final committed script, consistent with the
entry's own account that it was confined to a discarded draft.

**G3019–G3020** (numerical branch-competition diagnostics). CONFIRMED as correctly and honestly
scoped as non-rigorous: both use unconstrained numerical optimization with no interval
certificates, reproduced to expected platform-dependent precision (agreement to ~7-8 significant
figures, consistent with the entry's own BLAS-variance disclaimer), and are kept clearly distinct
from the rigorous G3018 certificate throughout the entry's prose.

**Overclaiming/scope check (both entries).** No overstatement found: the static uniqueness claim
in v15.2923 is correctly scoped to the compact static model "up to established chart symmetries";
v15.2924's qualitative frequency-increase result is correctly scoped as local with no claimed
radius; the numerical branch diagnostics are never conflated with the certified results.

**Overall: zero errors found across both entries.** This round verifies the capstone result of
the whole audit history to date — a complete, rigorous proof that the static global minimum of
the modeled compact operator is unique (up to chart symmetries) — together with its first
extension into frequency dependence, including a new rigorous finite-frequency lower-bound
certificate. Every logical step in the uniqueness argument, and every new perturbation-theory
derivation in the frequency extension, was independently re-derived from first principles in this
round, not merely reproduced.

Audit Round 831 complete. Core principles upheld: no fabricated results, no silent patching of
Gravity's code, errors (here: none found) reported honestly.

Co-Authored-By: Claude Sonnet 5 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01TPmhX3cBuoKG7JvnvfmHzP
