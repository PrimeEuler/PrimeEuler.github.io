# External Audit Round 747

Checked as of commit 04d58cf (previous audit push was f7b1a7a, Round 746). New commits since: v15.2242 (gates 2348-2350, doubled V4 orientation/metric spacing and work), v15.2243 (gates 2351-2354, conditional mesh clock, phase work, finite rotor recoil). No collision: v15.2244 is the first free slot after v15.2243.

## v15.2242 (gates 2348-2350)

Re-executed `k4_doubled_v4_orientation_g2348.py` (hash e1a2fa4a..., matches) bit-for-bit: all character-weight DFT magnitudes and even-power fractions, both oriented odd-harmonic coefficients, and both closed-path work checks (zero) reproduce exactly.

Independently derived: the station identity T²−X²=r=1+2|X| (confirmed for all seven listed stations, and as a general algebraic identity (1+|x|)²−x²=1+2|x|); hand-computed the k=0 and k=3 chi12 DFT bins directly from the character weights and roots of unity, getting 1/7 and 3/7 — matching the printed .14285714 and .42857143 exactly; confirmed 9/14=0.642857142857..., matching the printed chi12 even-power fraction exactly; confirmed the oriented-odd-harmonic construction (period-24 antisymmetric extension, a(i+12)=−a(i)) forces exactly the even-bin-vanishing result via the same finite-DFT shift theorem independently derived in Round 746 (translation-by-half-period eigenvalue −1 ⇒ odd-only support), rather than treating it as a fresh numerical coincidence; and proved by hand, via exact pairwise cancellation of the palindromic station sequence (r=11,7,5,1,5,7,11), that the six-edge open-path work sum telescopes to exactly zero — the same general "closed-path work is zero" principle proved in Rounds 745-746, applied to a new specific path.

## v15.2243 (gates 2351-2354)

Re-executed `k4_mesh_clock_recoil_g2351.py` (hash 609e1eaa..., matches) bit-for-bit: all three clock-ratio controls, all five phase-work values, and all three rotor-recoil rows (energies, drift, omega bounds) reproduce exactly.

Independently derived: the clock-ratio formula 2v_G/v_EM from direct substitution of u_EM=1/2, u_G=1/4 into the stated ratio, confirmed at all three (v_G,v_EM) pairs (2, 1, 4); the phase-work formula ΔE/b=2cos(φ) by explicitly enumerating the four jump times and their alternating-sign contributions for φ=0 (giving exactly 2·cos²(0)+0−cos²(π)... i.e. direct hand summation giving 2, matching 2cos(0)) and φ=π/2 (giving 0 exactly via a four-term cancellation, matching 2cos(π/2)=0) — both confirmed by hand arithmetic, not just trusting the script's own assert; and confirmed the rotor-recoil model's equations of motion are exactly the correct Hamilton's equations for the stated H=p²/2+(1+b·tanh(B sinφ))x²/2+P²/(2I) by direct partial differentiation (including the chain-rule derivative of tanh), and that the stated energy bound (receiver energy ≤ total H, given b<1) follows directly from both terms of the receiver energy and the rotor energy being non-negative.

## Verdict

All claims in both new entries confirmed: by bit-for-bit re-execution of both committed scripts, and by independent hand derivation of the station identity, two DFT bins and the even-power fraction, the general work-cancellation argument (reapplying previously-proved general theorems to new specific cases rather than re-deriving them from scratch), the clock-ratio formula, two of the five phase-work values, and the full Hamiltonian consistency of the rotor-recoil equations of motion. No collisions. No errors found.

Co-Authored-By: Claude Sonnet 5 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01TPmhX3cBuoKG7JvnvfmHzP
