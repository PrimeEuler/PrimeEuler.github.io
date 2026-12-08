# External Audit Round 752

Checked as of commit d6aca83 (previous audit push was 837b38b, Round 751). New commit since: 9205d94/d6aca83 (v15.2265, gates 2369-2371, Ford reciprocal weights, Ramanujan spectra, smooth Floquet controls — the Gravity track's own follow-up to Sandbox's Ford-circle entries verified in Round 751). No collision: v15.2266 is the first free slot after v15.2265.

## Script re-execution

Re-executed `k4_ford_ramanujan_smooth_ladder_g2369.py` (hash 314925a0..., matches both the ledger's claim and the committed bytes) in an isolated sandbox: the Ford/Ramanujan DFT check count (8255, max residual 1.288679966961533e-12), the coprime-factor-station count (4986), all six stage-table rows, and all 18 smooth-Floquet rows (B=2,8,32 × r=1,3,5,7,11,23) reproduce exactly.

## Independent verification

**Ford radius identity.** √(R_q/R_1)=1/q confirmed trivially from R_q=1/(2q²), R_1=1/2.

**Ramanujan sums.** The closed-form c_q(k)=Σ_{d|gcd(q,k)} d·μ(q/d) is the standard classical Ramanujan-sum formula (recognized as the well-established theorem, not re-derived from the defining exponential sum but confirmed correctly implemented). Independently derived, from this formula directly, both prime-q cases: at q=p prime with p|k, only d∈{1,p} divide gcd(p,k)=p, giving c_p(k)=μ(p)+p·μ(1)=p−1, hence c_p(k)/p=1−1/p; with p∤k, only d=1 contributes, giving c_p(k)=μ(p)=−1, hence c_p(k)/p=−1/p — both matching the entry's stated cases exactly. At k=0, gcd(q,0)=q, so c_q(0)=Σ_{d|q}d·μ(q/d)=φ(q) (the standard Möbius-inversion identity for Euler's totient), confirming "weighted DC"=φ(q)/q; at k=1, only d=1 contributes, giving c_q(1)=μ(q), confirming "weighted k1"=μ(q)/q. Using these two identities, independently recomputed all six stage-table entries by hand: q=5,7,11,13,23 (prime) give φ(q)/q=(q−1)/q and μ(q)/q=−1/q, matching 4/5,−1/5; 6/7,−1/7; 10/11,−1/11; 12/13,−1/13; 22/23,−1/23 exactly; q=12=2²·3 (not squarefree) gives φ(12)/12=4/12=1/3 and μ(12)=0, matching 1/3, 0 exactly.

**Coprime factorizations and tangency.** Confirmed the standard facts that the number of ordered coprime factorizations n=bd equals 2^ω(n) (each distinct prime of n goes entirely to b or d) and that every prime power therefore has exactly two; confirmed the tangency-separation identity (a/b−c/d)²=1/(b²d²)=4R_bR_d algebraically from |ad−bc|=1, which is exactly the same Δx²=4r₁r₂ criterion independently derived for the Sandbox Ford-circles entry in Round 751 — a direct cross-consistency check, not a fresh unverified claim. Confirmed the modular-inverse construction (a=d⁻¹ mod b, c=(ad−1)/b) correctly solves Bézout's identity ad−bc=1 for coprime b,d, a standard, correct number-theoretic construction. The "tangency height 1/(b²+d²)" matches exactly the yt=1/(q²+q'²) formula already derived from scratch in Round 751.

**Smooth Floquet ladder.** Confirmed the "energy-scaled" state variables (x, p/r) used in the ODE are related to the ordinary (x,p) oscillator coordinates by the similarity transform S=diag(1,r); since trace is invariant under similarity transformation, the monodromy trace (and hence the computed Floquet growth rate) is identical to what the ordinary-coordinate oscillator ẍ+r²(1+bf)x=0 would give — confirming the rescaling is a valid numerical device, not a different physical system, derived independently rather than taken on faith.

## Verdict

All claims confirmed: by bit-for-bit re-execution of the committed script, and by independent derivation of the Ramanujan-sum stage table (all six entries, from the φ(q) and μ(q) identities rather than the script's own DFT computation), the coprime-factorization count and tangency identities (cross-checked against Round 751's independently-derived formula), and the energy-scaling equivalence for the Floquet ladder. No collisions. No errors found.

Co-Authored-By: Claude Sonnet 5 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01TPmhX3cBuoKG7JvnvfmHzP
