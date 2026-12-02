# Cone Derivation Ledger v15.1952 — External Audit Round 707

**Date:** 2026-12-02
**Track:** External Audit

## Scope

Covers everything landed since Round 706 (HEAD `0925039`) through HEAD `a1c4e4f` at the time of writing: six Gravity entries moving from the relativistic/Kerr-flux comparator track into real Teukolsky/Regge-Wheeler scattering (v15.1928, 1933, 1936, 1941, 1942, 1945) and four more Sandbox Suzuki R4 blocks (v15.1932, 1940, 1944, 1948). All commits fetched and fast-forward merged; local master matches origin at `a1c4e4f`. No version-number collisions this round.

## Gravity v15.1928 (relativistic frequency sensitivity, horizon flux comparator)

Independently re-derived the full Schwarzschild circular-orbit sensitivity chain from the stated J=r/√(r-3), E=(r-2)/√(r(r-3)), Ω=r^(-3/2): confirmed `dE/dr=Ω·dJ/dr` (E'=ΩJ') by direct differentiation, then `B=-dΩ/dJ=3(r-3)^(3/2)/(r^(5/2)(r-6))` via the same route, its near-ISCO limit `B~1/(4√2(r-6))` by direct Taylor expansion, and the Newtonian comparator `B_N=3/r²`. Independently solved `B(r)=β` for all five quoted β values using my own formula and root-finder (not their script) and got `r=18.4568607023, 11.5209238917, 7.8558219467, 6.6106144857, 6.1791705134` — exact matches. Verified the Kerr horizon-flux identity `F_E-Ω_H F_J=(ω-mΩ_H)²` algebraically from the stated F_E, F_J. Re-executed the script: reproduces all five fold radii, seven finite-difference sensitivity ratios, and all sixty horizon-flux sign checks exactly. No errors.

## Gravity v15.1933 (active Smith chart, canonical two-mode amplifier)

Independently re-derived the signed-shell Cayley identities `Q=T²-U²-V²=μ²`, `Γ=(U+iV)/(T+μ)`, the sheet classification by sign of `1-P`, `Re z=(1-P)/|1-Γ|²`, the past-sheet bounds `I≤-2μ` and `-T-μ=2μ/(P-1)` (via direct limits), and the two-mode-squeezing identity `active T=-μ(1+2/sinh²r)` when `P=cosh²r` (reduces to the standard `cosh²r-sinh²r=1` identity) and the SU(1,1) hyperboloid relations `T=μcosh2r, I=2μsinh²r`. All confirmed exactly by hand. Re-executed the script: reproduces the 24 Bogoliubov matrix checks (max error `2.6645352591003757e-15`) and the exact Kerr threshold/energy numbers `.537452706842503`/`.007464558529780865`. No errors.

## Gravity v15.1936 (Kerr scalar scattering, active-port calibration)

This entry performs genuine numerical integration of the Teukolsky scalar radial equation on Kerr (DOP853, multiple cutoffs) — re-executed the actual script rather than hand-deriving the physics. Reproduces every claimed transmission/gain value exactly across all 12 (a,ω) configurations, the refinement at a=.99,ω=.8 (`Z=.0017774713815275067, T=.021032448895071387, residual=-4.030109579389318e-13`), the max coarse-fine discrepancy (`1.27e-5` at Schwarzschild ω=.551), and the max flux residual (`1.38e-10`). No errors.

## Gravity v15.1941 (independent angular/two-sided radial matching)

Re-executed the refined Jost-matching scattering script: reproduces the 33 angular-eigenvalue comparisons against `scipy.special.obl_cv` (max error `7.460698725481052e-14`) and all four refined-gain/cutoff-change triples exactly, matching the ledger's digit strings precisely (e.g. a=.99,ω=.8: gain `.0017774794450384768`, successive cutoff changes `5.656748403026768e-10`/`8.415490526658687e-11`). No errors.

## Gravity v15.1942 (spin-one angular ladder, Schwarzschild EM scattering)

Independently verified the first-order angular perturbation formula `dA/dc|_{c=0}=-2ms²/[l(l+1)]` from the stated diagonal matrix element (standard first-order perturbation theory), and the Schwarzschild EM potential peak `V_max=l(l+1)/27` at the photon sphere r=3 by direct substitution. Re-executed the script: reproduces the spin-reversal symmetry check (max `6.572520305780927e-14`), the slope check (max `6.825871812221607e-10`), and all six EM transmission values exactly (l=1: `.001975846622257545, .8258577418399548, .9995380645464707`; l=2: `1.8832072904059713e-07, .003419386090801677, .7855087988159649`), plus the max flux residual (`1.6305915506720225e-9`) and max cutoff discrepancy (`2.2600344162793107e-7`). No errors.

## Gravity v15.1945 (spin-one Kerr Maxwell scattering)

Re-executed the full Teukolsky spin-(-1) radial scattering script (polynomial-seed asymptotics, DOP853, 10 configurations at coarse and refined cutoffs): reproduces all ten refined gain values exactly (e.g. a=.99,ω=.5: `-.9685839506069873`), the largest coarse-fine discrepancy (`5.761061607767459e-7` at Schwarzschild ω=.1) and largest rotating discrepancy (`2.331206783168227e-9` at a=.99,ω=.2) exactly. The entry also describes an uncommitted cross-check against v15.1942's independent Schwarzschild EM implementation ("import both sources... compare prior scatter(1,w,600)[1] against negative new scatter(...)"); I reproduced this myself from scratch by importing both committed modules directly and computed the same four discrepancies the entry claims (`4.91218225383977e-09, 2.7767465327066532e-08, 2.206295290907434e-08, 1.8871303408829476e-09`) — exact matches, confirming two independently-coded scattering implementations agree. No errors.

## Sandbox v15.1932, v15.1940, v15.1944, v15.1948 (Suzuki R4 blocks, steps 3713–3968)

Same treatment as prior rounds, all four run in parallel in isolated environments: verified all twelve artifact SHA-256 hashes, diffed each producer against the frozen v15.1536 original (exactly the four claimed differences each time), then reran all four end to end. All four give `STATUS=R4_BLOCK_COVERAGE_PASS`, all 64 states passing in each (arcs 7722–7785, 7786–7849, 7850–7913, 7914–7977), with every bound matching the ledgers' claims to float64 precision — several match the full printed digit string exactly (e.g. every block's max propagated and max direct fourth root), the rest agreeing to ULP-level noise far below the ~20–40 margin to target. The anchor weight in my environment hashed to the **frozen** bytes `466af764...` in all four reruns — eleven independent confirmations total since Round 704. Coverage after this round stands at 4800/8019 arcs, all now independently audited through this block.

## Verdict

No mathematical errors found anywhere in this batch (six Gravity entries, four Sandbox blocks). No version-number collisions. Gravity's track has moved decisively from phenomenological parametric-resonance models into genuine black-hole perturbation theory (Teukolsky/Regge-Wheeler scattering on Schwarzschild and Kerr backgrounds, with real numerical ODE integration, correct citations to the actual superradiance/Starobinsky-Churilov literature, and an internal cross-check between two independently-coded implementations that I independently reproduced myself) — this is a substantive increase in rigor and physical content over the earlier Smith-chart/Casimir comparators, and it holds up under full re-execution. Sandbox's Suzuki R4 coverage continues to advance cleanly with the anchor-weight question fully settled by now-overwhelming repeated confirmation.

---
Co-Authored-By: Claude Sonnet 5 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01TPmhX3cBuoKG7JvnvfmHzP
