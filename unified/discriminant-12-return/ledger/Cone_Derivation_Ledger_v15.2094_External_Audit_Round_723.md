# Cone Derivation Ledger v15.2094 — External Audit Round 723

**Date:** 2026-12-04
**Track:** External Audit

## Scope

Covers everything landed since Round 722 (HEAD `f7836a0`) through HEAD `6a97a52` at the time of writing: three Gravity entries (v15.2091, v15.2092, v15.2093), continuing the clock-selection thread resumed in Round 722. No Sandbox or Suzuki entries landed this round. All commits fetched and fast-forward merged; local master matches origin at `6a97a52`. No version-number collisions this round.

## Gravity v15.2091 (photon clock, affine response and radar discriminators)

Independently hand-derived every symbolic identity for the general power-law family `A=F^γ` before touching the script: confirmed `|dr/dτ|/c=\sqrt F` from `dr/dt=\sqrt{AF}` and `dτ=\sqrt A\,dt`; confirmed the lapse and affine log-gradients `γp/(2r^2F)` and `(1-γ)p/(2r^2F)` by direct differentiation of `\ln\sqrt A=\tfrac γ2\ln F` and `\ln\sqrt{F/A}=\tfrac{1-γ}2\ln F`; and confirmed the radial-screen response `(γ-1)p/(2r^3)` (matching the same formula established in earlier rounds). Independently derived the two headline relations `Z=G_{12}^γ` (so `D:=\ln Z/\ln G_{12}=γ$ identically) and `ZQ_{12}=G_{12}` from the definitions of `Z`, `Q_{12}` and `G_{12}` in terms of `A_1,A_2,F_1,F_2`, and hand-computed the redshift `Z` and affine ratio `Q_{12}` at `r_1=2,r_2=8,p=1` for all three `γ∈\{.5,1,2\}`, finding exact agreement with the ledger's claimed values in every case (including the internal consistency that `Z=Q_{12}` exactly at `γ=.5`, since `γ=1-γ` there). Reran the actual committed script (`cone2070.py`): all 4 symbolic checks pass, and every one of the nine redshift/affine/radar triples and the three analytic-vs-numerical radar residuals matched the ledger's claims exactly, bit-for-bit.

## Gravity v15.2092 (original action-frequency controls and phase projection gate)

Independently derived, from the stated `F=1-p/r$, $ρ=2\sqrt{p(r-p)}$, $a=c^2p/(2r^2)$, $g=a/\sqrt F`, the local exponent `d\ln w/d\ln F` for all five candidate frequency carriers by direct logarithmic differentiation, confirming `-r/(2p)$, $-x/p$, $-2x/p$, $-2x/p-\tfrac12$, $\tfrac12` exactly (writing `x=r-p`) for `1/ρ$, $1/r$, $a/V$, $g/V`, and the slope-normalized carrier `1/\sqrt{1+ρ'^2}=\sqrt F` respectively — the last confirmed via `ρ'^2=p/x` so `1+ρ'^2=r/x=1/F`. Independently verified the numeric ratios and finite-`γ` values at the "user-selected" radius pair `(2.25,10.9)` by hand to available precision, finding agreement with the ledger's claims in every digit checked. Reran the actual committed script (`cone2075.py`): 7 symbolic checks pass, and the full `(2.25,10.9)` row of ratios and finite-`γ` values matched the ledger's claims exactly, bit-for-bit (the script's unsimplified symbolic output, e.g. `-(p+4x)/(2p)` for the static-acceleration exponent, is algebraically identical to the ledger's `-2x/p-\tfrac12`, confirmed by hand).

## Gravity v15.2093 (SU(2) transport phase obstruction and projective metric)

Independently confirmed all nine symbolic identities by hand before running the script: the projector properties `P^2=P$, $\operatorname{tr}P=1`; the double-angle identity `2P-I=\sin(2ζ)σ_x+\cos(2ζ)σ_z`; the normalization derivative `u^Tu'=0`; the eigenvector relation `σ_y u=iu'` (direct computation: `σ_y(\cosζ,\sinζ)^T=i(-\sinζ,\cosζ)^T=iu'`); the resulting commutator identity `P'=-i[σ_y,P]$ (derived from $u'=-iσ_yu$ and $σ_y^T=-σ_y`); and the three Pauli-matrix involutions `σ_h^2=I`. Independently derived the Fubini–Study/quantum-Fisher-information chain in Gate 2083: confirmed `ds_{FS}^2=dζ^2` (since `\langle u|du\rangle=0`), confirmed `(ds_{FS}/dL)^2=p/(4r^3)=-K_{eq}/2` by direct substitution of `ζ'=-\sqrt p/(2r\sqrt{r-p})` and `dL=dr/\sqrt F`, and confirmed the dimensionless reduction `r^2I_L=p/r=1-F=k/(n+k)` exactly, cross-checking against the project's own `F=n/(n+k)` convention established in earlier rounds. Reran the actual committed script (`cone2079.py`): 9 symbolic checks pass, and all six DOP853 integrations' rates, gaps, state/population errors, integrated phases and tracking errors matched the ledger's claims exactly, bit-for-bit.

## Verdict

No mathematical or numerical errors found anywhere in this batch of three Gravity entries. No version-number collisions. The clock-selection thread continues to be internally consistent across an increasingly broad set of independent formalisms (power-law redshift/affine/radar discriminators, classical frequency-carrier candidates, and now an abstract SU(2)/Bloch-sphere transport and Fubini–Study geometric picture) — all honestly scoped as exploratory, with no physical clock-selection law or Cone-derived prediction claimed in any of the three entries.

---
Co-Authored-By: Claude Sonnet 5 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01TPmhX3cBuoKG7JvnvfmHzP
