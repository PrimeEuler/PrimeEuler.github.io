# Cone Derivation Ledger v15.2899 — External Audit Round 828

2026-12-28. Independent external audit of Gravity's v15.2898 ("full planar Schur cover and
projected-kernel collars", G2967–G2974), continuing from Audit Round 827 (v15.2897, 9207b7b),
which cleared G2939–G2966 with zero errors.

Method: all scripts (cone2967 through cone2974, including the C++ file cone2968) re-executed
fresh in an isolated scratch directory, scoped to the actual transitive dependency chain
(traced back through cone2959/2858/2854/2916/2919 via each file's own imports — no bulk copy),
with the exact compile flags and run invocations given in the entry's reproduction section.
SHA-256 of all 12 new research-notes files re-checked against the ledger manifest: all match.

**G2967** (full planar Schur positivity cover on rectangle r in [9/100,1/10], t in [1/5,1/2],
upgrading G2964's cofactor-only bound to arbitrary polarization compensation). CONFIRMED. The
shifted-Gram certificate H=Q^T W Q − gamma² D^8 M was independently reconstructed from scratch
and confirmed to be a genuine Sylvester-criterion positive-definiteness certificate (all four
leading principal minors, bidegrees (16,0),(32,0),(48,2),(64,4), independently verified correct
from the underlying polynomials and proven strictly positive via exact-integer Bernstein
subdivision reproduced byte-identical to the committed capture, 183 accepted leaves / 182 splits
/ zero unresolved). gamma=9e-5 correctly sits at the lower end of G2962's exact bracket
(9e-5,9.169e-5). Scope correctly restricted to the stated rectangle; not conflated with a
full-sphere or distinct-direction claim.

**G2968** (projected kernel/complement inequality sigma_min(Ctilde) >= a h / sqrt(a²+h²+b²), plus
the outer collar certificate). CONFIRMED, with the underlying linear-algebra argument hand-derived
independently rather than merely trusted: decomposing y=u+zn with n in ker(K), the bound
||u||<=||Ky||/a follows directly from a=sigma_min(K restricted off n); projecting Ly onto v gives
z·Rn = v^T Ly − Ru, so |z|<=(||Ly||+b||Ky||/a)/h by two applications of Cauchy–Schwarz; combining
the two pieces via a further Cauchy–Schwarz step reproduces the ledger's exact final inequality.
This was additionally stress-tested with 3000 random rank-3 K / weak-row L trial matrices: the
derived lower bound never exceeded the true sigma_min of the stacked matrix in any trial. The
disclosed diagnostic-denominator bug ("first diagnostic draft divided by upper; corrected before
final capture") was independently traced in the actual compiled source and confirmed to already
use the correct (lower) denominator in the committed bytes — the fix is genuine, not residual.
All five reproduction invocations of the compiled C++ collar solver were re-run exactly and
matched every committed figure byte-for-byte, including the outer-collar success at target 8e-5
(zero unresolved, min guarded lower 8.0000066969769567e-5) and the intermediate stronger-target
run that genuinely failed to close (8.5e-5 at cap24: 30 unresolved boxes, "FULL NO") before the
cap28 rerun closed it (zero unresolved, min guarded lower 8.5000003749699803e-5).

**G2971** (exact cover accounting, "tests=2*(passed+open)-16"). CONFIRMED as an exact identity in
this specific setting, not an approximation: independently traced that no run actually hit its
per-task resource cap (only depth-limit opens occurred, which increment the test counter, unlike
cap-limit opens), so for the 16-parallel-root binary-subdivision structure used here,
tests=2·leaves−16 holds exactly; the script's own internal exact-equality assertion was confirmed
to pass on all five result files when independently re-run. Retention-fraction arithmetic
(omega<=6.2e-6 at g=8.5e-5 giving exact rational retention, and the 7.6543x ratio against the
prior 8.1e-7 global half-band) reproduced exactly.

**G2972–G2973** (inner collar, including an honestly disclosed failed target). CONFIRMED,
specifically that the disclosed failure is real: independently re-ran the target-9e-5 inner-collar
invocation and confirmed it genuinely leaves 801 unresolved boxes at maximum depth (exact open
volume 801/1048576, "FULL NO") — not glossed over — before the lowered target 8.9e-5 genuinely
closes to zero unresolved with the stated bound 8.9000111842842179e-5.

**G2974** (exact point validation of the projected bound). CONFIRMED; all diagnostic figures
(a, h, b, ||L||_F, projected ~9.1398e-5 vs unprojected ~6.3195e-5) reproduced exactly, and the
claimed rational bracket (9.13e-5, 9.16e-5)² for the exact squared projected bound was confirmed.

**Overclaiming/scope check.** The entry's own disclaimers ("worst-case global floor still 1e-5
G2958, Round827-confirmed; no claim collar contains all weak points"; G2967's "no off-plane or
distinct-direction claim from this planar proof alone") were confirmed accurate and not
overstepped elsewhere in the entry.

**Overall: zero errors found.** No coverage gaps to disclose this round — every claim in
G2967–G2974, including the genuinely-failed intermediate target run, was independently
reproduced and, for G2968's core inequality, independently re-derived by hand and stress-tested
numerically rather than merely reproduced.

Audit Round 828 complete. Core principles upheld: no fabricated results, no silent patching of
Gravity's code, errors (here: none found) reported honestly.

Co-Authored-By: Claude Sonnet 5 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01TPmhX3cBuoKG7JvnvfmHzP
