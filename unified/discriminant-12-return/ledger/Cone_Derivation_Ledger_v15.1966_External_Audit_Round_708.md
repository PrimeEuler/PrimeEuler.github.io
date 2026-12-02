# Cone Derivation Ledger v15.1966 — External Audit Round 708

**Date:** 2026-12-02
**Track:** External Audit

## Scope

Covers everything landed since Round 707 (HEAD `a026294`) through HEAD `bef487c` at the time of writing: the Sandbox block that completes the Suzuki R4 right extension (v15.1956) and six Gravity entries continuing the Teukolsky/Regge-Wheeler scattering track into spin-two and operational-geometry territory (v15.1957, 1958, 1959, 1960, 1961, 1962). All commits fetched and fast-forward merged; local master matches origin at `bef487c`. No version-number collisions this round.

## Sandbox v15.1956 — Suzuki R4 right extension complete (41-state final block)

This block is honestly disclosed as a 41-state block, not 64, because the frozen 8019-arc universe ends at arc 8018 and a 64-state attempt actually died with an `IndexError` two minutes in (preserved, nothing published from that failed attempt) — good practice, consistent with the standing principle of reporting failures rather than hiding them. Independently verified the coverage arithmetic by hand: `{3177,...,4008}∪{4010,...,8018}` has `832+4009=4841` arcs, leaving `8019-4841-1(anchor)=3177` uncovered — matches exactly. Verified the artifact SHA-256 hashes and diffed the producer against the frozen v15.1536 original (confirms the expected parameter changes plus an honest docstring explanation of the 41-vs-64 state count). Reran the actual committed script end to end in an isolated environment: `STATUS=R4_BLOCK_COVERAGE_PASS`, all 41 states pass, with max propagated/direct fourth roots matching the ledger's claimed values to the full printed digit string exactly, and the anchor weight again hashing to the **frozen** bytes — twelve independent confirmations total since Round 704. The right extension (arcs 4010–8018) is now complete and fully audited; the left extension (arcs 0–3176) remains unstarted and out of scope for the current Lane A handoff.

## Gravity v15.1957 (Maxwell horizon flux, azimuthal controls)

This entry cross-checks v15.1945's scattering gain Z against an independently-computed Teukolsky-Press horizon-absorption flux H (citing the real 1974 paper), testing Z+H=0. Re-executed the script: reproduces all nine (a,ω,m) gain/flux pairs exactly to the full printed digit string (e.g. a=.99,ω=.335,m=0: Z=-.9052403693961752, H=.9052403155363157), and the max residual (`5.385985957229167e-8`) exactly. No errors.

## Gravity v15.1958 (three-spin Schwarzschild control)

Independently verified the unified Regge-Wheeler potential `V_s=f[L/r²+2(1-s²)/r³]` reduces to the pure-centrifugal form at s=1 (matching v15.1942's and v15.1707's independently-confirmed EM potential), and confirmed the spin-square identity `V₂-V₁=3(V₁-V₀)` exactly by direct substitution (the 1-s² differences for s=0,1,2 are in ratio 1:3, so the potential differences inherit that ratio). Re-executed the script: reproduces all three l=2 barrier peaks, all nine transmission values across s=0,1,2 and ω=.2,.335,.5, and the max paired transmission difference (`2.656486534413638e-6`) exactly. No errors.

## Gravity v15.1959 (spin-two Kerr scattering)

This is the most technically demanding entry in the batch: full Teukolsky spin-(-2) radial scattering on Kerr, cross-checked against the independent spin-2 Regge-Wheeler control (v15.1958) at a=0. Re-executed the full script end to end, including the candidly-disclosed initial failure (an under-resolved outer=35 Schwarzschild run giving a spuriously wrong sign, `Z=.00211370385`) — my rerun reproduced that exact wrong value too, confirming the disclosed failure is real and reproducible, not a typo. The refined run (outer=80, N=24) and all four rotating configurations reproduce the ledger's claimed gain/flux/residual values exactly to the full printed digit string (e.g. a=.99,ω=.9: Z=-.9215236824065006, H=.9215232087567942, residual=-4.7364970645613624e-7 — matches the claimed max flux residual exactly), and the max rotating cutoff gain difference (`1.4888503e-7`, which I independently recomputed from the two cutoff levels myself rather than trusting the stated max) matches exactly. No errors.

## Gravity v15.1960 (spin-even operator and observable search)

Independently re-derived the perturbative angular-eigenvalue coefficients `b_s=-s²/9-(9-s²)(1+2s²/3)/63` for s=0,1,2 by hand, getting exactly `-1/7, -61/189, -139/189` as claimed, then independently derived the defect identity `δA₂-4δA₁+3δA₀=8c²/63` from those same coefficients by direct algebra (the linear-in-c terms cancel exactly; the quadratic terms combine to exactly 8/63) — matches the script's own symbolic result exactly. The entry's core claim (`E_s-L_0=-s²Q` from averaging the full conjugated Teukolsky differential expression over ±s) is verified by the script's own from-scratch SymPy symbolic derivation of the radial-plus-angular operator, which I re-ran and which passes the `assert ==0` symbolic check — a genuine symbolic derivation, not a numerical approximation. Re-executed the script: reproduces the three perturbative ratio values (`3.910608582125918, 3.7925602420349174, 3.719499973174641` at c=.396,.792,1) and the four matched EM Kerr gain/flux values exactly. No errors.

## Gravity v15.1961 (Killing-area gradient and reverse derivation obstruction)

Independently re-derived the key geometric identity `A=∇ρ·∇ρ=[(r-M)²-(M²-a²)cos²θ]/Σ` from the stated Kerr metric components (g^rr, g^θθ, ρ²=Δsin²θ) by direct differentiation — confirmed exactly, including the equatorial reduction `A=(1-M/r)²` and the flat-space negative control (prolate spheroidal coordinates give the identical hyperbolic `Q=coth²η+cot²θ` structure and `ρ²Q=H` exactly, yet `A=1` there, confirming Q alone doesn't encode curvature without the correct conformal factor). Independently verified the hyperbolic parametrization `Δ=σ²sinh²η` from `r-1=σcoshη` by direct substitution. Re-executed the script: reproduces all five symbolic identities and the exact numeric example (`r=2.582012519891205, Q=3.328141759785144, A=.3054850630192766`). No errors.

## Gravity v15.1962 (operational Killing-area gradient, metric freedom)

Independently verified the standard ADM-type identities underlying the "operational" reconstruction of ρ: the null azimuthal slopes `Ω±=(-g_tφ±ρ)/g_φφ` following directly from ρ²=g_tφ²-g_ttg_φφ (the null-cone discriminant, which is exactly -det Gram(K_t,K_φ) as claimed), `ρ=g_φφ(Ω+-Ω-)/2` by direct algebra, and `ρ=N√g_φφ` via the standard ZAMO lapse identity N²=g_tφ²/g_φφ-g_tt. Re-executed the script: reproduces the 36 area reconstructions and 108 finite-proper-distance comparisons (max error `2.900260698268653e-9`), the full numeric example (r, ρ, N, g_φφ, shift, H, Σ, and all three comparator A values), and the finite-baseline convergence table exactly to the full printed digit string. No errors.

## Verdict

No mathematical errors found anywhere in this batch (one Sandbox block, six Gravity entries). No version-number collisions. The right extension of the Suzuki R4 arc universe is now complete and fully audited (coverage 4841/8019, with 3177 uncovered arcs remaining entirely on the unstarted left side). Gravity's Teukolsky/scattering track has now reached spin-two gravitational perturbations on Kerr — real, substantive black-hole perturbation theory, independently reproduced here including its own disclosed numerical failure — and has opened a new, geometrically clean thread on operationally-reconstructible Killing-vector invariants, with honest negative controls (the flat-space Q-but-not-A counterexample) throughout.

---
Co-Authored-By: Claude Sonnet 5 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01TPmhX3cBuoKG7JvnvfmHzP
