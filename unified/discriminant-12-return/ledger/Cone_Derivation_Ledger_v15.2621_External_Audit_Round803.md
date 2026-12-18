# Cone Derivation Ledger v15.2621 — External Audit Round 803

**Scope:** independent verification of `v15.2620` (gates 2728–2736) —
"Directed continuum derivative, strict monotonicity and unique level
crossings." Strengthens Round 802's certified `0<D(t)<1` on `(1,1.06]`
to the main new theorem: **`D` is `C¹` and strictly increasing on
`[1,1.06]`, with `D'(t)>36(t-1)` for `1<t≤1.06`**, hence the previously
certified level crossings (for `1/3` and `1/2`) are unique on this
interval, plus a sharpened `1/√3` bracket from a new opposite-wavevector
parity argument. The `1/√2` crossing remains explicitly unresolved.

**Hash-verified all 18 deposited files** (9 `.py` + 9 `.txt`) against the
ledger's claimed SHA256 digests — all matched exactly.

**Hand-derived two central identities independently of any script:**
- Gate 2728's differentiated-kernel identity `K_s-2K=-4K+e^{-2u}(2+cL)g(d)`.
  With `K(s,u)=e^{-2u}h(d)`, `d=s-u`, differentiating in `s` gives
  `K_s=e^{-2u}h'(d)`. Substituting Round 802's own confirmed identity
  `h'(d)=(2+cL)g(d)-2h(d)` gives
  `K_s=e^{-2u}(2+cL)g(d)-2e^{-2u}h(d)=e^{-2u}(2+cL)g(d)-2K`, i.e.
  `K_s-2K=-4K+e^{-2u}(2+cL)g(d)`. Matches exactly, and `K(s,s)=0` follows
  immediately since `d=0⇒h(0)=0` (also Round 802). Confirms "no boundary
  term" claim.
- Gate 2731's exact logarithmic-derivative identity
  `α(s)=sD_s/D=2+s[(Q·Q_s)/‖Q‖²-(W·W_s)/‖W‖²]`, for `D=s²‖Q‖/(2‖W‖)`.
  Taking `ln D=2 ln s+ln‖Q‖-ln‖W‖-ln2` and differentiating in `s` gives
  `D_s/D=2/s+(Q·Q_s)/‖Q‖²-(W·W_s)/‖W‖²`; multiplying by `s` gives exactly
  the claimed formula. Also hand-confirmed the quantitative corollary of
  gate 2734: since `D_t=D_s/t=αD/(st)` and `eps=t-1`,
  `D_t/eps=α(D/eps²)·eps/(t log t)`; because `log(t)/eps∈[1/t,1]` (G2722),
  `eps/(t log t)≥1/t≥1/1.06`, giving `D_t/eps≥α(D/eps²)/1.06`, matching
  the claimed chain exactly.

**Independently re-executed all nine deposited scripts from scratch**, in
dependency order, in an isolated scratch directory, with the required
frozen dependencies (`cone2671_local_solid.py`, `cone2708_anchor_bounds.py`,
`cone2713`–`cone2718`, `cone2721`–`cone2726`) present and unmodified,
regenerating `cone2722`/`cone2725`/`cone2726` result logs needed by later
scripts as the entry's own reproduction instructions specify:
- `cone2728_derivative_tail.py`: joint envelope mass/weighted-mass caps
  and the six-row `t=1.01..1.06` derivative-cap table matched exactly
  (e.g. `t=1.06: 0.266721901796`).
- `cone2729_reference_derivative_tail.py`: all six `J`-indexed reference
  derivative tail caps matched exactly (`J=128: 0.001168387715`).
- `cone2730_local_derivative.py`: the four `qlog` point values
  (apex `-4`, `1.02: -4.7406962825`, `1.04: -5.4726150552`,
  `1.06: -6.2015073163`) and both centered finite-difference error bounds
  (`≤1.14e-11`, `≤6.66e-10`) matched exactly.
- `cone2731_monotone_certificate.py`: the full 15-slab adaptive cover of
  `[1,1.06]` matched exactly, including every `alpha_lower` row
  (`1.9294,...,0.2642,...,0.2982`), zero unresolved slabs, and minimum
  `α` lower `0.26422862383180984`.
- `cone2732_derivative_control.py`: the two independent numerical
  controls (100 full 22D differentiated ODE checks, max error
  `1.245e-13`; 100 positive-envelope integration checks, max excess
  `1.39e-17`) matched exactly.
- `cone2733_crossing_refinement.py`: all ten new point evaluations and
  all three sharpened crossing brackets (`1/3∈(1.037,1.04)`,
  `1/2∈(1.045,1.05)`, `1/√3∈(1.048,1.055)`) matched exactly, with no
  certified `1/√2` crossing — confirmed the apparent last-digit
  roundings (e.g. `.327282282` vs. computed `...10938113`) are exactly
  the established outward-rounding display convention, not errors.
- `cone2734_monotone_replay.py`: the exact-`Fraction` replay confirming
  contiguous `[1,1.06]` coverage, positivity throughout, and the
  corollary bounds `145<D/eps²<378`, `D_t/eps>36` matched exactly.
- `cone2735_parity_pair_bound.py`: the exact integer reconvolution
  recovering shell mass `H` from `P=H*H` succeeded (all internal
  assertions passed), and both sharpened parity-pair caps matched
  exactly (`t=1.04: 0.000940956018`, `t=1.06: 0.002610994861`).
- `cone2736_final_replay.py`: independently re-ran `cone2715_local_interval.py`
  and confirmed its `Pnorm(1.04)`/`Pnorm(1.06)` values fall exactly
  inside the entry's hardcoded brackets (not fabricated constants); the
  final parity-refined enclosures (`t=1.04:[.340872365,.382913125]`,
  `t=1.06:[.676741645,.908194063]`), the uniform upper bound `0.908194063`,
  and the confirmed `1/√2` straddle all matched exactly.

**Confirmed internal consistency:** the sharpened point enclosures from
`cone2733` are consistent with the strict-monotonicity ordering from
`cone2731`/`cone2734`; the tightened uniform upper bound `0.908194063`
(from `cone2736`) is strictly tighter than Round 802's `0.983930`, as
claimed, and does not contradict any previously certified interval.

**No error found; no collision.** The entry is explicit about scope: it
certifies strict `C¹` monotonicity and a quantitative growth rate for
`D(t)` on the stated frozen linear model under the same binary64/outward
`mpmath.iv` arithmetic assumptions as prior rounds — not an extension
beyond `t=1.06`, not a resolution of the `1/√2` crossing (explicitly left
open), and no physical, gravitational, or gauge claim. Freshness
re-check against `origin/master` immediately before this commit: HEAD
still at `08bcfe4`, no intervening commits. Next free ledger slot
confirmed as `v15.2621` before writing this entry.

Co-Authored-By: Claude Sonnet 5 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01TPmhX3cBuoKG7JvnvfmHzP
