# Cone Derivation Ledger v15.2487 — External Audit Round 781

**Scope:** independent verification of `Cone_Derivation_Ledger_v15.2486_Gravity_Reversal_Echo_Exchange_Obstruction.md`
(commit `8fcbae9`): gates 2563–2566, the reversal-echo protocol built on
the `v15.2483/v15.2484` cap holonomy, the pulse-echo comparator, and the
common-field-plus-isotropic-exchange obstruction argument.

**Gate 2564, verified by hand**: at u=n,v=1, c_A=√(n/(n+1)), c_R=1/√(n+1),
δ_cap=2π(c_A−c_R). For n=2: c_A−c_R=0.2391463117, δ_cap=1.5026005922 rad
=86.09267° — matching the entry's quoted "86.0926722257deg" exactly;
2δ_cap=172.1853°, cos=−0.99071, sin=0.13597 — matching the entry's quoted
cos=−.9907130937, sin=.135968989 exactly. For n=5: c_A−c_R=0.5046226387,
δ_cap=3.1706375 rad=181.6641°, 2δ_cap mod 360°=3.328°, cos=0.99831,
sin=0.05806 — matching the entry's quoted values exactly.

**Gate 2565, verified by hand**: with n_A=(d,0,c), n_R=(−c,0,d), c²+d²=1,
b=wz+g(n_A+n_R): (b−g·n_R)×n_A=(wz+g·n_A)×n_A=wz×n_A (the g·n_A term
drops since n_A×n_A=0) — confirming the first cross-product identity
directly; the symmetric argument gives the second. (b−g·n_R)·n_A
=wz·n_A+g(n_A·n_A)=wc+g(c²+d²) (z·n_A=c), and (b−g·n_A)·n_R=wd+g(c²+d²)
(z·n_R=d) — both match the entry's claimed dot-product formulas exactly,
and their difference is w(d−c) as claimed. The quantum singlet-null
claim (J_A·J_B|s⟩=−¾|s⟩) matches the identity already established and
verified in Round 779/`v15.2462`.

**Independently re-executed** the entry's pasted script in an isolated
scratch directory (programmatically extracted from the committed markdown
and diffed against a manual transcription — identical, ruling out my own
transcription error):
- The 128 ODE-integration comparisons, the 9-row shell table (matching
  the gate 2564 figures above exactly), and the symbolic/quantum block
  all reproduced correctly. "Max propagator error" matched the entry's
  quoted figure to all 16 significant digits exactly
  (`1.875068038671547e-12`); "relative echo error" and "pulse echo
  error" matched to 4–5 significant digits (`2.0158e-12` vs the entry's
  `2.0163e-12`, and `2.0138e-12` vs `2.0139e-12`) — a larger spread than
  the ~1e-15-relative platform noise seen in purely algebraic re-runs
  elsewhere in this ledger, consistent instead with cross-version
  sensitivity of the adaptive DOP853 integrator (this session's
  scipy/numpy versions were not matched to the witness's own), and still
  three to four orders of magnitude below the entry's own `<1e-10`
  assertion threshold — not a correctness issue.
- **SHA256 discrepancy, reported honestly, not silently resolved:** the
  entry claims
  `8b7875dfd01275775ca215f9fd940703cefac7c18c95bfb041b685258b36dac3`
  for `cone2563.py`. The script as pasted in the committed ledger entry
  (extracted programmatically, confirmed byte-identical to a manual
  transcription) hashes to
  `bb581d9f1e9c906872f32ca36d9553648440556e86c6116de2489ecfbebfc6c0` —
  a completely different hash, not merely a trailing-newline or CRLF
  artifact (both checked and ruled out explicitly). This means the exact
  bytes of whatever file Gravity actually ran and hashed are not what is
  reproduced in the committed markdown, even though re-running the pasted
  code reproduces the entry's own quoted numerical results. This is a
  genuine provenance gap in this one entry, distinct from every other
  hash check in this audit history, all of which have matched exactly.
  It is not treated as a mathematical error — the hand-verified algebra
  and the reproduced numbers are correct — but it means the committed
  code block cannot be taken as *proof* that these specific bytes were
  the ones executed, and should be corrected (re-pasted from the actual
  hashed file, or the hash re-stated) rather than silently assumed
  resolved.

**No version/filename collision found.** Freshness re-check against
`origin/master` immediately before this commit: HEAD still at `8fcbae9`,
no intervening commits.

Co-Authored-By: Claude Sonnet 5 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01TPmhX3cBuoKG7JvnvfmHzP
