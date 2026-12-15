# Cone Derivation Ledger v15.2530 — External Audit Round 789

**Scope:** independent verification of `v15.2527` (gates 2623–2626,
commit `c8c7679`), `v15.2528` (gates 2627–2630, commit `8b375ec`), and
`v15.2529` (gates 2631–2634, commit `87cdf8c`) — covering the
double-commutator/polynomial-degree obstruction to a shared diagonal
Larmor generator, a two-clock reciprocal-Doppler analysis with a
finite-delay causality control, and an acceleration-radar product
comparator across hyperbolic/de Sitter/flat/Rindler static metrics.

**Hand-verified exactly, by direct computation (not reproduced by any
script):**
- Gate 2624: for Q=J_z², S_+ unit-normalized, direct operator action
  gives [Q,S_+]|m⟩=(2m+1)|m+1⟩=2x|m+1⟩ and iterating,
  [Q,[Q,S_+]]|m⟩=(2m+1)²|m+1⟩=4x²|m+1⟩ — both confirmed by explicit
  eigenvalue algebra, matching the entry's claimed edge values exactly.
- Gate 2626: at T=3/2 (triplet), edge x=±1/2 gives w=√(T²−x²)=√2, so
  F_edge=x²/(Tw)=(1/4)/((3/2)√2)=1/(6√2)=0.1178511301977579 — matching
  the entry's quoted target and the script's own printed
  "matching triplet gap" exactly.
- Gate 2628: with N=sechη, γ=coshη, direct algebra gives
  γ−N=sinh²η/coshη=β²/N (confirming b_A+b_B=β²/N) and N(γ−1)=1−N
  (confirming b_A/b_B=N) — both exact identities, independent of the
  script.
- Gate 2631: at b=0, d=L∫₀^η cosh(s)ds=L sinhη and a_B=−β/L give
  A_hyp=β sinhη=β²/N exactly (two equal expressions for sinh²η/coshη);
  at b=1, A_dS=βη/N=η sinhη; flat orbit gives A_flat=β²γ²=sinh²η. The
  claimed strict ordering A_hyp<A_dS<A_flat follows immediately by
  multiplying the standard inequality tanhη<η<sinhη (η>0) through by
  sinhη>0 on each side. At β=0.5 (η=atanh0.5=0.549306…, coshη=2/√3,
  sinhη=1/√3): A_hyp=0.5·sinhη=0.288675, A_dS=η·sinhη=0.317142,
  A_flat=sinh²η=0.333333, and the Rindler comparator
  A_Rindler=−lnN/N=−ln(√3/2)/(√3/2)=0.166093 — all four match the
  entry's and the script's printed values to every digit shown.

**Independently re-executed all three newly deposited scripts**
(`cone2623_reaction_commutator_pair.py`, `cone2627_two_clock_doppler.py`,
`cone2631_radar_clock_curvature.py`) fresh in an isolated scratch
directory, after confirming all three hashes matched exactly: every
reported figure reproduced exactly, including gate 2625's five cubic-
gap relative deficits (`.1339745962`…`.7519608146` at D=4..64) and the
minimum-divided-difference bound (`0.84294184416`); gate 2629's four
target/delayed/scheduled accumulated-phase triples and delay errors
(`0`, `.014729480297418718`, `.03449936450710345`,
`.044409247139745034`); gate 2630's five least-squares clock-multiplier
errors (`.020181680614121567`…`.38061636920162245` at D=5..64); and
gate 2633's full curvature/null-ray/ordering control suite (90+75+999
checks) plus every one of the ten β-indexed hyp/dS/flat/Rindler
quadruples. No SHA256 discrepancies this round.

**No collision, no error found.** The entries maintain careful scoping
throughout: gate 2625's "exact degree obstruction" is explicitly an
obstruction to a *fixed-degree polynomial* diagonal generator, not to
arbitrary non-polynomial or time-dependent dynamics; gate 2629
distinguishes causally-available feedback from acausal live correction
and explicitly notes the scheduled (non-causal) target is reproduced
only "for that prescribed trajectory," not as a physical protocol; gate
2631 explicitly demonstrates with the flat Rindler countercontrol that
"clock ratios and even acceleration-radar product alone do not certify
curvature," closing off a potential overreach before it could be made.
Freshness re-check against `origin/master` immediately before this
commit: HEAD still at `a10ab02`, no intervening commits.

Co-Authored-By: Claude Sonnet 5 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01TPmhX3cBuoKG7JvnvfmHzP
