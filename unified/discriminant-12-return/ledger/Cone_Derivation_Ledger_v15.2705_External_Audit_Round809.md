# Cone Derivation Ledger v15.2705 — External Audit Round 809

**Scope:** independent verification of `v15.2704` (gates 2794–2798,
"Uniform radial-gap slope, finite detector root displacement and unity
tolerance"). This entry: extends the root-only transversality slope to
a directed, generalized cone-support certificate valid on a near-zero
*band*, not just at the exact root; refines that slope over the full
interval `[1.064,1.08]`, certifying `g_s>.0612` (and `g_t>.05667`)
everywhere there, not only near the known root; uses this uniform
positive slope, together with uniform finite-optical/clock error caps,
to bound the displacement of *every* finite-estimator zero from the
true exact root inside that interval, for a range of conformal arm
lengths `H`; converts that displacement bound into a measured-unity
tolerance on `D=R/w`, on the conditional confocal secant-product
overlay, and on the Weyl electric/magnetic angle; and finally runs a
separate, explicitly-labeled "not a signed displacement certificate"
manufactured toy model illustrating how frequency-correction and
time-tagging shift a naive detector's centroid bias.

**Hash-verified all 10 deposited files** (5 new `.py` + 5 new `.txt`)
— all matched the ledger's claimed SHA-256 exactly.

**Independently re-executed all 5 deposited scripts from scratch**, in
the same isolated scratch directory, with all required frozen
dependencies already present from prior rounds (no new transitive
dependency gaps this round):
- `cone2794_radial_band.py`: the 16-slab cover of `[1.064,1.08]`
  required no splits (confirming the claim that band `.0004` needs no
  splitting), and the minimum directed slopes at bands `.0004`, `.001`,
  and the full ball `.1` reproduced `.01650410589219763`,
  `.009160167371267713`, and `-.007618405216263015` exactly, matching
  the entry's three cited figures digit-for-digit.
- `cone2795_full_slope.py`: refining only the weak full-band slabs down
  to width `1/8000` as needed gave a final cover of exactly 28 slabs
  with minimum directed slope `.061212026225495236`, matching the
  claimed figure and slab count exactly; `.0612.../1.08=.05668`
  independently confirms the derived `g_t>.05667` claim.
- `cone2796_detector_displacement.py`: three small built-in toy
  `mincost` identities were hand-checked independently before running
  (piecewise-constant integral minimization over length-`1/2` and
  `3/2` subsegments, and a measured-slab-constrained case), all
  matching the asserted values by direct computation. The full
  nine-row displacement table (`H=1e-8` through `1.5e-5`, both fixed
  and free mirror protocols) matched the ledger's table to every
  displayed digit, and the two intermediate figures cited in the main
  text (`H=1.5e-6` free: uniform `.002349573003`, piecewise-integrated
  `.002142672983`) also matched exactly.
- `cone2797_measured_confocal.py`: all six free-protocol rows of the
  measured-unity-tolerance table (`abs(D-1)`, `abs(x_A/h)`, AM–GM
  deficit, `abs(cos∠(A,B))` at `H=1e-8` through `1.5e-5`) matched the
  ledger's table to every displayed digit; the two cited normalized
  secant products (`1-deficit` at `H=1e-7,1e-6`) were independently
  recomputed as `.999997842277` and `.999830499715`, matching exactly.
- `cone2798_centroid_bias.py`: the symbolic beta-kernel and
  fixed/free time-density moment identities (including the free
  mixture's exact mean-`L/2` identity, independently hand-verified as
  `1/4+3/4·∫2(1-v)v dv=1/4+1/4=1/2`) all passed; the four manufactured
  shift/H ratios converged to the claimed analytic values
  (`5/6`, `-1/2`, `-16/15`, `-1/2`) within `2e-5` at `H=1e-5` as
  claimed, and the two cited tagged-shift residuals matched
  `~2.40e-11` (free) and `~6.37e-11` (staggered fixed) exactly.

For gates 2794–2796, my own freshly re-executed intermediate output
(`cone2794`'s and `cone2795`'s accepted-slab rows) was additionally
byte-for-byte diffed against the actual committed
`cone2794_radial_band_results.txt` and `cone2795_full_slope_results.txt`
artifacts (which `cone2796`/`cone2797` consume as input) and found
identical, confirming the pipeline's intermediate state as well as its
final figures.

**No mathematical error found; no provenance issue found.** The entry
is explicit about scope throughout: the full-interval slope result
does not itself establish monotonicity of `D` or `S`, only a sufficient
one-sided integration bound between true and measured zeros; the
displacement/tolerance tables are explicitly conditional on a measured
zero existing inside the certified interval, not unconditional
root-finding; the asymptotic `O(H(1+log(1/H)))` discussion is explicitly
flagged as a bound, not an asymptotic equality; and the centroid-bias
model in gate 2798 is explicitly and repeatedly flagged as a separate,
simplified manufactured illustration, not a signed displacement
certificate for the real detector. The original held-comoving clock
sign (G2779) remains explicitly unresolved and is not touched by this
entry. Freshness re-check against `origin/master` immediately before
this commit: HEAD still at `17e2fe8` (this entry's own commit, landed
during the standing hourly poll that triggered this round), no further
intervening commits. Next free ledger slot confirmed as `v15.2705`
before writing this entry.

Co-Authored-By: Claude Sonnet 5 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01TPmhX3cBuoKG7JvnvfmHzP
