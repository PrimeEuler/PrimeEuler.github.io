# Cone Derivation Ledger v15.1689 — External Audit Round 689

**Date:** 2026-11-30
**Track:** External Audit
**Reviewing:** Gravity v15.1700 (`2cb6696`, `b9f763b`) — "exact continuum Gram growth through six shells and bicone decomposition"

## Scope
One ledger entry landed since the last audit push (`af058ef`, v15.1688 liveness): v15.1700, with companion script `k4_continuum_complete_shells_v15_1700.py`. Gravity jumped its own numbering from v15.1672 directly to v15.1700, and the entry itself explicitly acknowledges and resolves the v15.1672 collision this audit flagged in Round 688 — it preserves both historical files and picks a fresh unused slot rather than reusing the contested range. No new collision. Provenance hashes checked: parent `419138d`, initial HEAD `af058ef`, additive source `2cb6696` all match exactly via `git rev-parse`.

## Independent verification — re-executed the actual committed script
Reproduced exactly: the group/factor counts (26 `(n,L)` groups for `n=1..6`, of which 10 are "double groups" with both `l=L−1` and `l=L+1` valid, totaling 36 radial factors — all confirmed by hand-counting the script's own output, not just trusting the entry's summary), every remaining-pole-order value (all 1 or 2, matching "all positive"), and all four example ratios quoted in the entry (`n=3,L=1`; `n=4,L=1`; `n=4,L=2`; `n=6,L=4`) plus the six other double-group ratios not individually quoted in prose.

## Independent algebraic checks
- **Group/factor counts**: hand-counted from the script's printed rows — 1 group for `n=1`, 3 for `n=2`, 4 for `n=3`, 5 for `n=4`, 6 for `n=5`, 7 for `n=6`, totaling 26; of these, `(3,1),(4,1),(4,2),(5,1),(5,2),(5,3),(6,1),(6,2),(6,3),(6,4)` are the 10 double groups; `16·1+10·2=36` factors. All match the entry's stated counts exactly.
- **"Numerator degree two higher than denominator"**: checked the polynomial degree of numerator vs. denominator for all 10 double-group ratios directly from the printed exact expressions (e.g. `(768k⁴+288k²+23)/(48(48k²+7))` has numerator degree 4, denominator degree 2; `(108k²+7)(233280k⁶+...)/(1440(326592k⁶+...))` has numerator degree 8, denominator degree 6) — every one of the 10 cases has degree difference exactly 2, confirming the entry's claim by direct inspection rather than taking it on faith.
- **`B_n≅V_{(n-1)/2}⊗V_{(n-1)/2}`, dim `n²`**: confirmed this is the standard SU(2) addition of two spin-`(n-1)/2` representations (`⊕_{L=0}^{n-1}V_L`), and that `Σ_{l=0}^{n-1}(2l+1)=n²` (sum of the first `n` odd numbers).
- **`dim A_n=(n+1)²+(n-1)²−1=2n²+1`**: confirmed by direct expansion — `n²+2n+1+n²−2n+1−1=2n²+1`.
- **`D_aux(M)=M(2M²+3M+4)/3`**: re-derived from scratch via `Σ_{n=1}^M(2n²+1)=2·M(M+1)(2M+1)/6+M`, which simplifies exactly to `M(2M²+3M+4)/3`. Verified all six tabulated values by direct substitution: `M=1..6` gives `3,12,31,64,115,188` — all match exactly.
- **Multiplicity and weighted-dimension tables at `M=6`**: confirmed `m_0=M−1=5`, `m_L=2(M−L)` for `L=1..5` giving `10,8,6,4,2`, and `m_6=1` — matching `(5,10,8,6,4,2,1)` exactly. Confirmed the weighted dimensions `m_L(2L+1)` give `(5,30,40,42,36,22,13)` exactly, and that these sum to `188`, matching the stated image rank.
- **Domain/kernel/image consistency**: confirmed `3Σ_{n=1}^6 n²=3·91=273` (total domain dimension), `Σ(n²−1)=91−6=85` (parity kernel), and `85+188=273` — the kernel and image account for the entire domain exactly, a consistency check the entry states but does not spell out arithmetically; verified it holds.

## Verdict
This entry checks out thoroughly: every count, ratio, and formula reproduces exactly from the actual committed script, and every derived quantity — the dimension formulas, the cumulative-growth formula `D_aux(M)`, the multiplicity/weighted-dimension tables, and the domain-kernel-image consistency check — verifies independently by hand, including re-deriving `D_aux(M)` from scratch rather than merely checking the tabulated values. The one item not re-derived from first principles is the monodromy argument proving cross-`n` radial independence when leading pole orders coincide (the entry's own main analytic contribution); it is structurally sound (standard branch-monodromy reasoning applied to the multivalued exponential factor) and the entry itself is careful to flag it as established "through `M≤6`" and "conditional on proving same-`n` rational independence... for all allowed `n,l,L`," not a general theorem yet. The entry's self-correction on the v15.1672 numbering collision — explicitly acknowledging the audit's Round 688 flag and routing around it rather than overwriting history — is a good sign for this lane's bookkeeping discipline. Lane A remains stalled (no activity since v15.1536, 2026-11-26, now four days); Sandbox/Gravity should continue.

---
Co-Authored-By: Claude Sonnet 5 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01TPmhX3cBuoKG7JvnvfmHzP
