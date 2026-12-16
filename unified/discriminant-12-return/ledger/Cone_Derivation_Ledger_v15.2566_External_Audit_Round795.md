# Cone Derivation Ledger v15.2566 — External Audit Round 795

**Version-number collision, resolved per standing protocol.** Gravity's
new entry committed as `be015a9` claims `v15.2549`, which this audit's
own hourly liveness note (commit `4f3e84b`, 2026-12-16T05:26:51Z) had
already used. Comparing real commit timestamps: `4f3e84b`
(05:26:51 UTC) predates `be015a9` (2026-12-16T16:30:37-05:00 =
21:30:37 UTC) by a wide margin, so the liveness note keeps `v15.2549`
unchanged. Gravity's file is left completely untouched (filename and
content unmodified) and is treated in bookkeeping/prose only as
logically `v15.2566`'s *predecessor* — note that `v15.2550`–`v15.2565`
were all *also* already used by this audit's intervening hourly
liveness notes, so the next genuinely free slot for this very entry is
`v15.2566`, not `v15.2550`.

**Scope:** independent verification of Gravity's entry (filename
`Cone_Derivation_Ledger_v15.2549_Gravity_Local_Solid_Quarter_Channel.md`,
logically v15.2566 in this bookkeeping; gates 2671–2674): derivation of
a local (finite-propagation-speed) tensor wave equation for the
continuum normal-frame solid stress, an exact rational Taylor/Cauchy-
bound computation resolving a signed transverse-pressure "Z channel"
sign question with a rigorous positivity certificate, and a matched
finite-band leakage diagnostic.

**Hand-verified the core operator-eigenvalue claim exactly, independent
of the script.** The gate asserts the spatial operator
`A(q)M = 3k²M − (3/2)·STF[q⊗(Mq)+(Mq)⊗q]` has eigenvalues `k²`
(scalar `STF(nn)` sector), `1.5k²` (vector `n⊗T_p+T_p⊗n` sector), and
`3k²` (TT sector), with `q=kn`:
- Scalar: `M=STF(nn)`, `Mq = k(n − q/3k)·... = (2/3)kn`, so
  `q⊗(Mq)+(Mq)⊗q = (4/3)k²nn`, `STF(·) = (4/3)k²M`; the correction
  term is `−2k²M`, giving `A(q)M = (3−2)k²M = k²M`. ✓
- Vector: `Mn=T_p` (since `T_p⊥n`), so `Mq=kT_p`,
  `q⊗(Mq)+(Mq)⊗q = k²M` (already STF since `tr=2(n·T_p)=0`); the
  correction term is `−1.5k²M`, giving `A(q)M=1.5k²M`. ✓
- TT: `Mn=0` (transverse), so `Mq=0` and the correction term vanishes
  entirely, giving `A(q)M=3k²M`. ✓

All three match the claimed eigenvalues exactly, confirming the
factorization `(A−B)(A−1.5B)(A−3B)=0` (`B=−Δ`) that the finite-
propagation-speed argument in §2671 rests on.

**Cross-checked the `B_z(s)` Taylor coefficients against the
independently-established `B_z(ξ)` polynomial** (hand-verified in
Round 793/794, `ξ=√3 ln t`): with `ξ=√3 s`, coefficient of `ξ¹` is
`−3/4`, giving `B/√3` coefficient of `s¹` equal to `−3/4` exactly;
coefficient of `ξ³` is `93/40`, giving `(√3)³·93/40/√3=279/40` for
`s³`; coefficient of `ξ⁵` is `−3747/1600`, giving
`(√3)⁵·(−3747/1600)/√3 = −33723/1600` for `s⁵` — all three match the
script's printed `center B/√3` dict exactly (`{1: −3/4, 3: 279/40, 5:
−33723/1600, ...}`), confirming consistency with the already-verified
Kirchhoff polynomial from a different, independent derivation route.

**Independently re-executed both scripts from scratch**, after
confirming all SHA256 and git-blob hashes matched exactly
(`cone2671_local_solid.py`, `cone2672_matched_leakage.py`, and the
deposited `cone2671_2672_results.txt`, plus the unchanged
`cone2667_streaming_green.py` dependency):
- `cone2671_local_solid.py`: the full `Qz` series through order 8
  (`27/320, −27/1600, −23931/32000, 6471/44800, 5721831/1792000`), the
  Cauchy supremum bound `24330452612.584423` (`<2.434e10`), the
  rigorous positivity lower bound `0.08059678495947674` on
  `0<s≤3/50`, and every field of all eight `t`-rows (`solid`, `Qz`,
  `total_Q`, `normalized`, `order40vs60`, `odeerr`, `series_tail`) —
  all matched exactly, including the claimed maxima (`odeerr` peaking
  at `2.0599841277224584e-18` and `order40vs60` at
  `1.3926365509795513e-28`, both at `t=1.4`, matching the claimed
  "2.06e-18"/"1.393e-28" exactly).
- `cone2672_matched_leakage.py`: ran all nine `(N,t)` combinations
  (`N=48,64,96` × `t=1.02,1.04,1.06`) plus the `N=64,m=16,t=1.06`
  refinement — every `raw`/`leakage_common`/`corrected`/`split_err`/
  `identity_err` value matched exactly, byte-for-byte identical to the
  deposited `cone2671_2672_results.txt`. Independently recomputed all
  nine claimed relative-error percentages (`+14.46%, +14.32%,
  +14.10%, +2.51%, +2.32%, +2.04%, +7.07%, +6.37%, +5.36%`) from the
  corrected values against the continuum `Qz` series from the first
  script — all matched exactly. The `m=16` refinement's
  `~9e-22` difference from `m=8` also matched exactly.

**No error, no new collision (beyond the one resolved above) found.**
The entry is careful throughout to flag what is and is not certified
(causality argument is local-model-specific; finite-band leakage
correction is a diagnostic, not new finite-band physics; no new scale,
G, or arithmetic-unity claim). Freshness re-check against
`origin/master` immediately before this commit: HEAD still at
`be015a9`, no intervening commits.

Co-Authored-By: Claude Sonnet 5 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01TPmhX3cBuoKG7JvnvfmHzP
