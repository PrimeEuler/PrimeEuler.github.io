# Cone Derivation Ledger v15.2890 — External Audit Round 826

2026-12-28. Independent external audit of Gravity's v15.2889 ("direct compact retarded moment,
40x full-data bandwidth and dimensional bridge", G2932–G2938), continuing from Audit Round 825
(v15.2888, 41de386), which cleared G2906–G2931 with zero errors, including independent
reproduction of the exact dyadic-cover rank certificate establishing global four-plane static
injectivity with safe gamma=2^-16.

Method: cone2932–cone2938 plus their actual declared Python dependencies (cone2873, cone2858,
cone2848, cone2916, and transitively the G2854 formula module and G2876 remainder-bound module,
confirmed via each script's own imports rather than bulk-copying the directory) re-executed fresh
in an isolated scratch directory. SHA-256 of all 14 new files re-checked against the ledger's own
manifest: all match exactly. All seven scripts reproduced output matching the committed
`*_results.txt` captures (G2937's numerical replay differs only in the 5th–6th significant digit
from ordinary floating summation-order noise, not a discrepancy).

**G2932** (direct raw first moment, compression dual). CONFIRMED. The compression dual
H_i(f)=12 sum_j W_ij[D^j]f/W_ii was independently confirmed to recover raw H4,H5 exactly at zero
frequency (the script's own internal self-check `project(f0)==12·[D^i]f0` passed on re-run). The
stated bound "‖Σq_jL_j‖²_F ≤ Σ‖L_j‖²_F for unit q" was checked carefully for wording rather than
assumed sloppy: it is correct as a composition of the triangle inequality
(‖Σq_jL_j‖≤Σ|q_j|‖L_j‖) with Cauchy–Schwarz (Σ|q_j|‖L_j‖≤‖q‖·√(Σ‖L_j‖²)=√(Σ‖L_j‖²) since ‖q‖=1),
and held in 200,000 independent random trials with no violation (max observed ratio 0.855<1).

**G2933** (exact Bernstein sphere certificates, single-plane bounds M<34, D<97, and
sqrt2-scaled <47, <134). CONFIRMED. The underlying exact-rational branch-and-bound cover
routine (reused from G2858, not reimplemented) was independently re-run and its leaf-count
invariant re-verified; all four claimed strict bounds were independently corroborated by
evaluating the actual polynomials at 2,000,000 random sphere points, with all empirical suprema
sitting comfortably inside the claimed bounds.

**G2934** (compact pair perturbation, alpha-split, four-plane M<76, D<215). CONFIRMED. The
elementary bound sin(alpha)>=alpha(1−alpha²/6) for alpha<=3/8 was independently verified across
the interval (confirmed exactly at the endpoint: sin(3/8)=0.366273>bound 0.366211). The
four-plane reconciliation was checked explicitly rather than assumed: concatenating 3 unscaled
planes (bound 34) with 1 sqrt2-scaled rolled plane (bound 47) in quadrature gives
sqrt(3·34²+47²)=75.346<76 and sqrt(3·97²+134²)=214.90<215, exactly matching the stated four-plane
bounds with no normalization error.

**G2935** (full weighted quotient Bernstein bounds, single-plane M<3.1, D<8.3, four-plane
M<18/5, D<48/5). CONFIRMED. The four-plane combination with /sqrt3 normalization was
independently reconstructed: 2·3.1/sqrt3=3.5796<3.6 and 2·8.3/sqrt3=9.584<9.6, matching exactly.

**G2936** (headline 40x full-data half-retention bandwidth improvement). CONFIRMED via exact
`Fraction` arithmetic reconstruction of the entire chain: g=gamma/32=1/1,280,000 exact (gamma=
1/40000); B=4(7776+24624)=129600 exact; loss at |omega|=3.6e-8 computed exactly as
119302488/244140625=0.488662990848, matching the ledger to every displayed digit; retained
fraction 0.511337009152 likewise exact. The claim "at 1/14000000 ... still positive (.03001077551)"
was independently confirmed to refer to the *retained* fraction (0.03001077551020408 exactly),
not the loss — correctly worded, not an error. The "40x improvement" arithmetic (3.6e-8/9e-10=40)
checks out exactly.

**G2937** (numerical replay). Correctly labeled diagnostic-only; re-execution differences from
the committed capture are consistent with ordinary floating-point summation-order noise. Both
reported operator maxima are comfortably below the proven bounds (234, 10.6) as claimed.

**G2938** (dimensional bridge to physical Hz). CONFIRMED arithmetically: the conversion
f=omega·c_light/(2 pi·ell) independently reproduces all four table rows exactly, the 1000x
length-scale ratio gives an exact 1000x frequency ratio, and both E_dimless figures match. One
presentation-only concern is noted, not a correctness finding: the chosen example strain value
1e-21 is exactly LIGO-class sensitivity order of magnitude, which risks inviting a "this proves
detectability" misreading despite the entry's repeated, substantively adequate disclaimers (the
script header, the explicit statement that fixed-strain DC response is zero, and "no strain
noise, displacement noise, or physical mechanical coupling inferred"). The actual computed
quantity (a dimensionless curvature amplitude of 6.48e-37) is correctly presented as exactly
that, not as a detectability claim. Recommend Gravity consider a less suggestively-scaled
example strain in any future presentation of this table, but this is not scored as an error.

**Scope/consistency check.** Gamma=1/40000=2.5e-5 was independently confirmed to sit strictly
below Round 825's own independently-reproduced G2931 certified floor of
2.7612184890308392e-05, so the sharper floor used here is safe, and the entry's own hedge
("pending independent audit of the same cover") is correctly placed rather than overclaimed.
G2936's "no phase floor, includes parallel and antipodal directions" is consistent with Round
825's confirmed scope of the underlying G2931 cover and is not an unaudited extension of it.

**Overall: zero errors found.** No coverage gaps carried forward. One presentation-only
recommendation noted above (G2938's example strain choice), not a mathematical discrepancy.

Audit Round 826 complete. Core principles upheld: no fabricated results, no silent patching of
Gravity's code, errors (here: none found) reported honestly.

Co-Authored-By: Claude Sonnet 5 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01TPmhX3cBuoKG7JvnvfmHzP
