# Cone Derivation Ledger v15.2954 — External Audit Round 835

2026-12-30. Independent external audit of Gravity v15.2953 (57e67e5), "analytic root-centered determinant, curvature-pair allocation, and enlarged canonical collars (G3047-3053)". This is the first ledger entry audited since External Audit Round 834 (v15.2952, 2c5fceb), which covered v15.2949-v15.2951.

## Method

Cloned the full dependency chain into an isolated scratch directory (not the working checkout) and re-executed the actual committed bytes end to end, rather than re-reading and agreeing: regenerated `cone2919_chart_coeffs.txt` (hash `6441d819...` matched prior rounds), `cone3011`/`cone3027`/`cone3034` moment tables (2367 nonzero ordered coefficients, max discrepancy 8.674e-19, matching G3034), the G3038-corrected root bracket (displacement 1.589224247816317e-08, matching the corrected bracket Round 834 certified — reran the original buggy G3025 bracket too, for comparison, and got displacement 1.5888763774780893e-08, confirming the two are still distinct as expected), G3036's conditioned-Schur collars (certified halfwidth 7.450580596923828e-09 both faces), and G3042-G3044's residual-Hessian radii (certified radius bits [21,18], matching Round 834).

Verified the G3038 precision fix genuinely propagates into this new work by reading (not assuming) the import chain: `cone3036_conditioned_schur.py` imports the buggy `dec` from `cone3025_quad_crossing` but immediately rebinds it module-globally to the fixed `exact_dec` (`dec=exact_dec; C.dec=exact_dec`), and `exact_dec` itself opens a fresh `localcontext(precision=200)` per call, so it is thread-safe regardless of the `ThreadPoolExecutor(2)` used throughout this pipeline (including the new `cone3047_run_taylor.py`/`cone3050_run_taylor6.py`). All downstream serialization (`ipt`) resolves to the fixed function.

Built `cone3047_full_taylor.cpp` and `cone3050_full_taylor6.cpp` via the committed `cone3047_build_taylor.py` source-transformation script from the already-audited `cone3043_transfer_jet3.cpp` template; both generated files hashed identically to the ledger's stated manifest (`5e4a00b9...`, `65b63442...`), confirming the build step is deterministic. Confirmed by direct inspection that the disclosed segfault fix (`static P val[2][9][9][2][5]`) is genuinely present in the generated source, not just claimed. Compiled clean with the specified flags (`-O3 -std=c++17 -ffp-contract=off -fno-fast-math`) and ran the full pipeline: `cone3047_run_taylor.py` (1397 lines/branch, matching `11*127`), `cone3048_determinant_growth.py`, `cone3049_curvature_pair_allocation.py`, `cone3050_run_taylor6.py` (2321 lines/branch, matching `11*211`), `cone3050_determinant_growth6.py`, `cone3050_curvature_pair_allocation6.py`, `cone3052_adaptive_allocation.py`, `cone3051_growth_rebase.py`, `cone3053_degree_replay.py`. All 12 new/regenerated source files (the two generated `.cpp` files plus 10 `.py` scripts) hashed byte-identically to the ledger's manifest.

## Numerical reproduction

All headline claims reproduced exactly:
- G3048: degree-5 determinant tails aligned 1.5850067293882445e-10, separated 8.476572792929829e-11 (ledger: 1.58501e-10, 8.47657e-11); first passing Euler radii rho=1/128 aligned (3.0517578125e-05), rho=1/16 separated (2.44140625e-04) — exact match.
- G3049: curvature-pair radii rho=3/8 aligned (.00146484375), rho=3/4 separated (.0029296875) — exact match; gain factors over Euler verified by direct division: 48.0x and 12.0x exactly, matching the stated "factors 48 and 12".
- G3050: degree-6 model, 210 coefficients, curvature-pair radii rho=3/8 aligned (.0029296875), rho=1/2 separated (.00390625) — exact match.
- G3052: separated rho=3/4, halfwidth .005859375, no shift (shift numerator exactly 0, confirming "interior"), residual 0.9046852056846943 (ledger: ...6949, last-digit float noise, immaterial). Aligned rho=1/2, halfwidth .00390625, full normal budget selected (fraction 1.0), residual 0.9242378952816859 (ledger: ...6405).
- G3051: fixed homogeneous/canonical radii reproduced exactly: aligned .003906243804359832, separated fixed homogeneous .005859374928042681 / canonical .0047597453985329. Gain factors reproduced to stated precision: 255.99959396252595x and 155.96733721912608x (ledger: 255.999594, 155.967337).
- G3053: both branches report exactly 1386 shared degree<=5 coefficients PASS (2772 total) plus 150 degree-0..2 overlap checks per branch against G3036 — exact match.

Two exact dyadic numerators (G3052's aligned normal-budget eta, and G3051's aligned eigenvalue-growth-lower numerator) did not reproduce bit-for-bit: relative differences of 6.6e-16 and 6.2e-13 respectively. Traced this to the heuristically *proposed* curvature frame (from a numerical eigendecomposition) differing in its last bits between runs/machines — exactly the nondeterminism the entry's own manifest discloses ("numerical proposal frames can vary on replay"). This does not affect soundness: each run's proposed frame is independently exactly verified by the same rigorous interval row-bound check, so a different valid frame yields a different-but-still-valid certificate, not an error. The reported approximate magnitudes (~1.31697e-10, etc.) and all claimed radii/gains matched regardless.

## Hand-derivation checks

- G3047 product-tail and reciprocal-tail bounds: re-derived both from first principles (L1-submultiplicative algebra). Product: true tail of A*B (restricted to degree<=p) is bounded by sum_{i+j>p,i,j<=p} a_i b_j (cross term from the low*low convolution) plus tau_A*(sb+tau_B)+tau_B*sa (all terms touching either tail) — matches the code and ledger text exactly. Reciprocal: using ||1/A||_1 <= 1/(|a0|-N) (geometric-series bound, N = L1 mass of A's non-constant part) and 1/A - Q_low = (1/A)*(-(A*Q_low - 1)), giving new tail <= (tail of A*Q_low)/gap — matches exactly.
- G3048 Euler identity Q_d=Hessian(p_d)/(d(d-1)): checked by hand on p(x,y)=x^3 y (d=4): Hessian = [[6xy,3x^2],[3x^2,0]], u^T H u = 12x^3y = d(d-1)*p. Confirmed.
- G3049/G3052 curvature-pair-allocation exactness: verified by hand on a concrete 3-variable degree-4 monomial c*x^2*y*z under three different factor-pairing choices (x,x | x,y | y,z) — all three reconstruct the identical value c*x^2*y*z when the resulting quadratic form y^T M y is evaluated, confirming the claimed pairing-independence is a genuine polynomial identity, not merely numerically observed.
- G3052 row-bound derivation: re-derived V^-1=(I-E)^-1 W from E=I-WV, giving the Neumann bound ||V^-1||_inf <= ||W||_inf/(1-||E||_inf), then the row refinement row_i(V^-1)=row_i(W)+row_i(E)V^-1 with ||rM||_1<=||r||_1||M||_inf, giving M_i = ||row_i(W)||_1 + ||row_i(E)||_1 ||W||_inf/(1-||E||_inf) exactly as stated.

## Overclaiming check

Scope section explicitly keeps the global accepted exterior volume unchanged at 9.199377433570621% (verified: 103575781954673/2^50), explicitly states global crossing remains unproved, and correctly scopes the 256x/156x gains as relative to the G3046 canonical radii specifically, not as an absolute or global result. No overclaiming found.

## Verdict

No errors found in G3047-G3053. All committed source/result/certificate file hashes matched the stated manifest exactly (the four large non-committed coefficient tables were not independently regenerated against their stated hashes this round, consistent with the "regenerate rather than commit" precedent, but the downstream certificates built from them reproduced correctly). The segfault-to-static-storage fix is genuinely present. The G3038 threading fix correctly propagates into this new pipeline. Two exact-numerator non-reproducibilities traced to disclosed heuristic-frame nondeterminism, immaterial to soundness.

Co-Authored-By: Claude Sonnet 5 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01TPmhX3cBuoKG7JvnvfmHzP
