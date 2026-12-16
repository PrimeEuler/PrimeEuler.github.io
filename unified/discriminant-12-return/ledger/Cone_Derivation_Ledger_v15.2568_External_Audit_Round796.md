# Cone Derivation Ledger v15.2568 — External Audit Round 796

**Scope:** independent verification of `v15.2567` (gates 2675–2678), a
user-prompted exploratory extension testing a generalized AM–GM
connection to Gate 2671's `1/√1, 1/√2, 1/√3` speed pattern: a
directional reciprocal-pair AM–GM gap functional, a conditional
constitutive midpoint correspondence to the archived isotropic-elastic
family, and several negative/scope-limiting results.

**Acknowledges the Round 795 collision correctly.** The entry notes
that audit liveness versions `v15.2549`–`2565` "actually existed
despite generic commit messages" and that the numbering collision was
Gravity's error, acknowledged per standing protocol — consistent with
Round 795's resolution.

**Hand-verified the core geometric claims exactly, independent of the
script:**
- `K_1 M = M − (1/2)·STF[n⊗Mn+Mn⊗n]` is exactly `A(q)M/(3k²)` from
  Gate 2671 at `q=kn`, `d=3` — confirms gate 2675's claimed identity
  directly from the Round 795 formula.
- Frobenius ratios `‖Mn‖²/‖M‖²`: for the scalar sector `M=N−I/d`
  (`N=nn^T`), `Mn=(1−1/d)n` so `‖Mn‖²=(d−1)²/d²`, and
  `‖M‖²=(1−1/d)²+(d−1)/d²=(d−1)/d` (eigenvalues `1−1/d` once,
  `−1/d` with multiplicity `d−1`), giving ratio `(d−1)/d` exactly. For
  the vector sector `M=nv^T+vn^T` (`v⊥n`, `‖v‖=1`): `Mn=v`,
  `M²=nn^T+vv^T`, `tr(M²)=2`, giving ratio `1/2` exactly. For the TT
  sector, `Mn=0` by definition, ratio `0`. All three match the script's
  own exact symbolic assertions and the gate's claimed `(d−1)/d, 1/2,
  0`.
- The gap identity `(d−2)(1−c_V²)=d(c_V²−c_S²)`: at `d=3` with
  `c_V²=α`, `c_S²=(4α−1)/3`, both sides reduce to `1−α` exactly,
  confirming the claimed ratio `d/(d−2)=3` at `d=3`.

**Independently re-executed `cone2675_amgm_svt.py` from scratch**
(hash `c80921f6...`, git blob `da3e07ef...`, both confirmed exact)
and diffed the output byte-for-byte against the deposited
`cone2675_amgm_svt_results.txt` — **identical**. Every numeric claim
in the ledger text matched exactly, including: the matched-eta
identity `η=αd/2`; the outer-mean quadratic/cubic coefficients
`[2, 4/3]` for arithmetic/geometric/harmonic means versus the frozen
family's `[2, 4]` cubic mismatch; the compression-instability
threshold `0.5850890694699785`; the exact rational `c_L²` values at
`x=1/4,1,4,9,25` (`−1/9, 1/3, 4/9, 257/627, 169/459`); the negative
stable-seat control `−245.27936657840263` (matching the claimed
`−245.2793665784`); the `d=2..10` rational-sector pass; and the
100-sample rotated random test (quadratic-form error
`3.3306690738754696e-16`, finite-step AM–GM gap error
`4.121653318645002e-08`, matching the claimed `≤3.33e-16`/`≤4.13e-8`
exactly).

**No error, no collision found.** The entry is explicit and careful
about scope throughout — repeatedly flagging that the AM–GM
correspondence is a conditional constitutive comparator, not a
derivation of the frozen K4 action, of Newton's `G`, or of any new
physical coupling, and that it leaves gates 2671–2674 completely
untouched. Freshness re-check against `origin/master` immediately
before this commit: HEAD still at `3c7ca76`, no intervening commits.

Co-Authored-By: Claude Sonnet 5 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01TPmhX3cBuoKG7JvnvfmHzP
