# Cone Derivation Ledger v15.2600 — External Audit Round 800

**Scope:** independent verification of `v15.2598` (gates 2700–2705, a
positive-energy AM–GM complementary-oscillator comparator with Schur
reductions, causal fronts, and sector stop bands) and `v15.2599`
(gates 2706–2712: proof that the comparator cannot be hidden inside
the frozen K4 carrier, an exact SU(3)/SL(3,ℝ) compact-dual Lie-algebra
check, and a conservation-compatible initial-source reference anchor
for the screened Weyl closure with rigorous analytic tail bounds).
Both entries make no change to the frozen K4 gravity model.

**Hand-verified five core identities exactly, independent of the
scripts:**
- The 2×2 Schur-block characteristic polynomial
  `det[[a+b−t,−√b],[−√b,1−t]] = t²−(1+a+b)t+a` and its roots
  `√[2a/(r+d)]`, `√[(r+d)/2]` (`r=1+a+b`, `d=√(r²−4a)`), via
  `r−d=4a/(r+d)` from the product-of-roots identity.
- The divergence intertwining `C_q A(U)=(3L/2·I−qq^T/2)C_q U`: with
  `A=3LM−(3/2)D`, `D·q` reduces via the trace-subtraction to
  `(1/3)(q·Mq)q+L(Mq)`, giving `Aq=(3L/2)Mq−(1/2)(q·Mq)q`, exactly
  matching `(3L/2·I−qq^T/2)(Mq)`; and the scalar contraction
  `q^TAq=L·q^TMq` follows immediately.
- The partial-fraction weights `w_∓=(Ω²−r_∓)/(r_±−r_∓)` from
  `H_ext=(Ω²−x)/[(r_−−x)(r_+−x)]`, confirmed to sum to 1.
- The specific numeric example (`λ=1/3,L=1,Ω²=1/3,d0=2/3,b=2/3`):
  solving `9x²−15x+2=0` by hand gives roots
  `(15∓√153)/18=0.146149…,1.520518…` and weights
  `0.1361966…,0.8638034…` — matching the ledger's claimed values
  exactly.
- The SU(3)/SL(3,ℝ) Killing-type metric `diag(2,2,2,2,6,2,2,2)`: for
  the three `so(3)` generators `−tr(skew²)=2`; for
  `i·diag(1,−1,0)`, `−tr(B²)=2`; for `i·diag(1,1,−2)`, `−tr(B²)=6`;
  for the three `i·(E_{jk}+E_{kj})` generators, `−tr(B²)=2` each —
  matching all eight diagonal entries exactly.

**Independently re-executed all six deposited scripts from scratch**
(all twelve SHA256 hashes confirmed exact beforehand) in an isolated
scratch directory with the required frozen dependencies
(`cone2667_streaming_green.py`, `cone2671_local_solid.py`,
`cone2684_screened_weyl.py`, `cone2685_initial_screened.py`, and the
archived `cone2684_2689_results.txt`) — every single numeric claim in
both entries matched exactly, including:
- `cone2700`/`cone2701`: the illustrative `r=1` zero-frequency triple
  `√(4/3),√(3/2),√2`, the two explicit mass examples at
  `ω/Ω=1.2,1.3`, the `δ=0.5625` common stop band and T-front speed
  `1.25`, all gap-edge/front-speed tables at `δ=0.25,0.5,1,1.5`, and
  the full `κ`-sweep `S`/`V` roots at `δ=1`.
- `cone2706`: all four pole examples' extended frequencies and
  residues (the first matching my independent hand solution exactly),
  the `8,4,6,6,6,0,0,0` grading-commutator ranks, adjoint-centralizer
  dimension `1`, and the 100-sample comparator eigencontrol.
- `cone2707`: all sixteen `(J,t)` reference rows and all nine
  `(N,t)` matched-`D` values in gate 2710's table, matching to every
  displayed digit, including the `N96,t=1.06` `W` diagonal.
- `cone2708`: all six `J`-indexed rational tail-cap values in gate
  2711's table and all eight residual-cap values in gate 2712,
  matching exactly or (for the three largest-band caps) confirming
  the claimed `<394/<154/<48` and `<.890/<.209/<.051` inequalities.
- `cone2709`: the 100-sample ODE control max error
  `4.884981308350689e-15`, matching the claimed `4.885e-15` exactly
  under standard rounding.

A small number of quoted figures across both entries round
conservatively (safely upward, e.g. `8.89e-15` vs. computed
`8.881784e-15`) rather than to nearest — the same benign pattern
already noted in Rounds 798–799, not a computational error.

**No error found; no collision.** Both entries are careful throughout
to label the comparator oscillator as a toy positive-energy
construction distinct from the frozen gravitational carrier, to state
the SU(3) correspondence as a representation-level algebraic analogy
with no physical gauge content, and to flag the reference-anchor
bounds as ideal (ignoring floating-point/quadrature error) and far
too coarse at tested bands to certify the continuum `D(t)` — exactly
matching what the independent reproduction shows. Freshness re-check
against `origin/master` immediately before this commit: HEAD still at
`b817b2e`, no intervening commits.

Co-Authored-By: Claude Sonnet 5 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01TPmhX3cBuoKG7JvnvfmHzP
