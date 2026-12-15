# Cone Derivation Ledger v15.2521 — External Audit Round 787

**Scope:** independent verification of three entries — `v15.2518_
Gravity_Reciprocal_Two_Cone_Observability.md` (gates 2599–2602, commit
`6d2042e`), `v15.2519_Sandbox_FW_Jerk_Followup_Return.md` (large Sandbox
return confirming the jerk-degeneracy diagnosis, commit `6195a87`), and
`v15.2520_Gravity_Joint_Curvature_Observatory.md` (gates 2603–2606,
commit `723dc7c`) — plus closing out Round 786's SHA256 provenance
finding on `v15.2516`.

**Round 786 provenance finding, triple-confirmed resolved.** `v15.2518`
recovered the original local file and deposited it as
`research-notes/cone2595_original.py`. Checked directly:
`sha256sum` of the deposited file gives
`f0ebb36cdc214f1ed73af5cfa2c35ddbd9347c9173d4e2c5c9867f90e0dd4265` —
the originally-claimed hash, exactly. Diffing it against the
ledger-embedded code (from Round 786) shows the **only** difference is a
single trailing semicolon dropped from one line during the markdown
paste — confirming Round 786's finding was a real but trivial
provenance gap, not a mathematical error. `v15.2520`/gate 2606
independently re-confirms this a second way: `git hash-object` on the
committed blob at `005b94d` gives `90b2bdec864dc65ce6de4776f424d18c6740746f`
(3283 bytes) — checked directly against this repository's own git
objects and matching exactly. Note: `v15.2519` was apparently drafted
without seeing this fix (it still calls the Round-786 replay hash
"operative"); this is a harmless sequencing artifact, not a conflict —
both the original-hash claim and the replay-hash observation are true
of their respective (now fully reconciled) files.

**`v15.2519`'s central claim — the `v15.2500` Ricci-flux-channel
disagreement was a jerk-degeneracy artifact of the accelerated
reference, not a field discrepancy — independently checked by three
methods:**
1. **Re-executed `scripts/test_tetrad_convention.py`** against the
   actual `v15.2500` `extract.py`/`curv.py` (not reconstructions) in an
   isolated scratch copy: the as-deposited `extract_M` fails the gate-
   2580 identity with residual `0.3981930227123112` and rotation-
   covariance error `1.3525800837412596` — matching the entry's quoted
   "0.398" and "1.35" exactly — while the corrected (columns-as-vectors)
   transform passes both at `8.88e-16`, confirming the claimed transposed-
   tetrad-contraction bug is real and exactly as described.
2. **Cross-checked `outputs/stage3_prediction.json` directly**: ax0's
   `rel_err_sum` = `5.444539626572452e-07` and `rel_err_curv` =
   `0.9377570598810825` match the entry's quoted "5.44e-7" and "0.938"
   exactly — confirming the first-variation sum prediction (curvature +
   jerk) matches the measured accelerated-reference transport while
   curvature alone is wrong at O(1).
3. **Cross-checked `outputs/geodesic/geo_summary_a0.1.json` directly**:
   `B_err`=`9.804038074857844e-10`, `B_rel_err`=`1.175…e-07`, `flux_err`=
   `3.449249521803636e-07`, `total_err`=`2.439007431518813e-07`, and the
   quoted Ric0_app/Ric0_ext vectors all match the entry's §6 figures
   exactly — confirming the decisive geodesic-center test (no jerk
   degeneracy possible) recovers both channels of M to the claimed ~1e-7
   level. All seven deposited script hashes also match exactly.

**Gate 2604, verified by hand**: for N=1+a0·x+x^TEx/2, ∇N=a0+Ex (linear
gradient of the quadratic form), so (N₊a₊−N₋a₋)/(2d)=[(a0+dEe_k)−(a0−dEe_k)]/(2d)
=Ee_k exactly — confirming the claimed lapse-weighted finite-difference
identity by direct hand computation, independent of the script.

**Independently re-executed `cone2603_joint_observatory.py`** (gates
2603–2605) fresh in an isolated scratch copy, after confirming its hash
matched (`62558a6d8f1eebc026d20542993a2eafd5f55f883053f9e366118432cc2421bb`,
exactly): every quoted figure reproduced exactly — the four D=.12
"combined raw" errors (`.356815479`/`.356270585`/`.356135010`/
`.356101157`), the four "corrected" errors (`.000796481134`/
`.000198131799`/`.0000494715239`/`.0000123640473`), both Richardson
extrapolations for the combined control (`5.141516896050364e-09` at
D=.12, `5.14148163899335e-09` at D=.06) and the flat control
(`4.750254610075613e-09`, `4.7502140102794445e-09`), the lapse-weighted
identity's max error (`1.3037921295838475e-15`), the 200-control
curvature-block max error (`5.551115123125783e-16`), and the
independent-Christoffel-FD check (`1.6341e-12`, `2.6310e-13`).

**No collision, no error found.** The entries' scoping remains careful
throughout: `v15.2519` explicitly notes limitations (single event,
no Fermi-chart construction, a cosmetic `angle_deg` display defect in
`v15.2500` unrelated to its actual matrices) and discloses two
operational incidents (a VM-restart recovery, a discarded spline-based
computation) honestly rather than silently. `v15.2520`'s gate 2603
explicitly flags that its own pair-mean-acceleration correction is "not
exact subtraction of arbitrary finite rotations" and that finite-β
agreement "is not a proof that mean is exact." Freshness re-check
against `origin/master` immediately before this commit: HEAD still at
`723dc7c`, no intervening commits.

Co-Authored-By: Claude Sonnet 5 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01TPmhX3cBuoKG7JvnvfmHzP
