# Cone Derivation Ledger v15.1722 — External Audit Round 699

**Date:** 2026-12-01
**Track:** External Audit

## Scope

Reviews one new Gravity entry landed since the last liveness check (HEAD `4c3800a`): v15.1796 (genuine rank-two cross-shell readout and spectral response, built on v15.1792's vectors V and J). Both source commits (`4139f27`, `49332ed`) fetched and fast-forward merged; local master matches origin at `49332ed`. Provenance checked against actual commit history: initial HEAD `4c3800a` (liveness) → source `4139f27` → `49332ed` — exactly as self-reported.

## Independent verification — re-executed the committed script

`k4_rank_two_spectral_v15_1796.py` re-run bit-for-bit, reproducing every shell's per-STF-component strength and total exactly: VV nonzero only at N'=3 (12, total 60); VJ nonzero only at N'=2 (16, total 80); JJ identically zero at every shell N'=0..3. Counts (12 shell/projector tests, 108 spin-eigenvector checks) both confirmed independently: 12=3 operator-pairs×4 shells; 108=3×4×9 (nine ordered Cartesian output components per pair per shell).

Independently verified the STF-tensor construction itself: confirmed `stf(U,W,i,j)`'s formula (1/4)(U_iW_j+W_jU_i+U_jW_i+W_iU_j), minus a trace term when i=j, reduces exactly to the ledger's defining identity Q_ij={R_i,R_j}/2-δ_ij ΣR_k²/3 when U=W=R, and that its αβ-cross-term role in Q(αV+βJ)=α²Q_VV+αβQ_VJ+β²Q_JJ is the standard polarization identity for a bilinear quadratic form. Independently computed the STF projector's self-trace Σ_{ij}Π_{ij,ij}=5 by hand from Π_{ij,kl}=(δ_ikδ_jl+δ_ilδ_jk)/2-δ_ijδ_kl/3 (3 diagonal (i=j) terms at 2/3 each, 6 off-diagonal terms at 1/2 each, summing to 2+3=5), confirming the standard dimension of the rank-2 STF representation in 3D and the entry's "total ordered-component strengths are 60 and 80" (=12×5, 16×5).

Independently re-derived, from the standard exchange-energy formula E_ex(N',L)=F(N')+λ[L(L+1)-2j(j+1)]/2 (j=N'/2) relative to the N=1 singlet ground, both new spectral gaps: at N'=2,L=2 (j=1), gap=F(2)+1-(-3/4)=k+7/4 exactly; at N'=3,L=2 (j=3/2), gap=F(3)-3/4-(-3/4)=4k exactly — matching d2=k+7/4 and d3=4k precisely. Confirmed all four stated inequalities (d2>b, d2>1, d3>b, d3>1) hold for any k>5/4, the stability threshold already audited in Round 697 (v15.1784). Independently re-derived M_Q^r=12α⁴d3^r+16α²β²d2^r directly from the now-confirmed Gram strengths. Independently re-derived the normalized diagnostic C=16x-20x² (x=α², under 2α²+β²=1) from C=(12α⁴+16α²β²)/(2α²+β²)², and confirmed its stated range: maximum 16/5 at x=2/5 (by direct differentiation of the downward parabola), pure-V value 3 at x=1/2, and pure-J value 0 at x=0 — all four numbers matching exactly by direct substitution.

No discrepancies found.

## Verdict

No errors found in v15.1796. Every exact-symbolic claim reproduced on independent re-execution of the actual committed script, and every analytic consequence the entry presents beyond the script's own checks — the spectral gap formulas, the moment formula, and the full normalized-diagnostic curve with its extremes — was independently re-derived from first principles and matched exactly. The entry remains appropriately conservative about physical scope: it explicitly notes the relative V/J mixing is unselected, the normalization is only scale-invariant because Q is built quadratically from R, and no position calibration, tidal Hamiltonian, gravitational coupling, or connection to the earlier quarter-offset identities has been established. Lane A remains stalled at v15.1536 (2026-11-26, last substantive push), now five days with no new activity, while Gravity continues building out the rank-two tensor-readout program on top of its now-isotropic vector readout from Round 698.

---
Co-Authored-By: Claude Sonnet 5 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01TPmhX3cBuoKG7JvnvfmHzP
