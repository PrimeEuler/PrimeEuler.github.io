# Cone Derivation Ledger v15.2919 — External Audit Round 829

2026-12-29. Independent external audit of Gravity's v15.2900 ("global componentwise inverse
cover and weak-mode curvature", G2975–G2986), continuing from Audit Round 828 (v15.2899,
40361a9), which cleared G2967–G2974 with zero errors and confirmed a local projected-kernel
floor of 8.9e-5.

**Version-number collision note.** Gravity's new entry was committed as
`Cone_Derivation_Ledger_v15.2900_Gravity_Global_Componentwise_Inverse_and_Weak_Mode_Curvature.md`
(commit a181925, authored 2026-12-29T17:21:40Z UTC per its commit timestamp), colliding with
this audit thread's own earlier liveness note
`Cone_Derivation_Ledger_v15.2900_External_Audit_Liveness.md` (commit db90870, authored
2026-12-28T22:26:45Z UTC — nearly 19 hours earlier). Per the established protocol, priority goes
to the earlier real commit timestamp: this audit's own liveness note keeps the number v15.2900;
Gravity's file is left untouched (never silently patch another track's files); this round is
numbered v15.2919, the next genuinely free slot. Zero errors found in Gravity's work itself as a
result of this collision — it is purely a numbering-scheme artifact, noted here for the record.

Method: all scripts (cone2975 through cone2986, including the C++ file cone2976) re-executed
fresh in an isolated scratch directory, scoped to the actual transitive dependency chain
(cone2833/2838/2840/2843/2848/2854/2916/2919/2939/2949 — no bulk copy), with the exact compile
flags and run invocations given in the entry's reproduction section. SHA-256 of all 17 new
research-notes files re-checked against the ledger manifest: all match.

**Headline result: the global weighted static floor jumps eightfold, from the Round-827-confirmed
1e-5 to a new FULL global floor of 8e-5 = 1/12500, closing the bracket against the known exact
upper witness (9.1609e-5, G2950/G2965) to ratio 1.1451125.** CONFIRMED, with particular attention
to the new technique underlying it.

**G2976** (componentwise/nonsymmetric inverse majorant certificate — the core new technique,
generalizing the prior symmetric-Gram contraction of G2928/G2939). CONFIRMED. The underlying
linear algebra was independently re-derived by hand, not merely trusted: (1) the standard
Perron–Frobenius/M-matrix fact that a nonnegative matrix E has spectral radius <1 whenever some
positive vector u satisfies Eu<u entrywise was confirmed as a real theorem, correctly invoked
here since the script's own verified inequality Eu<=u−1 (with u>0) trivially implies Eu<u; (2)
the entrywise Neumann-series domination |B^{-1}| <= (I−E)^{-1} was independently confirmed via
|H^k|<=E^k (from E>=|H| entrywise); (3) the further step (I−E)^{-1}<=V was independently
confirmed to follow directly from left-multiplying the script's verified inequality (I−E)V>=I by
the nonnegative matrix (I−E)^{-1}; (4) the final norm bound
||T B^{-1}||_2 <= min(|||T|V|||_2, ||T||_2+|||T|(V−I)|||_2) was confirmed to follow from entrywise
domination implying operator-norm domination plus the triangle inequality on
B^{-1}=I+(B^{-1}−I). This chain was additionally stress-tested with 2000 random trials (random
nonnegative E with spectral radius <1 and matching H with |H|<=E entrywise): zero violations of
|B^{-1}|<=(I−E)^{-1} in any trial. The actual committed C++ source was independently read and
confirmed to implement exactly this discipline — Gaussian elimination only proposes V, and the
code independently re-verifies V>0 and (I−E)V>=I entrywise with conservative outward rounding
before accepting, never trusting the numerical solve directly.

**G2978–G2981** (first complete global cover at the intermediate target 4e-5). CONFIRMED. The
full resume chain (root→2978→2979) was independently re-run with the exact given commands,
reproducing "FULL YES" (zero unresolved) byte-identical to the committed capture at every stage;
the exact dyadic-fraction accounting script was independently re-executed and confirmed the
combined covering fractions sum to exactly 1, matching the committed totals (1,340,341 tests,
670,663 accepted leaves, guarded minimum lower 4.0000623506558385e-5).

**G2980, G2983–G2986** (the headline FULL global cover at target 8e-5). CONFIRMED. The complete
resume chain (2980→2983→2984→2985) was independently re-run exactly per the reproduction
section, reproducing "FULL YES" byte-identical at every stage; the exact accounting script was
independently re-run for this chain's four result files and confirmed the combined covering
fractions sum to exactly 1 with zero unresolved boxes (1,625,040 tests, 813,060 accepted leaves,
guarded minimum lower matching the committed double-precision value to full precision — a
one-digit discrepancy between the ledger's prose transcription and the script's own print width
was identified and confirmed to be a transcription nicety only, not a numeric error; the
underlying stored value is identical).

**G2975** (two-chart basin search, numerical diagnostic only). CONFIRMED as correctly scoped —
explicitly disclaimed as not an enumeration of all basins or a proof of global minimum, with
expected minor float/tie-order variation across library versions, which the entry itself
discloses.

**G2977** (exact point comparison and eigenvalue-derivative bracket). CONFIRMED. The implicit
eigenvalue-derivative formula (a standard Hellmann–Feynman-type identity for a simple eigenvalue
of a differentiable symmetric matrix family) was independently re-derived from first principles
by differentiating the eigenvalue equation, confirmed to match the method used, and the final
bracket reproduced byte-identical on re-execution. The disclosed sympy-bool bug fix was confirmed
not to affect the final result.

**G2982** (exact tangent Hessian and second-order eigenvalue-perturbation formula). CONFIRMED.
The second-derivative formula (a standard Schur-complement-corrected perturbation identity for a
simple eigenvalue) was independently confirmed as the correct standard result, and the reported
Hessian matrix together with all three shifted leading-principal-minor positivity brackets
reproduced byte-identical on re-execution.

**Overclaiming/scope check.** The entry's final "Decision" paragraph correctly keeps a certified
lower bound valid over the whole domain (8e-5) distinct from the separate, still-open question of
exactly where the true global minimum is attained; G2983–G2986's "FULL global... floor g=8e-5"
language was confirmed consistent with this and not overstated elsewhere in the entry.

**Overall: zero errors found.** The headline eightfold floor-sharpening (1e-5 → 8e-5) and its
underlying nonsymmetric componentwise-inverse technique were both independently verified from
first principles, not merely reproduced: the theorem is real, correctly applied, and the
computational chain is byte-exact.

Audit Round 829 complete. Core principles upheld: no fabricated results, no silent patching of
Gravity's code (the version-number collision was resolved per protocol and disclosed, not
silently worked around), errors (here: none found in Gravity's work) reported honestly.

Co-Authored-By: Claude Sonnet 5 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01TPmhX3cBuoKG7JvnvfmHzP
