# Cone Derivation Ledger v15.2590 — External Audit Round 798

**Scope:** independent verification of `v15.2589` (gates 2690–2694), a
user-prompted comparison of a cited external experimental paper
(evanescent-wave reflection measurements on copper) to the Cone
exterior "de Sitter-type" wave-vector hyperboloid geometry, plus a
passivity/coercivity obstruction and a negative screened-family test.
This entry makes no change to the frozen K4 gravity model; it is a
standalone EM-material comparison, correctly flagged as such throughout.

**Disclosure on the external citation.** This round could not reach
`arxiv.org` from this environment (network resolution failure for that
host) to independently confirm the cited paper's existence, title,
DOI, or the quoted copper parameters (`ωp=1.12e16 rad/s`,
`γ=1.93e13 rad/s`) and experimental emf table against the live source.
This audit's verification below is therefore limited to the internal
mathematical and computational claims built from the paper's *quoted*
equations and numbers, exactly as it is limited for any other
citation in this project — it does not independently confirm the
external source itself.

**Hand-verified three core identities exactly, independent of the
script:**
- `Im R = −2α·Im Y/|α+Y|²` from `R=(α−Y)/(α+Y)`: writing `Y=Yr+iYi`,
  the numerator of `R·conj(α+Y)` is `(α²−Yr²−Yi²) − i·2αYi`, giving
  `Im R = −2αYi/|α+Y|²` exactly as claimed.
- The slab formula `(α²−p²)/(α²+p²+2αp·coth(pD))` equals the
  multiple-reflection sum `r(1−z)/(1−r²z)` (`r=(α−p)/(α+p)`,
  `z=e^{−2pD}`) exactly: using `coth(pD)=(1+z)/(1−z)`, both reduce
  algebraically to `(α−p)(α+p)(1−z)/[(α+p)²−z(α−p)²]`.
- The Bessel-tail bound `∫_a^∞ α(α+k0)e^{−bα}dα =
  e^{−ba}[a²/b+2a/b²+2/b³+k0(a/b+1/b²)]`: using the standard
  incomplete-gamma identity `∫_a^∞ xⁿe^{−bx}dx=e^{−ba}Σ_{k=0}^n
  n!/(n−k)!·a^{n−k}/b^{k+1}` for `n=2` and `n=1` separately, exactly
  matching the `upper()` function's closed form.

**Independently re-executed both scripts from scratch** (hashes
confirmed exact: `cone2690_evanescent.py` `5f8f24f2...`,
`cone2691_screened_te.py` `a5233e70...`, both results files also
exact):
- `cone2690_evanescent.py`: the full 150-point grid's three internal
  consistency checks (quad-vs-GL `2.054e-12` nT, slab-vs-multiple-form
  `1.137e-13` nT, retarded-vs-quasistatic `6.858e-13` nT — all well
  under the script's own `<1e-7` assertions) and the ideal-image
  `<1e-8` check all passed; the five-row Drude/plasma comparison table
  at `h=x=42mm` matched the ledger's quoted values exactly
  (e.g. f=12Hz: `obs=191.752943`, `Drude|B|=223.361138`,
  `phase=−33.626559°`), and the five Drude relative errors
  (16.48%, 20.10%, 16.86%, 13.88%, 11.65%) match the claimed range
  "+11.65% to +20.10%" exactly.
- `cone2691_screened_te.py`: all 100 swept `(ℓ,β,f)` evaluations gave
  `Im B<0`, most-positive `−1.9762962362088234` nT, matching the
  claimed "most positive -1.976296 nT" exactly; the sharp-bound
  numerical values matched exactly (`3.019957857015291` nT at every
  frequency, `0.9024°`/`0.6290°` thresholds at 12/50 Hz, matching the
  claimed `3.01996`/`~0.90°`/`0.629°`).

**Two quoted figures in the prose round slightly differently than a
nearest-value rounding of the exact computed numbers** (`"2.06e-12"`
vs. the computed `2.054e-12`; `">5.38°"`/`">3.75°"` vs. the computed
`5.3746°`/`3.7434°`) — in each case the quoted figure is the more
conservative direction (a looser upper bound, a stricter exclusion
threshold), so the claims built on them remain valid; this is noted
as a minor presentation choice, not a computational error.

**No error found; no collision.** The entry is careful throughout to
distinguish the exact reduced-wave-vector hyperboloid correspondence
from any physical gravitational claim, and to flag its passivity
argument, Bessel-tail inequality, and negative screened-family test as
restricted-class results, not general theorems about the measured
system. Freshness re-check against `origin/master` immediately before
this commit: HEAD still at `5e3030c`, no intervening commits.

Co-Authored-By: Claude Sonnet 5 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01TPmhX3cBuoKG7JvnvfmHzP
