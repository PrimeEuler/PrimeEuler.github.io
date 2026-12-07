# External Audit Round 742

Checked as of commit a5ba8b0 (previous audit push was 73cfe3c, Round 741). New commits since (large batch): 8c108c9/a32ce85 (v15.2212, gates 2287-2290, Larmor susceptibility), ba38246 (ledger), 81565ae/23fa6cc/6ccbe94/d8751c2/ad13f2b/a1118eb (v15.2213, Sandbox field-lines payload), be95ad2 (v15.2214, gates 2291-2293), 1f6112b (ledger), 9174478/bbc2b17 (v15.2215, gates 2294-2296), a5ba8b0 (ledger). No collision: v15.2216 is the first free slot after v15.2215.

## v15.2212 — Phase-sensitive Larmor susceptibility (gates 2287-2290)

Re-executed both committed scripts bit-for-bit (`k4_larmor_susceptibility_g2287.py` hash 85354aff..., `k4_larmor_opposed_response_g2289.py` hash 3e13ec02...; both match the ledger's claimed hashes and the committed bytes). All printed values match: static susceptibilities -8/7, -2, -24/13 at K=-0.1,0,0.1; half-frequency matrix entries -4m/(3D), ±2im/(3D); Schur complement -m/D.

Independently hand-derived, from the spectral sum formula directly (not from the script's own simplify calls):
- The full chi=(A²-B²)/(2(D²-w²))·[[D,-iw],[iw,D]] closed form, by direct 2x2 matrix computation of each spectral term for both ± transitions.
- A²-B²=-2m from A²=R-m, B²=R+m (standard ladder amplitudes).
- The circular eigenvectors (1,±i) with eigenvalues -m/(D∓w), by direct matrix-vector multiplication.
- The anisotropic-spectrum static formula chi0=(R-m)/(2(D+K(2m+1)))+(R+m)/(2(-D+K(1-2m))) from second-order perturbation theory with the correct D·Jz+K·Jz² level spacings, then algebraically reduced it at j=3,m=2 to -2(D+8K)/[(D+3K)(D+5K)] and confirmed all three numeric values (-8/7,-2,-24/13) by hand substitution.
- The opposed-carrier block transform B=[[0,C],[C,0]] via full 4x4 block matrix multiplication by hand (U·diag(C,-C)·U^T).

## v15.2214 — Passive opposed response and rotor frequency compatibility (gates 2291-2293)

Re-executed `k4_passive_rotor_weld_g2291.py` (hash 0b5e5059..., matches) bit-for-bit; printed block matrix, half-frequency ratio i/2, and 9 rotor-crossing checks all reproduce.

Independently hand-derived: the general block form B=[[A,T],[T,A]] (A=jD/(D²-w²)·I, T=jw/(D²-w²)·[[0,-i],[i,0]]) from the same U-transform construction used for v15.2212 but with opposite-gap carriers C(D,-j), C(-D,j); the Schur identity A-TA⁻¹T=(j/D)I, using [[0,-i],[i,0]]²=I; the exact bare-crossing algebraic identity (P-1)²/(2I)-P²/(2I)+D=(D-P/I+1/(2I)); and the exact diagonal-degeneracy condition for the 9 numerical crossings (H00-H11=0 exactly, for any inertia/gap, given p=I·gap+0.5), which forces the eigenvalue gap to be exactly 2×0.03=0.06 regardless of inertia or gap value — confirming the claimed .06 splitting is not a coincidence of the 9 sampled points but an exact consequence of the chosen p.

## v15.2215 — Shared rotor resonance, dark leakage, recoil blockade (gates 2294-2296)

Re-executed both committed scripts: `k4_shared_rotor_dark_g2294.py` (hash 11be8863..., matches) and `k4_shared_rotor_dark_general_g2295.py` — this one's hash (047b1ef4...) differs from the ledger's claimed local-execution hash (14cd3bde...), but the entry itself discloses why ("committed source... changes import filename to repository source name"); confirmed the committed file's only functional content is the import line pointing at the actual repo module name, consistent with that disclosed, non-substantive difference. Both scripts ran to completion with no assertion failures; all printed values (dark leakage 0.04242640687119285, the four I-dependent rows, and the four general-coupling leakage values 0.042426..., 0.041231..., 0.072801..., 0.100005...) match the ledger exactly.

Independently hand-derived, working from the Hamiltonian construction rules directly (not from the entry's prose):
- The first-shell 3x3 projected matrix [[0,gs,gp],[gs,0,0],[gp,0,0]] and its eigenvalues 0,±G (G=hypot(gs,gp)) via the characteristic polynomial -λ(λ²-(gs²+gp²)).
- The dark state D=(gp|1,0>-gs|0,1>)/G as the λ=0 eigenvector, and confirmed by direct computation of H·D in the FULL (untruncated) ladder — not the projected 3x3 — that it has exactly zero vacuum-return component and leaks into |1,1> with amplitude (gp²-gs²)/G and into |0,2> with amplitude -2gs·gp/G.
- The general leakage norm ||H·D||=G exactly, for ANY gs,gp (via ||H·D||²=[(gp²-gs²)²+4gs²gp²]/G²=(gp²+gs²)²/G²=G²) — confirming the entry's own correction ("initial chat leakage formula 2|gs gp|/G applies only when gs²=gp², corrected explicitly") is itself correct: the general formula is G, not 2|gs gp|/G, and the two coincide only when gs=gp. Verified numerically that 2gs·gp/G=G exactly when gs=gp, resolving why the g2294 script's special-case assert (using 2gs gp/G at gs=gp=.03) is consistent with the more general g2295 result.

## v15.2213 — Sandbox: field lines of a uniformly accelerated charge are circles

This is a different physics domain (classical E&M, Liénard-Wiechert field) from the Gravity QM/rotor track, citing a known 1909 (Born) result. Re-executed both committed scripts from their actual bytes (hashes match the entry's claims exactly: field_lines.py 6f2e3f8b..., verify_circles.py 92935efd...). `field_lines.py`'s full output is byte-for-byte identical to the committed `output.txt`. `verify_circles.py`'s output matches the committed `verify_output.txt` to within a single last-digit floating-point difference at the 1e-13 level (theta=45: 2.706e-13 here vs 2.260e-13 committed) — both far below any threshold that affects the stated conclusion, consistent with ordinary floating-point non-determinism in the root-finding step, not a substantive discrepancy.

Beyond re-running their code, wrote an independent Liénard-Wiechert field evaluator from scratch (not copied from either committed script) and tested it at a freshly-chosen point *not* used in either committed script: for the theta=60 degree circle (claimed center (0,cot60)=(0,0.57735), radius csc60=1.15470), picked the point at circle-parameter angle 60 degrees from center, (x,y)=(1.0, 1.15470), confirmed it lies exactly on the claimed circle (residual -2e-16), computed the predicted tangent direction there by implicit differentiation of the circle equation ((cot(theta)-y, x) direction), and computed the actual retarded field there independently. The two directions matched to within a cross product of -3.3e-16 — i.e. exactly parallel to machine precision. This is a genuine independent confirmation of the physics (not just a re-run), separate from the entry's own verification method. Also independently hand-verified one of the printed sample checks, "E at (2,0) = [0.44444444, 0.]", by direct computation from the retarded-time condition and the Lienard-Wiechert formula (tr=-0.75, beta=-0.6, kappa=1.6, vel=(1.6·0.64)/(4.096·0.5625)=0.444444..., rad=0 since n-b and bdot are parallel) — exact match.

En route, confirmed (by trying a point exactly on the x=0 axis) that the retarded-time root search correctly returns no solution there, consistent with the entry's own stated caveat that x=0 is the Rindler horizon and has no field.

## Verdict

All claims across this batch (v15.2212, v15.2214, v15.2215, v15.2213) are confirmed: by bit-for-bit re-execution of every committed script, by independent hand derivation of the governing formulas (not merely re-checking the entries' own symbolic simplify calls), and in the Sandbox case by an additional from-scratch physics check using freshly written code and a freshly chosen test point. No collisions. No errors found; one immaterial floating-point last-digit discrepancy noted and explained, and one disclosed (non-error) hash difference confirmed to be exactly what the entry says it is.

Co-Authored-By: Claude Sonnet 5 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01TPmhX3cBuoKG7JvnvfmHzP
