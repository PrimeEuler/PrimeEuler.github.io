# Cone Derivation Ledger v15.1738 — External Audit Round 703

**Date:** 2026-12-02
**Track:** External Audit

## Scope

Reviews two new Gravity entries landed since Round 702 (HEAD `75acf40`): v15.1848 (mass covariance circle and Rindler curvature control) and v15.1852 (action-normalized acceleration curvature and half-step covariance). All four source commits (`2c81178`, `6a30903`, `f4b71d9`, `586b601`) fetched and fast-forward merged; local master matches origin at `586b601`. Provenance checked against actual commit history: v15.1848 initial HEAD `75acf40` (Round 702) → `2c81178` → `6a30903`; v15.1852 initial HEAD `6a30903` → `f4b71d9` → `586b601` — exactly as self-reported.

## Independent verification — re-executed both committed scripts

- `k4_mass_covariance_rindler_v15_1848.py`: re-run bit-for-bit (1600 rational mass-partition checks). Independently re-derived f(1-f)+(f-1/2)²=1/4 by direct expansion (the AM–GM mass-partition identity); independently derived the general 1+1 curvature identity R^x_txt=NN'' from the Christoffel symbols Γ^x_tt=NN', Γ^t_tx=N'/N by direct computation of ∂_x(NN')-NN'·(N'/N)=NN'' (confirming both the Rindler lapse N=1+gx gives R=0 identically, and the quadratic lapse gives R=Nk identically, not just at the two tested points); independently derived da/dx+a²/c²=c²N''/N by direct differentiation of a=c²N'/N; independently confirmed the lapse midpoint excess Kd²/(2c²) and its value 1/4 at d/L=1/2 by direct substitution; independently verified the mass-weighted-endpoint construction gives COM=0 and variance f(1-f) by direct algebra (not merely restating the script's own per-sample checks); and independently confirmed the STF contraction (2/3)f²(1-f)² (maximal 1/24 at f=1/2) and, going beyond the script itself, derived the Cauchy–Schwarz energy bound |r|²‖E‖/(4√6) from first principles (confirming 1/(4√6)=√6/24 algebraically).
- `k4_action_normalized_curvature_v15_1852.py`: re-run bit-for-bit (1010 exact action/mass-circle checks). Independently re-derived the general 3D quotient-rule identity D_i a_j+a_ia_j/c²=c²D_iD_jN/N for the full quadratic lapse N=1+g·x+x^TKx/2 from scratch (writing acc=∇N/N and expanding its Jacobian via the quotient rule), and separately confirmed the affine (K=0) case gives identically zero via the same method; independently confirmed the equal-weight pair-covariance identity ((g+hn)(g+hn)^T+(g-hn)(g-hn)^T)/2-gg^T=h²nn^T by direct expansion, and its STF trace 2h⁴/3 (giving 1/24 at h=1/2, cross-checked exactly against the independently-confirmed v15.1848 equal-mass value); independently confirmed the Casimir shift identity j(j+1)+1/4=(j+1/2)² and its j=0 evaluation; independently confirmed the exact test count 1010=101×10; and independently confirmed all three mass-scaling ratios (κ̂∝m⁻², b̂∝m⁻¹, κ̂/b̂²=Ec²/A² independent of m) from the stated λ=ħ/(mc) scaling by direct substitution.

No discrepancies found.

## Verdict

No errors found in v15.1848 or v15.1852. Every exact-symbolic claim reproduced on independent re-execution of the actual committed scripts, and the key general identities in each (the curvature formula R^x_txt=NN'' and its 3D quotient-rule generalization, the equal-weight pair-covariance formula, and the Cauchy–Schwarz energy bound) were independently re-derived from first principles rather than only checked at the specific points the scripts test — with v15.1852's h=1/2 STF value (1/24) cross-validated exactly against v15.1848's independently-computed equal-mass value, a genuine consistency check between the two entries. Both entries remain candid about scope: v15.1848 explicitly notes the 1+1 comparator is not a 3+1 vacuum Einstein solution and that a nonzero spatial tidal component need not represent vacuum STF curvature; v15.1852 explicitly notes a trace-free lapse Hessian alone is not a vacuum solution (nonzero K requires spatial curvature for a genuine static vacuum), and that the mass-scaling ratios follow from the choice of Compton unit rather than any change to the physical field. Lane A remains stalled at v15.1536 (2026-11-26, last substantive push), now six days with no new activity, while Gravity continues extending its equivalence-principle/Rindler-curvature comparator program.

---
Co-Authored-By: Claude Sonnet 5 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01TPmhX3cBuoKG7JvnvfmHzP
