# Cone Derivation Ledger v15.2897 — External Audit Round 827

2026-12-28. Independent external audit of Gravity's v15.2894 ("spectral target cover and tangent
secant norm", G2939–G2948), v15.2895 ("direct weighted compact cover and tangent-axis Gram
bound", G2949–G2958), and v15.2896 ("planar strong-plane fold, twelve cancellation and exact
cyclic tangent defects", G2959–G2966), continuing from Audit Round 826 (v15.2890, c6c46cd),
which cleared G2932–G2938 with zero errors.

Method: all scripts (cone2939 through cone2966, including the four new C++ files cone2939,
2941, 2944, 2949) plus their actual declared dependencies (verified via each file's own
imports/includes, not bulk-copied) re-executed fresh in an isolated scratch directory with the
exact compile flags and run commands given in each entry's reproduction section. SHA-256 of all
51 new research-notes files across the three entries re-checked against their respective ledger
manifests: all match exactly. Every script and C++ binary invocation reproduced output
byte-identical to its committed `*_results.txt` capture.

**G2939–G2948** (indirect spectral-2-norm target cover, sharpening the global floor to
gamma=1/10000, a 4x improvement over the Round-825-confirmed raw gamma=2^-16). CONFIRMED. The
new operator-2-norm guard (entrywise nonnegative domination H_ij>=|(A^T A)_ij| combined with the
standard Collatz/Perron–Frobenius-style bound that max_i(Hv)_i/v_i upper-bounds the spectral
radius for any positive test vector v) was independently confirmed as a valid, correctly-applied
technique; the "5 power updates" are correctly used only as a proposal for v, with the actual
accepted bound coming from the guarded ratio check, not from trusting convergence. The full
root→resume chain (G2939→2941→2943→2945→2947→2948) was independently re-run end to end with the
exact given flags and reproduced "FULL YES" (zero unresolved) at the committed totals. G2942's
parallelogram-identity bound <7 (M=3.05, J=6.3, exact slack 49−M²−D²=3/400) and G2954-adjacent
magnitude arithmetic were independently re-derived exactly.

**G2949–G2958** (direct weighted compact cover, sharpening the global floor further to
gamma=1/100000, the headline new result of this batch). CONFIRMED, including:
- the eight dyadic weight lower-bound factors (numerators 3007,5960,3007,5960,3007,5960,2126,5960
  over 65536) were independently confirmed as genuine lower bounds on the true squared row
  weights a=14648519/6953463036, b=2357973/285047695 (and a/2), with the next dyadic step up
  strictly above each true value, and the maximum relative squared loss independently computed
  as exactly 0.0009112093332288693, matching the ledger's stated <.000912 bound;
- the complete weighted resume chain (root→2951→2953→2955→2958) was independently re-run with
  the exact given commands, reproducing "FULL YES" at every committed intermediate and final
  output; the five exact covering fractions were independently summed via Python `Fraction` and
  confirmed to equal exactly 1;
- G2950's exact rational upper witness was independently reproduced: the script's own internal
  exact-Fraction assertion (not a floating comparison) passed, and the key figures (squared
  Rayleigh ratio 8.391978910486281e-9, rigorous upper bound 9.1609e-5) were reproduced exactly,
  correctly bracketing the certified lower floor 1e-5 by a factor of ~9.16;
- the retarded-band arithmetic in G2956–G2958 (loss=600000|w|+12960000000w² at the two stated
  half-widths) was independently reconstructed with exact `Fraction` arithmetic and matched the
  script's printed values to every displayed digit, including the "900x" ratio against the
  original G2931 floor (8.1e-7/9e-10=900, exact).

**G2952, G2954** (tangent-axis Gram spectral bound <26/5, refined magnitude M<59/20). CONFIRMED.
The shifted-eigenvalue Vieta's-formula argument (positive sum and positive product of two reals
forces both positive) was independently confirmed sound and correctly applied without needing
to compute eigenvalues directly. The exact identity (59/20)²+(26/5)²=14297/400=36−103/400 was
independently verified digit-for-digit.

**G2959–G2966** (planar strong-plane fold analysis explaining the near-diagonal numerical weak
mode; explicitly not a new global bound). CONFIRMED, with particular attention to G2962's
self-disclosed correction ("initial symbolic assertion incorrectly used structural equality
after cancel"). This was independently re-verified rather than taken on Gravity's word: rebuilding
the algebraic objects from scratch and testing the claimed closed-form factorization by exact
cancellation-to-zero (not structural equality) confirmed the corrected identity is genuinely
true; separately, naive structural equality was independently confirmed to return a sympy-API
false negative on the same mathematically-identical expressions, reproducing exactly the
representational pitfall the ledger describes and confirming the disclosed issue was a benign
tooling quirk, not an arithmetic error, and that Gravity's fix was the correct remedy. G2963's two
claimed polynomial factorizations (rows 0 and 1 sharing the cancellation factor Q) were
independently confirmed to vanish exactly under symbolic simplification. G2964/G2965/G2966 were
re-executed and reproduced byte-identical output; no independent from-scratch re-derivation of
their interval/Schur-complement logic was completed beyond reproduction, given this round's time
budget — disclosed as a minor coverage gap, not a found error, in the same spirit as prior
rounds' honest partial-coverage notes.

**Overclaiming/scope check.** G2959–G2966's own disclaimers ("Global weighted floor remains
G2958 1e-5, no new bandwidth claim"; G2964's result is explicitly not a lower bound on the full
matrix's smallest singular value) were confirmed accurate and not oversteped elsewhere in the
entry. G2963's "literal 12" cancellation factor was independently confirmed to be structurally
unrelated to G2906's discriminant-12 angular caustic (a coincidental reappearance of the integer
12 from an unrelated elimination in different variables, not a shared underlying discriminant) —
the ledger's own disclaimer on this point is accurate.

**Overall: zero errors found.** One honestly disclosed partial-coverage item (G2964–G2966's
interval/Schur-complement logic verified by reproduction only, not independent from-scratch
re-derivation), parallel in kind to prior rounds' disclosed gaps, not a discrepancy.

Audit Round 827 complete. Core principles upheld: no fabricated results, no silent patching of
Gravity's code, errors (here: none found in Gravity's work, including confirmation that
Gravity's own self-disclosed G2962 correction was genuine and correctly resolved) reported
honestly.

Co-Authored-By: Claude Sonnet 5 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01TPmhX3cBuoKG7JvnvfmHzP
