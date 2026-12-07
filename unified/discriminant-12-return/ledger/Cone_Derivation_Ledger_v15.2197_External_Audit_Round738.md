# External Audit Round 738

Checked as of commit c5269a3 (fetched; previous audit push was 19480bf, Round/liveness v15.2195). New commits since: 1e19922 (additive corrected v15.2161 reproducer), 83fdd08 (Gravity gates 2273-2275), c5269a3 (Ledger v15.2196). No collision: v15.2197 is the first free slot after v15.2196.

## 1. v15.2161 correction (Gravity's own entry, v15.2196)

Gravity's new entry explicitly confirms this thread's Round 737 finding: the original `k4_relational_rotor_g2248.py` (commit dedd6ebb) does not run as committed ("Earlier claim that committed source passed is false"). Confirmed the original file is still untouched since dedd6ebb (`git diff dedd6ebb -- k4_relational_rotor_g2248.py` is empty) — Gravity added a new file `k4_relational_rotor_g2248_corrected.py` rather than silently patching the original, consistent with protocol. This closes the open item carried in liveness notes since Round 737.

Re-executed the actual committed `k4_relational_rotor_g2248_corrected.py` (hash cdbdbf5f6a060b875cd5b8a2824b3afbbe10675af45d075432ce492b9bcc5c65, matches ledger claim and matches the committed file byte-for-byte) in an isolated sandbox: output is bit-for-bit identical to the ledger's claim — crossings 41/4, 21/4, -15/4; Q diagonal 0, 22/7, -60/77, -70/11; off-diagonals 4√3, 4√66/7, 10√6/11; sampled L6 peak 1.9178400927282074e-05; norm residual 1.1102230246251565e-15; PASS.

Independently re-derived (not just re-run) the crossing values from the diagonal E_L, K_L=L(L+1) established in Round 732 (E_0=90, E_2=57/2, E_4=-45, E_6=75/2; K=0,6,20,42):
- i=0: 90 − 57/2 = 6a → a = 41/4 ✓
- i=1: 57/2 + 45 = 14a → a = 21/4 ✓
- i=2: −45 − 75/2 = −22a → a = −15/4 ✓
- E_0−E_6 = 42a → 52.5 = 42a → a = 5/4 ✓ (matches the script's separate assert)

Independently re-derived Q[0,0] from the standard closed-form CG identity ⟨j,m;j,−m|0,0⟩ = (−1)^(j−m)/√(2j+1): for j=3 this gives CG² = 1/7 for every m, so Q[0,0] = (1/7)·Σ_{a=−3}^{3}(2a²−8) = (1/7)(2·28 − 56) = 0 — matches the asserted diagonal entry, derived without relying on the script's own CG call.

## 2. New Gravity physics (v15.2196/gates 2272–2275, `k4_antilarmor_boundaries_g2273.py`)

Re-executed the committed script (hash 2cb2a2d58160bb1dc8d237c9e44a14697184b94da6d86167e10e59eaf5dfe05d, matches both the ledger claim and the committed bytes) in isolation: discriminant polynomial, four numerical root pairs, nullspace/defective-eigenvalue message, canonical-chart expressions, and three delay values all reproduced bit-for-bit.

Independently re-derived the cubic by hand expansion: (z+1)[(z+1−w)²+4wz] = z³+(3+2w)z²+(3+w²)z+(1−w)², then subtracting e²(z+1−w) gives z³+(3+2w)z²+(3+w²−e²)z+(w−1)(w−1+e²) — exactly the script's asserted form, confirmed independently term by term.

Independently confirmed the headline instability claim: the constant term (w−1)(w−1+e²) is negative iff w−1<0<w−1+e², i.e. 1−e²<w<1 ⇔ √(1−e²)<Ω<1 (w=Ω²). Width 1−√(1−e²) = e²/2 + e⁴/8 + O(e⁶), matching the claimed e²/2+O(e⁴) by direct Taylor expansion.

Independently confirmed the Ω=1 factorization by hand: at w=1, p(z) = (z+1)·z(z+4) − e²z = z[z²+5z+4−e²], matching the script's assert without re-running sympy.

Independently confirmed the defective zero eigenvalue at Ω=1 by direct 3×3 block linear algebra (not via sympy): with J²=diag(−1,−1,0) and C=−I−J²−Q = [[0,0,−e],[0,0,0],[−e,0,−1]], null(B) reduces to null(C) (since the top block row forces the velocity component to 0). For e≠0, row 1 of C forces x₃=0, row 3 then forces x₁=0 (since e≠0), leaving x₂ free — nullity exactly 1, with the null direction along the second coordinate, matching the ledger's "stiffness kernel is y-axis" claim exactly.

Independently confirmed one delay value by hand: for f=0.01, arcosh(100) = ln(100+√9999) = ln(199.995) ≈ 5.298292, vs the log-approximation ln(200) ≈ 5.298317 — both match the script's two printed columns (5.298292365610485 vs 5.298317366548036) to full precision, confirming the claimed asymptotic (not exact) agreement is real and correctly characterized as approximate.

## 3. Scope and caveats (as stated by the entry itself, not reproduced as new audit findings)

The numerical discriminant-root search is float64, not a certified global partition (entry says so). The canonical-chart Jacobian=1 check is close to definitional (p_r is defined as ψ divided by dr/dJ, so the product is 1 by construction) and was not treated here as a nontrivial independent confirmation. No new G or physical-observable claims were made; none audited here beyond what's listed above.

## Verdict

Both new Gravity scripts (v15.2196, gates 2272–2275) reproduce their claimed output bit-for-bit from the actual committed bytes, and every mathematical claim checked above was independently re-derived by hand and matches. The v15.2161 defect flagged in Round 737 is now correctly resolved (additively, original preserved). No collisions. No errors found in this round's audited material.

Co-Authored-By: Claude Sonnet 5 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01TPmhX3cBuoKG7JvnvfmHzP
