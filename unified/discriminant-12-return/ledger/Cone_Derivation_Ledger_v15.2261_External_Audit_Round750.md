# External Audit Round 750

Checked as of commit a7d8657 (previous audit push was 2235956, Round 749). New commits since: v15.2258 (gates 2362-2364, general resonant curvature and divided-difference compensation), v15.2259 (gate 2365, matched-fundamental odd-harmonic Floquet detuning), v15.2260 (gates 2366-2368, odd receiving ladder and phase interference). No collision: v15.2261 is the first free slot after v15.2260.

## v15.2258 — General resonant curvature and divided-difference compensation

Re-executed `k4_divided_difference_feedback_g2362.py` (hash 260d7a0d..., matches) bit-for-bit: all five polynomial residuals and all local-feedback-coefficient rows reproduce exactly.

Independently derived, before checking against the script: the second-derivative formula d²K/dJ²|_{J=0}=h''(C)/m²-2ω'(C)/m by direct chain-rule differentiation of K=h(C-J/m)+ω(C-J/m)J; the curvature-cancellation condition ω'(C)=h''(C)/(2m); and, most substantially, proved in full generality (not merely checked numerically) that the exact divided-difference formula ω(P)=[h(C)-h(P)]/[m(C-P)] makes K₀=h(C) identically for every P on the fixed-C line — a direct algebraic substitution showing ω(P)·m(C-P)=h(C)-h(P) cancels h(P) exactly, leaving a constant. Verified by Taylor expansion that this exact formula's derivative at P=C reduces to the earlier local curvature condition, confirming consistency between the two results rather than treating them as independent claims. Hand-derived two of the five polynomial residuals from scratch: for h=P³, exact ω=(1+P+P²)/2, linear-tangent residual factors to exactly (P-1)³ (matching the standard binomial expansion); for h=P⁴, residual factors to exactly (P-1)³(P+3) — both confirmed by direct polynomial expansion. Confirmed the quadratic case ω=(C+P)/(2mI) at h=P²/(2I) matches exactly the η=1/2, m=2 result already independently verified in Round 748.

## v15.2259 — Matched-fundamental odd-harmonic Floquet detuning

Re-executed `k4_matched_fundamental_harmonics_g2365.py` (hash cdc77a61..., matches) bit-for-bit: all 15 rows (3 values of b × 5 harmonic truncations) reproduce exactly.

Confirmed the square-wave Fourier series f_M→(π/4)sgn(cosφ) is the standard textbook cosine-series identity for a square wave, correctly applied. Independently recomputed the entry's self-flagged "Correction" (distinguishing a superseded chat value from the actual script output): using the opt.x column, (square − sine) differences at b=.1,.2,.4 are 1.9997092165−1.9996886456=2.05709e-5, 1.9988529230−1.9987683825=8.45405e-5, and 1.9956656051−1.9952915626=3.740425e-4 — matching the entry's stated correction exactly in all three cases. Checked this audit thread's own committed history for the superseded value ("1.0571e-5") the correction note contrasts against; it appears nowhere in this thread's own text, confirming the correction is not addressing an error by this audit.

## v15.2260 — Odd receiving ladder and square-wave phase interference

Re-executed `k4_odd_ladder_g2366.py` (hash aac782e2..., matches) bit-for-bit: all four (b, r) tables and all three finite-slew FFT rows reproduce exactly, including the b=.2 row matching the ledger's printed values digit-for-digit.

Independently derived the exact two-segment discriminant formula cos(A)cos(C)−(1/2)(a/c+c/a)sin(A)sin(C) from first principles (direct matrix multiplication of two harmonic-oscillator propagators with possibly different stiffness/duration, matching the established segment-matrix construction from earlier rounds). Using A+C=rπ (from the definition of the phase-sum center Ω_c) and standard trig identities, derived — for odd r — that cos(C)=-cos(A), sin(C)=sin(A), giving D=−cos²(A)−(Q−1)sin²(A)·... simplifying to exactly D=−1−(Q−1)sin²(A) (using a/c+c/a=2Q), confirmed to equal the ledger's equivalent −1−(Q−1)cos²(rπδ/2) form via a half-angle identity relating sin(A) to cos(rπδ/2) for odd r. Confirmed the growth bound Ω_c·atanh(b)/(2π) via the standard identity cosh(atanh(b))=1/√(1-b²)=Q, so arccosh(Q)=atanh(b) exactly.

## Verdict

All claims across this batch confirmed: by bit-for-bit re-execution of all three committed scripts, and by independent from-scratch derivation of the governing formulas, including a full generality proof (the divided-difference exact-cancellation theorem) and a complete trigonometric derivation of the odd-harmonic discriminant identity. No collisions. No errors found; one entry's self-flagged chat-correction independently confirmed accurate and unrelated to this audit thread.

Co-Authored-By: Claude Sonnet 5 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01TPmhX3cBuoKG7JvnvfmHzP
