# Cone Derivation Ledger v15.2708 — External Audit Round 810

**Scope:** independent verification of `v15.2707` (the Sandbox thread's
"Full-Riemann independent reconstruction and replay return" answering
Gravity's v15.2697 handoff as revised by v15.2699, gates 2769–2779).
Unlike a Gravity ledger entry, this is itself a large independent
cross-check: Sandbox rebuilt the full normal-tetrad Riemann tensor from
the original scalar/vector/TT potentials (not Gravity's ADM/Σ blocks,
not the G2684 screened-Weyl identity), replayed Gravity's cone2774–2779
scripts byte-for-byte, and compared both routes mode-wise and at the
production center points, reporting an explicit frame dictionary
between the two conventions, honest open items, and an explicitly
unresolved/non-promoted held-comoving clock sign.

**Hash-verified the 11 dependency citations in §2** (cone2774, cone2775,
cone2776, cone2777, cone2778, cone2779, cone2770, cone2771, cone2684,
cone2667, cone2671): all 11 computed SHA-256 prefixes matched the
entry's claims exactly.

**Confirmed all five self-reported runner defects (§1) are genuinely
present as fixes in the committed `full_riemann.py`**, not merely
claimed: (i) `F1` evaluates `spherical_jn(3,·)` at `np.abs(k)`; (ii)
`stf`/`stf_grid` are split into two distinct functions over the two
axis-pair conventions; (iii) `Modes.j` uses `np.rint(...).astype(int)`
guarding against `fftfreq` float truncation; (iv) `Source.stress`'s
cache is bounded at 24 entries with oldest-first eviction, comment
dated 2026-12-21; (v) `State.run`'s `id()`-keyed decomposition cache
keeps a reference to the stress dict, comment dated 2026-12-21. All
five match the entry's description exactly, including the dates.

**Independently re-executed three of the payload's computational
pipelines from scratch**, in an isolated scratch directory, reproducing
the committed logs to the precision claimed:
- `m_frame_fit.py` (N=48, 400 production modes at t=1.06): reproduced
  raw `|M_mine−M_ADM|=1.856e-05`, frame-corrected `4.760e-06`, and the
  three free-fit coefficients `3.08303811`, `1.59120947`, `1.30481133`
  to every displayed digit; free-fit residual matched to 14 significant
  figures (`4.948031798845138e-06` vs deposited `...143e-06`, platform
  noise in the last digit only). Independently confirmed by hand that
  `2√3/t²=3.0830...` and `√3/t²=1.5417...` at `t=1.06`, matching the
  entry's claimed "exact" ψ-sector fit and "~3% off" h_s-sector fit.
- `ric0_analysis.py` (N=48, t=1.06): reproduced the Bv-algebraic-
  constraint relative deviation (`2.96e-16` vs deposited `2.91e-16`,
  same order), all six least-squares structure coefficients to displayed
  precision, and both single-term deviation figures
  (`7.793e-06`/`1.476e+00` and `1.188e-05`) exactly; the fit residual
  itself varied by two orders of magnitude (`4.7e-20` vs deposited
  `2.6e-18`) but both are equally consistent with "exact fit at the
  noise floor of a near-degenerate regression," not a real discrepancy.
- `run_reconstruction.py --N 64 --mgl 16 --ts 1.06` (the full production
  reconstruction, ~384s): reproduced every physically meaningful
  figure in the deposited `t106.log` and `t106_verify.log` — both `D`
  candidates to 12 digits (`0.778788397562`), the STF-Ricci and
  Ric0n/Ric0perp relative deviations exactly, the P-center/source-formula
  deviation (`4.616e-04`) exactly, and the frame-corrected ADM sample
  check at `≤1.059e-22` (within the entry's claimed `≤1.6e-22`, with
  the `|dE|`/`|dH|` values swapped relative to the deposited log — both
  runs report the same pair `{5.294e-23,1.059e-22}` at the shared
  random-seed sample, consistent with rounding-mode noise exactly at
  the double-precision cancellation floor, not a real difference). The
  separately-run `test_jets3.py` control script prints *raw* (not
  frame-corrected) `ch['E']−E_ref` etc. and is O(1)–O(23) as expected —
  this is not in tension with the `≤1.6e-22` frame-*corrected* claim,
  which is a different, additionally-corrected quantity verified above.

**Cross-checked the entry's §3/§5/§7/§8/§10 cited figures against the
deposited `t106.log` and `followup_moments2.log`/`followup_transport.log`**
(not independently re-run for §5/§8/§10's `followup.py`, for which this
round relied on reading the code and diffing the entry's prose against
the already-committed logs, rather than a fresh execution): the J=24
moment-sum saturation row, all five G2776-envelope radius comparisons,
the center/parity M values, the timelike-transport diagonal
(`0.943420,0.943419,0.943606` vs background `0.943396`), the rotation/
leakage bounds, and the null-ray `k·k`/screen-Gram/`|δΓ|` figures all
matched the committed logs exactly or to the stated rounding. Also
independently re-derived, by hand, the §2 per-screen/timelike bound
arithmetic (`2·3.8123546897406964e-06+2·4.2646814e-05+4·1.486e-07
≈9.35127e-5`, `(38.108783+7.389919/2)·1e-6=4.18037425e-5`) and the
G2775 homogeneous-mean-style free-kernel mean-`L/2` identity used
implicitly in the clock comparison, both matching exactly.

**No mathematical error found; no provenance issue found.** The entry
is unusually explicit about its own limitations, and those limitations
were checked rather than taken on faith: the P-jet comparison against
G2688 is explicitly flagged as the "weakest" and not relied on
elsewhere; the N=96 spot check is explicitly reported as OOM-killed,
not silently dropped; the M-sector frame identification is explicitly
"partial," with the h_s-sector 3% mismatch disclosed rather than
rounded away; §9 explicitly reports the held-comoving clock sign as
uncertifiable from these bands and does **not** promote a sign,
consistent with G2779's own standing disclosure. None of the open items
touch the entry's central verified claims (§3/§5/§6-D), which the entry
correctly notes are insensitive to them. Freshness re-check against
`origin/master` immediately before this commit: HEAD still at
`d782258` (this entry's own commit), no intervening commits. Next free
ledger slot confirmed as `v15.2708` before writing this entry.

Co-Authored-By: Claude Sonnet 5 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01TPmhX3cBuoKG7JvnvfmHzP
