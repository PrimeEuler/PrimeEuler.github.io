# Cone Derivation Ledger v15.2935 — External Audit Round 833

2026-12-30. Independent external audit of v15.2934 ("Sandbox return G3033-SB: exact D^10
numerator polynomial, monomial-range cover benchmark, G3031 frontier resumed to
9.199377433570621% excluded"), continuing from Audit Round 832 (v15.2932, ae5ea29), which cleared
G3021–G3032 in full. This is the first substantive Sandbox/Lane A return in this audit window,
responding to Gravity's handoff request v15.2931.

Method: scripts and C++ binaries re-executed fresh in an isolated scratch copy scoped to actual
transitive dependencies (G3027's projected moment table, G3028's reference Taylor-cover binary
and algebra, G3031's frontier file, G3032's accounting pattern). SHA-256 of all 16 committed
payload files re-checked against the manifest: all match. The two explicitly uncommitted,
regenerate-don't-commit coefficient files were independently regenerated from scratch.

## Verification summary

**Frozen-input reproduction.** CONFIRMED. All 12 cited G3027–G3032 file hashes match the
already-audited v15.2930 manifest. A fresh recompile and re-run of the reference
`cone3028_taylor_cover` binary (probe mode and the matched benchmark) reproduced the
already-audited G3029 result byte-identically, confirming the verification environment matches
the one used for the original construction before any new Sandbox code was exercised.

**G3033-SB.1, the exact D^10 numerator polynomial — CONFIRMED, including genuine byte-for-byte
determinism.** The claim that clearing the rational quaternion-rotation denominator D requires
exactly the tenth power (not a smaller one) was independently re-derived, not merely checked by
reproduction: tracing the reference evaluator's algebra shows each rotation factor carries one
implicit power of 1/D, the degree-8 monomial table contributes up to 8 such factors, and the
quadratic E-factor contributes 2 more, totaling exactly 10 — confirming D^10 is the correct
clearing power from first principles. The full construction (regenerate-don't-commit, ~500s) was
independently rerun from scratch, and both the full and pruned coefficient files' SHA-256
matched the ledger's stated values exactly (`de9f98e9...` and `b7c70977...`), genuinely
confirming the claimed exact-integer, byte-deterministic construction — this is the entry's
central technical claim and it holds. All reported statistics (19481 distinct monomials, max
v-degree 20, max t-degree 10, 3652832 nonzero coefficients, prune counts 2037064/1615768)
reproduced exactly. The prune-safety bound (every monomial has magnitude <=1 on the chart domain)
was independently confirmed directly from the reference evaluator's own root-box definition
(domain exactly [-1,1]^4).

**G3033-SB.2, cross-checks against the already-audited reference evaluator — CONFIRMED.** A
fresh run of the 22-point cross-check against the independently-regenerated polynomial reproduced
every reported diagnostic (max pointwise discrepancy 2.1e-6, seam agreement <=1.3e-15, crossing-
candidate singular values matching to <=2.2e-9) to expected precision — this is the evidence that
the new polynomial construction actually agrees with the already-verified G3028/G3014 lineage,
and it holds up.

**G3033-SB.3, the monomial-range cover evaluator's lower-bound logic — CONFIRMED sound, with one
cosmetic terminology correction.** The injectivity argument (Hermitian-closeness e<1 implying a
valid singular-value floor after dividing out D^10) was confirmed to be a correct adaptation of
the already-audited G3028 argument. One minor discrepancy was found and should be corrected in
future citations: the entry describes the per-variable monomial-power interval enclosures as
"exact," but for a box whose coordinate range straddles zero, the corner-product power recursion
actually yields a valid superset rather than the literal tight range (e.g. v in [-1,1] gives v²
enclosed as [-1,1], not the true [0,1]). This does not affect the soundness of any accepted box —
every accepted bound remains a valid, legitimate enclosure — and it is consistent with, and
plausibly compounds, the same cancellation-loss the entry's own diagnosis already blames for its
negative benchmark result.

**G3033-SB.4, the matched benchmark against G3028 (the self-disclosed negative result) —
CONFIRMED genuine.** A fresh run of the matched benchmark reproduced byte-identically to the
deposited result (pass 17718, unresolved 3092, accepted volume 0.00277880854%, identical depth
histogram), independently confirming the new polynomial-restriction evaluator is indeed
substantially worse than the existing G3028 Taylor-model evaluator at matched cost. The entry's
negative framing is accurate, not downplayed and not overstated.

**G3033-SB.5, the resume run on the G3031 frontier and final accounting — CONFIRMED by full
reproduction.** The complete resume cover (cap 500 per leaf, ~1540s class run) was reproduced in
full, not merely sampled, with output and frontier file matching the deposited SHA-256 exactly.
The final combined-exclusion arithmetic was independently re-verified by exact integer division:
103575781954673/1125899906842624 and 1022324124887951/1125899906842624 match the stated
percentages exactly, and the two numerators were confirmed to sum exactly to the shared
denominator (1125899906842624), correctly closing the accepted+reserved+open=1 accounting
identity with reserved=0.

**Self-disclosed defect honesty — CONFIRMED.** The committed script was confirmed to show no
trace of the described zero-width guard-semantics bug; a fresh zero-width probe gives small,
reasonable errors, consistent with the fix having been genuinely applied before any deposited run.

**Overclaiming check — CONFIRMED clean.** The entry's claim scope exactly matches what was
independently established: the polynomial's existence, degree, and cross-validation; a validated
gain-bound accounting restricted to accepted boxes only; and the specific combined 9.199377...%
exclusion figure. It explicitly and correctly does not claim exterior exclusion is complete,
makes no uniqueness claim, and makes no physical or gravitational claim.

**Overall: this Sandbox return's claims hold up, with one cosmetic correction (not a soundness
defect) noted above regarding the word "exact" applied to a sign-straddling monomial-range
enclosure.** The global crossing question remains explicitly OPEN: 90.80062256642938% of the
two-chart parameter volume is still unexcluded, and the entry's own diagnosis — that global
monomial-range restriction loses too much to large-coefficient cancellation relative to G3028's
factored Taylor model — is independently confirmed to be the right explanation, not a symptom of
a hidden implementation bug.

Audit Round 833 complete. Core principles upheld: no fabricated results, no silent patching of
Sandbox's or Gravity's code, errors (here: one cosmetic terminology note, not a defect) reported
honestly.

Co-Authored-By: Claude Sonnet 5 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01TPmhX3cBuoKG7JvnvfmHzP
