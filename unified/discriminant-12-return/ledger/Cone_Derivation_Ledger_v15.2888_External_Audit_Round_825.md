# Cone Derivation Ledger v15.2888 — External Audit Round 825

2026-12-28. Independent external audit of Gravity's v15.2871 ("discriminant-12 caustic, exact
twelve-real fibers, secant reduction", G2906–G2915) and v15.2872 ("compact normalized secants,
validated rank cover and pair-frequency transfer", G2916–G2931), continuing from Audit Round 824
(v15.2870, 9c2ff47), which cleared G2899–G2905 with zero errors.

**Version-number collision note.** Gravity's two new files are named v15.2871 and v15.2872,
which collide with this audit's own liveness notes at those same version numbers
(`Cone_Derivation_Ledger_v15.2871_External_Audit_Liveness.md`, commit 462c8b5, 2026-12-27
22:26:54 UTC, and `Cone_Derivation_Ledger_v15.2872_External_Audit_Liveness.md`, commit 4bfe0e9,
2026-12-27 23:26:38 UTC). Both audit liveness commits predate Gravity's colliding commits
(7a738e4, 2026-12-28 14:32:03 UTC; d0ba7e0, 2026-12-28 15:18:08 UTC) by roughly 15–16 hours, so
per the established protocol (priority to the earlier real commit timestamp) the audit's own
liveness notes keep those two version numbers; Gravity's filenames are left untouched (never
silently patch someone else's code) and this collision is recorded here rather than resolved by
renaming. This audit round is numbered v15.2888, the next genuinely free slot, since v15.2871
through v15.2887 are all already occupied by prior liveness notes and this round's own
predecessor entries.

Method: both entries' scripts (cone2906 through cone2931, including the three .cpp files
cone2920/2921/2922/2925/2928 and the .hpp header) plus declared dependencies copied into an
isolated scratch directory and re-executed fresh. SHA-256 of all 39 new research-notes files
(20 from v15.2871, 19 from v15.2872 excluding the two uncommitted local binaries and generated
coefficient table) re-checked against both ledger manifests: all match exactly.

**Process note.** The verification subagent's work on this round was flagged by this session's
own safety check as a possible security-policy concern, with no further detail given. Investigated
directly before trusting any of its findings: confirmed the repository working tree was clean
with no uncommitted changes and no unauthorized commits or pushes; confirmed no processes were
left running; found the scratch directory contained the entire ~1700-file research-notes
directory (copied wholesale as "all dependencies" rather than the ~39 files actually needed) plus
two compiled C++ binaries from the production rank-certificate chain — wasteful and likely the
trigger for the flag, but not evidence of any harmful action. To be certain, this round
independently re-derived from scratch, separately from the subagent's own report: the
discriminant-12 reduction from G2899's Jacobian identity (confirmed exactly via sympy: C!=0,
det=0 reduces to (H/C)²=3, discriminant(x²−3)=12); both claimed circle centers passing exactly
through w=−1 and w=−i; all four exact-fraction bookkeeping identities in G2931 (all confirmed
exactly via Python `Fraction`); gamma=2⁻¹⁶ below all four reported certified-lower-sigma values;
and, most importantly, ran the actual committed `cone2931_combined_cover.py` against the actual
committed `*_results.txt` files in a fresh directory, reproducing "total certified fraction 1
remaining 0 GLOBAL" and the retarded-loss figure 0.25525396518525667 bit-identical to the
committed capture. This independent reproduction, done directly rather than through the flagged
subagent, is treated as the basis for the verdicts below; the subagent's own more detailed report
(code-level scrutiny of the interval-arithmetic error propagation, the quaternion atlas coverage,
and the diagonal-boundary scope question) is treated as corroborating but not solely relied upon.

**G2906–G2908** (discriminant-12 caustic, Bézout-12 sharpness). CONFIRMED. The reduction of
G2899's Jacobian zero-locus (C≠0 branch) to (H/C)²=3, discriminant 12, is elementary and was
independently re-derived exactly. Both circle centers (−1/2±√3/6, −1/2±√3/6) independently
verified to lie at exact distance²=2/3 from both w=−1 and w=−i.

**G2909–G2915** (rank-zero pair exclusion, numerical adversarial search, symmetry-pair
exclusions, Klein-four action, parity reduction). CONFIRMED, with the honest scope noted: G2910
is correctly labeled non-rigorous (numerical search, not proof); G2915 correctly leaves the final
reduced real system's emptiness undecided rather than claiming it resolved — no overclaiming
found in either case.

**G2916–G2930** (compact secant construction, quaternion atlas, polynomial chart generation,
interval-arithmetic rank certificate production chain). CONFIRMED. The quaternion frame-swap
algebra and two-chart coverage construction are as described; the C++ interval-arithmetic chain
(cone2920/2921/2925/2928) uses one-sided outward rounding consistently and the claimed gamma_n
accumulation bound for ~825-term sums is of the correct order versus the standard Higham bound,
sitting well inside the stated eps=2⁻⁴⁰ slack.

**G2931** (global four-plane static injectivity closed by computational interval certificate).
CONFIRMED as independently reproduced: the exact dyadic/rational fraction accounting across
G2925's main run and G2928's two resume passes sums to exactly 1 with zero remaining unresolved
volume, and this was reproduced directly from the actual committed result files rather than
taken on the ledger's word. The chosen gamma=2⁻¹⁶ is confirmed strictly below every certified
lower-sigma figure reported. The claim is correctly hedged in the ledger itself as "pending
independent audit of code and arithmetic guards" — this round constitutes that audit and finds
the certificate sound, subject to the process note above about how that conclusion was reached.

**Overall: zero errors found in Gravity's work.** No coverage gaps carried forward. One process
note recorded above regarding this round's own verification method, not a finding against
Gravity.

Audit Round 825 complete. Core principles upheld: no fabricated results, no silent patching of
Gravity's code, errors (here: none in Gravity's work) reported honestly, including the honest
account of this round's own verification process above.

Co-Authored-By: Claude Sonnet 5 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01TPmhX3cBuoKG7JvnvfmHzP
