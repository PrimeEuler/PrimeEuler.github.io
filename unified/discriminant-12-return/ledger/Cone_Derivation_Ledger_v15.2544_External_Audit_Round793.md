# Cone Derivation Ledger v15.2544 — External Audit Round 793

**Scope:** independent verification of `v15.2541` (gates 2659–2662,
first Weyl time jet and cubic tidal balance), `v15.2542` (gates
2663–2666, second Weyl time jet and quartic balance — **superseded**),
and `v15.2543` (gates 2667–2670, self-caught correction to the Weyl
reconstruction plus direct streaming Green-function evolution).

**Headline: a genuine self-caught-and-fixed bug, not a provenance
defect.** `v15.2542`'s second-jet Weyl reconstruction omitted a `k²h/2`
spatial-Laplacian term (equivalently used `3(2+3k²)Ttt` instead of
`3(2+6k²)Ttt` inside the mode sum). `v15.2543` found this via an
independent general 4D-Riemann derivation, corrected it additively
(original `v15.2542` entry and `cone2663_second_Weyl_jet.py` left
untouched; the fix lives in a new file `cone2668_corrected_jet.py`,
exactly the discipline this audit has asked for), and explicitly
flagged every downstream `v15.2542` number (`W2`, the parallel
coefficient `p`, `Wperp`, the quartic coefficient, its sign) as
superseded. Confirmed by direct diff that the only code changes
between `cone2663_second_Weyl_jet.py` and `cone2668_corrected_jet.py`
are exactly the two terms described above — nothing else moved.

**Hand-verified exactly:** gate 2659's core identity
`Ċpot(1) = -4·Cpot(1) - 9r/(1+k²)`. Writing `Pdd=9(3T-r)/(2k²)`,
`C0=(Pdd/3-9r/2+9T/2)/den`, `Cd=-2C0+(-2Pdd/3-9T)/den` with `den=1+k²`:
`Cd+4C0+9r/den = 2C0+(-2Pdd/3-9T+9r)/den`, and `2C0=(2Pdd/3-9r+9T)/den`,
so the sum telescopes to `[2Pdd/3-9r+9T-2Pdd/3-9T+9r]/den=0` exactly —
matches the script's own symbolic `assert` and v15.2541's claimed
relation.

**Archived-data cross-check (gate 2670):** independently loaded the
archived `step1_n24nt25.json` (immutable, cited and blob-verified in
Round 790/792) and computed `STF(epsdiff.ER + epsdiff.Ric_sp/2)` by
hand from its `origin@1.02` block: diagonal
`(-0.02099767, 0.02521879, -0.00422111)`, against the script's reported
`Wdiag=(-0.020997667598417123, 0.025218782127747624, -0.0042211145293304985)`
— max component difference ≈4.1e−9, matching the ledger's claimed
`4.076241989781071e-9` to the stated precision.

**Independently re-executed all four scripts** in an isolated scratch
directory, after confirming all four SHA256s and all four git-blob
hashes matched exactly (`c4ccc46d...`, `94e7cd2c...`, `1d6688c0...`,
`2cb418be...`):
- `cone2659_weyl_time.py`: all synthetic-control errors
  (`3.552713678800501e-15`, central-diff `0.0006309125106014335`,
  Richardson `3.343039622905053e-09`), the cubic coefficient
  `235.0968103296051`/`-470.1936206592102`, and all five `dt`-indexed
  cubic/mixed-order rows matched exactly.
- `cone2663_second_Weyl_jet.py` (the original, now-superseded
  formula): re-ran to confirm it faithfully reported what it computed
  — all four `J` rows' `W2`/parallel/perp values and the quartic
  coefficient `-9550.815910480695` matched `v15.2542` exactly (this is
  not a correctness check of the physics, only of the entry's
  arithmetic honesty).
- `cone2668_corrected_jet.py`: all four `J` rows' corrected `W2`
  (e.g. J256 `(0.05839807,4.91148767,-4.96988574)`), `p=-86.23820256614091`,
  `Wperp` and `‖Wperp‖/‖W0‖=250.5206053702912`, and the corrected
  quartic coefficient `7842.35708843463` with its three `D`-quartic
  predictions at `t=1.02/1.04/1.06` all matched `v15.2543` exactly.
- `cone2667_streaming_green.py`: re-ran the 100-sample general 4D
  linearized-Riemann `curvature_control()` (max error
  `1.3322676295501878e-15` — this is the independent first-principles
  check that caught and validates the correction) and the 50-sample
  oscillator-quadrature control (`1.942890293094024e-16`), both exact.
  Executed every cited production run — `N=24,32,48,64,80,96` at
  `t=1.02` and `N=24,32,48,64` at `t=1.04,1.06` — and every `Wnorm`,
  `D`, solid/EM vector and `Q` value in gates 2669/2670 matched
  exactly, including the full `N=96` component listing. Re-ran `N=64,
  t=1.02` at `m=16` GL nodes and confirmed the claimed sub-`1e-17`
  m8-vs-m16 agreement.

**No error, no collision found this round.** Every entry in this batch
carefully distinguishes Taylor-truncation illustration from certified
continuum law, and the self-correction was handled exactly per the
standing additive-only discipline. Freshness re-check against
`origin/master` immediately before this commit: HEAD still at
`a7925b3`, no intervening commits.

Co-Authored-By: Claude Sonnet 5 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01TPmhX3cBuoKG7JvnvfmHzP
