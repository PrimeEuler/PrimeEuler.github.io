# External Audit Round 739

Checked as of commit dd8248c (previous audit push was 24e3463, Round 738). New commits since: 2bf2bc9 (Gravity gates 2276-2278), dd8248c (Ledger v15.2207). No collision: v15.2208 is the first free slot after v15.2207.

## Script re-execution

Re-executed the actual committed `k4_secondary_pump_g2276.py` (hash cd14a71d6ee41b57856c00714cf14b722b08ae243f442f2091a52af51d3b25f6, matches both the ledger's claim and the committed bytes) in an isolated sandbox: all five (e,d) cases reproduce bit-for-bit — growth/e2 and peak/e2 values, drift bound 1.67e-16, matching the ledger exactly.

## Independent hand derivation

**Adiabatic elimination.** From K = I + Ω₀²J² + eT₀ with J²=diag(−1,−1,0) (established earlier rounds) and T₀ coupling x–z only: the quadratic form in x,z is (1/2)[(1−Ω₀²)x²+2exz+z²]. Eliminating the stiff z-coordinate (coefficient 1, order-1 restoring force) against the soft x,y sector (coefficient 1−Ω₀² ~ O(e²)) by setting z=−ex (z''≈0 in the fast limit) and substituting back gives effective X-stiffness (1−Ω₀²)−e², Y-stiffness 1−Ω₀² unchanged — exactly matching the claimed Kslow=diag(1−Ω₀²−e², 1−Ω₀²), derived independently rather than taken from the entry.

**Growth rate.** With Ω₀²≈1−2de² (dropping O(e⁴)), the quadratic part of Hslow is (1/2)e²(2d−1)X²+(1/2)e²(2d)Y², bracket {X,Y}=−1/2. Using dX/dt={X,H}=−(1/2)∂H/∂Y, dY/dt={Y,H}=(1/2)∂H/∂X (first attempt used the opposite bracket-sign convention and did not reproduce the claimed rate — caught the sign slip and redid it with {X,Y}=−1/2 exactly as stated): dX/dt=−de²Y, dY/dt=(d−1/2)e²X, giving d²X/dt² = d(1/2−d)e⁴X — exponential growth rate e²√(d(1/2−d)), exactly matching the claimed closed form, derived independently from the stated Hamiltonian and bracket.

**Separatrix radius.** On the full quartic Hslow=(1/2)e²[(2d−1)X²+2dY²]+(1/2)(X²+Y²)², writing X=R cosθ, Y=R sinθ: the quadratic part simplifies to (1/2)e²R²(2d−cos²θ) using (2d−1)cos²θ+2d sin²θ=2d−cos²θ. Setting H=0 (the ideal zero-energy separatrix) gives R²=e²(cos²θ−2d), i.e. R²/e²=cos²θ−2d — exactly the claimed relation, with maximum at θ=0 giving max R²/e²=1−2d, also exactly matching.

**Closed-form pulse.** Checked the claimed N(τ)=2AB/[A−B+(A+B)cosh(√(AB)(τ−τ*))] (A=2d,B=1−2d) satisfies (dN/dτ)²=N²(N+2d)(1−2d−N) by direct substitution at the symmetric case d=1/4 (A=B=1/2, N=0.5 sech((τ−τ*)/2)): computed (dN/dτ)²=0.0625 sech²(u)tanh²(u) and N²(N+A)(B−N)=0.0625 sech²(u)(1−sech²(u)); since tanh²(u)=1−sech²(u), these are identical — confirms the ODE by hand rather than relying on the entry's own SymPy residual check. Also confirmed the general peak value: at cosh=1 (τ=τ*), N=2AB/(2A)=B=1−2d, matching the claimed maximum independently of the e,d-specific numerics above.

## Scope note

The quartic term in Hslow (the nonlinear Coriolis/centrifugal contribution) was not re-derived from first principles here — only its consequences (separatrix radius, pulse shape) were checked, which independently constrains it but does not fully re-derive its origin. The entry itself flags this as "a formal leading slow reduction, not a rigorous uniform approximation theorem," which matches what was checked: the asymptotic numerical growth rates in the script converge toward the e→0 prediction with error consistent with O(e²) relative correction (e.g. d=0.25: 0.2524995, 0.2506250, 0.2501563 at e=0.2,0.1,0.05 against prediction 0.25 — error ratios ≈4:1 as e halves, consistent with O(e²)), not exact at finite e, as expected for a leading-order asymptotic result.

## Verdict

All checked claims in v15.2207 (gates 2276-2278) are confirmed, both by bit-for-bit re-execution of the actual committed script and by independent hand derivation of the stiffness reduction, growth-rate formula, separatrix radius relation, and closed-form pulse solution. One own near-miss (an initial bracket-sign-convention slip while re-deriving the growth rate) was caught and corrected before being written here. No collisions. No errors found in the audited material.

Co-Authored-By: Claude Sonnet 5 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01TPmhX3cBuoKG7JvnvfmHzP
