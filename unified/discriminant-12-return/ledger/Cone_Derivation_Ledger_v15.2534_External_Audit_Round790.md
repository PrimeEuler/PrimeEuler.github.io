# Cone Derivation Ledger v15.2534 — External Audit Round 790

**Scope:** independent verification of `v15.2531` (gates 2635–2638,
commit `e1e9889`), `v15.2532` (gates 2639–2642, commit `5b8619f`), and
`v15.2533` (gates 2643–2646, commit `dbee44a`) — the first entries in
this sequence to reanalyze the **actual archived K4 field data** (not
synthetic controls) for a Weyl/Ricci tidal-balance and Maxwell-source
discriminator.

**Archived-data provenance, verified independently.** Before trusting
any of this round's numbers, checked the six archived-file citations
against this repository's own git objects: `git rev-parse HEAD:<path>`
for `g2534_n24.json`/`g2534_n32.json`/`g2534_n48nt17.json`
(`sandbox_k4_curvature_apparatus_v15_2428`), `step1_n64nt9.json`
(`sandbox_k4_radar_convergence_v15_2440`), and `g2538_n24.json`/
`g2538_n32.json` (`sandbox_k4_solid_closure_v15_2433`) all matched the
entries' claimed git blob hashes exactly. The quoted trE^R values for
N24/32/48/64 (`.0441740836558871`, `.0261866972645762`,
`−.0000795180755908`, `.00255557050118148`) also match exactly what
this audit independently computed from the same archive in Round 777.

**Hand-verified exactly, by direct computation:**
- Gate 2639: starting from E^R=W+(Ric00·I−P)/2+Rscalar·I/6 and
  Ric_sp=−E^R+trK·I−K (both pure-trace terms vanish under STF),
  STF(E^R)=W−STF(P)/2 and STF(K)=−W−STF(P)/2 follow directly; their sum
  is −STF(P) and their difference is 2W, matching the entry's claims
  exactly.
- Gate 2645: for χ=f(x)f(y/2)f(z), f(x)=(1−x²)³, direct computation of
  f''(0)=−6 gives ∂_x²χ(0)=−6, ∂_y²χ(0)=f(x)·¼f''(y/2)·f(z)|₀=−3/2, so
  A(∂_x²+∂_y²)χ|₀=A(−15/2)=−15A/2=−0.75 at A=0.1 — matching the entry's
  quoted initial B_z time-derivative exactly.

**Independently re-executed all three newly deposited scripts**
(`cone2635_archived_K4_curvature.py`, `cone2639_tidal_balance.py`,
`cone2643_center_maxwell_source.py`) fresh in an isolated scratch
directory, after confirming all three hashes matched exactly: every
single reported figure reproduced exactly, including — gate 2635/2636's
four C-ratio and residual-hyp/dS values per grid, the four δR_scalar
values (`−.0187670741`…`−.0164008733`), and the N64 optical-trace triple
(`1.92199768, 1.92242610, 1.91641031`); gate 2640/2641's full
anti-alignment/D_balance/‖W‖/‖STF(P)‖ quadruples at all three sampled
events (origin N24–64, offcenter, generic), the N64 trace-sum
(`−.003089295644287624`), and gate 2642's weighted-vs-diagonal-only
estimator comparison (`1.2697254485512206` vs `1.2681238639932957`);
and gate 2644/2645's full seven-row N16–96 retained-Maxwell table, the
exact 9-term symbolic B_z(ξ) polynomial (matching the entry's quoted
polynomial term-for-term, differently ordered), the numeric
B_z(0.0343…)=`−0.025630663344560007`, and the continuum STF norm
`0.004459805157110815`.

**No collision, no error found.** The entries continue careful scoping:
gate 2636 explicitly notes the four sampled Q-values "lie near coasting,
not either static endpoint" and that the "sequence not monotonic and
does not prove convergence"; gate 2637 explicitly distinguishes a
background-subtraction comparator from an observer-independent
statement; gate 2638's handoff explicitly asks Sandbox to "report
negative or blocked cases," not just confirmatory ones; gate 2644
explicitly separates "informative magnitude comparisons" from any claim
of equivalence between the retained-Maxwell and perturbed-Ricci
channels. This round's work is consistent with, and builds correctly
on, previously-audited archived data (Rounds 773, 775, 777) rather than
silently re-deriving or altering it. Freshness re-check against
`origin/master` immediately before this commit: HEAD still at
`64d141f`, no intervening commits.

Co-Authored-By: Claude Sonnet 5 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01TPmhX3cBuoKG7JvnvfmHzP
