# Cone Derivation Ledger v15.2625 — External Audit Round 804

**Scope:** independent verification of `v15.2623` (gates 2737–2745,
"Euclidean all-band tail, extended continuum and level crossings") and
`v15.2624` (gates 2746–2751, "Parabolic onset, confocal unity hinge, and
no-fit crossing tests"). Together these extend strict monotonicity and
the certified continuum `D(t)` to `[1,1.10]`, prove a unique `1/√2`
crossing, establish (non-uniquely) a `D=1` crossing in `(1.064,1.085)`,
derive the exact apex second-order coefficient `C0` and its derivative
identity `C_s(0)=-C0`, and test — and reject — two no-fit "constant
curvature" parabola hypotheses the ledger's own author raised and then
falsified against the certified continuum points.

**Hash-verified all 30 deposited files.** 29 of 30 matched the ledger's
claimed SHA-256 exactly. **One mismatch found:**
`cone2741_extended_monotone_results.txt` (`v15.2623`) hashes to
`df6fae93b0d5cf3a0f4b1e8c7632d23ed5fec11db2a86bd1311ba409e9cc2ac3` as
actually committed, not the ledger's claimed `06a25e26432a...`.

**Investigated the mismatch rather than reporting it blind.** The
committed file (7360 bytes, 17 lines) contains a 765-byte run of NUL
bytes spliced between a summary line and further trial lines for
`t>1.07` — times outside the scope of `cone2741`'s own committed `main`
loop (`for k in range(12,14)`, i.e. `[1.06,1.07]` only). Running the
exact committed `cone2741_extended_monotone.py` fresh in an isolated
scratch directory reproduces exactly a **12-line, byte-identical**
prefix of the deposited file (confirmed directly: the first 4418 bytes
of both are identical) — matching the ledger's quoted 5-slab table
(`alpha_lower` `.5584688,.3539600,.1277422,.2895028,.1711392`) and
summary (`min W lower all accepted slabs 0.0167165727829588`) exactly.
The remaining 2942 bytes (NUL run + four more `retry`/`split`/`pass`
lines reaching `t=1.0725`) are **not reproducible** from the currently
committed script and were not part of the stated gate-2741 result.
Decisively: `cone2745_extended_cover_replay.py` reads this same file
back as data, and **running it against the actual committed
(17-line) file raises an `AssertionError`** (the extra lines beyond
`b=1.07` break its exact-coverage check), whereas running it against
the clean 12-line prefix reproduces the deposited
`cone2745_extended_cover_replay_results.txt` exactly, hash included.
This proves the committed `cone2745` output — and by extension every
downstream claim in gates 2744–2745 depending on "5 monotone slabs" —
was generated from the clean (unextended) `cone2741` log, which is no
longer the file actually sitting in the repository. **This is a
genuine provenance defect in Gravity's commit — the deposited
`cone2741` artifact does not match its own claimed hash, and does not
match what the committed pipeline actually consumed — but it is not a
mathematical error**: the certified claims of gates 2741–2745 are fully
independently reproduced once the correct (clean) log is used, which
is the only version consistent with the rest of the committed
pipeline. Per standing protocol, Gravity's files are left completely
untouched; this is reported, not silently patched.

**Hand-derived the headline new identity of `v15.2624` independently of
any script.** Gate 2746 claims `W_ref,s(0)=-3W(0)`. Starting from
G2724's physical derivative at `s=0`,
`W_ref,s=(3/2)[-12Hr0/(1+L)-18T_U S0+G_J(3S0q+r0q)]`, and substituting
the two scalar/vector projector identities `G_J(3S0q)=18T_U S0` and
`G_J(r0q)=3Hr0/(1+L)` (both already independently verified in Round
801/802) gives exact cancellation of the `T_U S0` terms, leaving
`W_ref,s=(3/2)[-9Hr0/(1+L)]=-(27/2)Hr0/(1+L)` per mode; summing and
dividing by `W0=(9/2)ΣHr0/(1+L)` gives exactly `-3`. Combined with the
already-established `Q_s(0)=-4Q0` (Round 802) and `W_loc,s(0)=0`
(asserted and confirmed in `cone2746`'s own internal check), this gives
`C_s(0)/C0=-4-(-3)=-1` exactly, matching the claimed identity and
ruling out an exact `D=C0 s²` law.

**Independently re-executed all 15 deposited scripts from scratch**, in
dependency order, in an isolated scratch directory, with the required
frozen dependencies present and unmodified:
- `cone2737_euclidean_shell.py`: the full `J=128/256/512` Euclidean
  mass/outside-mass/missing-pair/`W`-error table matched exactly.
- `cone2738_extended_points.py`: all seven `D` enclosures for
  `t=1.06..1.10` matched exactly (e.g. `t=1.10:[1.018675962,2.430679197]`).
- `cone2739_euclidean_derivative.py`: all eight `W_s` error-cap rows
  matched exactly (`t=1.10:.492578579`).
- `cone2740_extended_local_derivative.py`: all five extended `qlog`
  points and finite-difference controls matched exactly.
- `cone2741_extended_monotone.py`: as described above — the clean
  12-line output (5 pass slabs, 0 unresolved, min `α` `0.26429`→here
  `0.1277422` on `[1.06,1.07]`) matched the ledger's quoted table exactly.
- `cone2742_crossing_points.py`: all eight refined point brackets
  matched exactly (`t=1.084:[.999494255,1.700544718]`).
- `cone2743_directed_controls.py`: both independent numerical controls
  (direct `mpmath.iv` shell check, exact-rational replay, 100-sample
  inversion-ball check) matched exactly.
- `cone2744_extended_positivity.py`: the full 16-slab `[1.06,1.10]`
  positivity cover (no splits) matched exactly, including
  `Wnorm lower 0.004069918234750262`, `Qnorm lower 7.125832006140329`.
- `cone2745_extended_cover_replay.py`: matched exactly when run against
  the clean `cone2741` log (see above) — the `1/√2` unique-crossing and
  `D=1` existence conclusions reproduced exactly.
- `cone2746_apex_parabola.py`: the exact apex identity assertions
  passed, the `J=64/96/128` reference-tail/`C0` table matched exactly
  (`J=128:[235.079945958,235.113808456]`), and the independent `J=32`
  finite-reference control matched (`6.13e-12`).
- `cone2747_parabolic_predictions.py`: all five no-fit model-root
  predictions and all five point comparisons (with the claimed
  disjointness pattern — log model rejected at the first three points,
  reciprocal model rejected at the last four) matched exactly.
- `cone2748_remote_apex_control.py`: the remote-shift `C0` separation
  table (amplitudes 0,1,2,4, all strictly disjoint) matched exactly.
- `cone2749_confocal_overlay.py`: the exact confocal-parabola algebra
  and all rational half/quarter-grid values, plus all four conditional
  `x_A` interval evaluations, matched exactly.
- `cone2750_prediction_crossing_test.py`: all five crossing tests
  matched exactly, confirming the sharpened `1/3` bracket `(1.037,1.0391)`.
- `cone2751_parabola_replay.py`: the exact-rational final replay passed
  every assertion and matched the deposited summary exactly.

**No mathematical error found.** Both entries are explicit about scope:
no claim of exact parabolic law, no physical calibration, no gauge or
resonance identification from the confocal overlay (which is explicitly
labeled a conditional algebraic identity, not a derivation), and
uniqueness of the `D=1` crossing remains explicitly open. The one found
issue is the `cone2741` provenance/hash defect described above, which
does not affect the validity of any certified claim but should be
corrected by Gravity in a future commit (re-depositing the clean log
with a matching hash, or explicitly retaining and hashing the
documented exploratory trial as named extra content). Freshness
re-check against `origin/master` immediately before this commit: HEAD
still at `8f4c4e0`, no intervening commits. Next free ledger slot
confirmed as `v15.2625` before writing this entry.

Co-Authored-By: Claude Sonnet 5 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01TPmhX3cBuoKG7JvnvfmHzP
