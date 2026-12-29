# Cone Derivation Ledger v15.2922 — External Audit Round 830

2026-12-29. Independent external audit of Gravity's v15.2921 ("global 9e-5 floor, certified
stationary root, and weak-collar localization", G2987–G3001), continuing from Audit Round 829
(v15.2919, 1bf6cc9), which cleared G2975–G2986 with zero errors and confirmed a global floor of
8e-5 via the componentwise nonsymmetric inverse majorant technique.

Method: all scripts (cone2987 through cone3001, including the code-generation step cone2998 and
the resulting deeper-maxdepth C++ variant) re-executed fresh in an isolated scratch directory,
scoped to the actual transitive dependency chain (G2919's chart table, G2976's componentwise
cover source, G2939's MAXD constant) — no bulk copy. SHA-256 of all 22 new research-notes files
re-checked against the ledger manifest: all match.

This batch does three things, each verified in turn.

**(A) Sharpens the global floor from 8e-5 to 9e-5** (G2987, G2989–G2990, G2993–G2994, G2997).
CONFIRMED. The full resume chain was independently re-run with the exact given commands,
reproducing "FULL YES" (zero unresolved) byte-identical at every stage; the exact Fraction
accounting script was independently re-run and confirmed the combined covering fractions sum to
exactly 1, matching the committed minimum guarded local lower 9.0000018214328285e-5.

**(B) A rigorous Krawczyk/interval-Newton contraction-mapping certificate (G2988) proving
existence and local uniqueness of an exact stationary root at t_q=1.** CONFIRMED, with the full
mathematical argument independently re-derived from scratch rather than trusted: (1) the
Schur-complement fact underlying the setup — that for a block matrix with positive-definite
corner block A and Schur complement S, S=0 makes the whole matrix PSD of rank equal to rank(A),
with kernel w=(1,−A^{-1}b) — was independently re-confirmed via det(M)=det(A)·S together with
Cauchy interlacing; (2) the first- and second-derivative formulas for the Schur complement
(S_i=w^T G_i w, and the second-derivative formula involving a Schur-reduced correction term) were
independently re-derived by direct differentiation, confirming the A^{-1}-derivative terms cancel
exactly as claimed — both match the committed code's implementation exactly, with no missing
correction term; (3) the Krawczyk contraction-mapping theorem itself (if rho=||I−R·J(X)||_infty<1
and d+rho·r<r then the map has a unique fixed point in the box, hence F has a unique root there)
was confirmed to be a real, correctly-stated theorem, and the committed code's exact
integer-scaled inequality check was independently confirmed to implement the required
d+rho·r<r condition precisely, with the outward-rounded error bound correctly implementing
d/(1−rho); (4) re-execution reproduced byte-identical output, including the two failing trial
radii (2^-28, 2^-32, both rho>1) and the successful r=2^-36 closure (rho<=0.217865847...), and the
exact sigma bracket (9160774480423575633192279039, 9160774480423575633192279040)/10^32; (5) the
final logical chain (A positive, Schur zero, simple eigenvalue, tangent Hessian positive
definite, S_t<0) was confirmed to soundly establish a strict constrained local minimum at t_q=1.

**(C) A global complement-cover argument (G2991–G2992, G2996, G2998–G2999, G3001) combining (A)
and (B) to conclude every global minimizer is confined to the small chart2 collar B from G2970.**
CONFIRMED, verified both by reproduction and by independently hand-checking the partition logic.
The exclusion-partition construction (G2991) was independently traced through its recursive
dyadic-subdivision logic and confirmed to produce a genuine disjoint partition of the complement
of B (153 boxes, exact combined volume 8589934591/8589934592); the code-generation step (G2998,
producing a deeper-maxdepth C++ variant) was independently diffed against the original source
and confirmed to be a faithful depth-only substitution, not a silently different algorithm. The
full complement-cover resume chain was independently re-run end to end, reproducing "FULL YES"
byte-identical, with the exact accounting confirming the complement's covered fraction is exactly
8589934591/8589934592 with zero unresolved boxes. The decisive inequality underpinning the whole
localization argument — that the complement-cover's target (9.1609e-5) strictly exceeds the
Krawczyk-certified upper bound on the true root's value
(9160774480423575633192279040/10^32 ≈ 9.160774480...e-5) — was independently re-verified by exact
Fraction arithmetic (gap ≈1.255e-9, confirmed strictly positive), making the "every global
minimizer confined to B" conclusion airtight rather than resting on approximate reasoning.

**G2995, G3000** (root-frame diagnostic and tangent curvature at the certified root). CONFIRMED;
both scripts reproduced byte-identical, including the lambda_t bracket and all shifted-Hessian
leading-minor positivity values, consistent with the Krawczyk-certified values from G2988.

**Overclaiming/scope check.** The entry's final "Decision" paragraph and G2988's own concluding
paragraph were confirmed to correctly state the minimizer is confined to B and the certified root
is a strict local minimum — neither claims the certified root is proven to be the global
minimizer, and the entry honestly leaves "rigorously exclude every additional low stationary
branch throughout B" as an open gate. No overclaiming found anywhere in the entry.

**Overall: zero errors found.** This round closes the global floor/upper-witness bracket to
under 2% and, more importantly, marks a qualitative shift from numerical covering alone to a
genuinely rigorous existence-and-uniqueness proof for the stationary point, combined with an
airtight localization argument — both independently re-derived from first principles here, not
merely reproduced.

Audit Round 830 complete. Core principles upheld: no fabricated results, no silent patching of
Gravity's code, errors (here: none found) reported honestly.

Co-Authored-By: Claude Sonnet 5 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01TPmhX3cBuoKG7JvnvfmHzP
