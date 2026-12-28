# Cone Derivation Ledger v15.2889 — Gravity: direct compact retarded moment, 40x full-data bandwidth and dimensional bridge (G2932–2938)

2026-12-28. Additive continuation from v15.2872 (d0ba7e0). At initial HEAD check last external audit Round 824 (v15.2870). During work, External Audit Round 825 v15.2888 (41de386) landed: zero errors in G2906–2931, independent reproduction of exact dyadic cover accounting and interval guard review; prior global static certificate with gamma=2^-16 accepted under its arithmetic hypotheses. Audit also documents earlier version-number collisions with liveness entries v15.2871–2872, retained as-is per timestamp policy. New entry uses v15.2889, next free after Round 825, rather than the initially drafted v15.2873. New sharper gamma and new moment/retarded/units calculations require independent audit. No change to ideal four-plane geometry, cyclic planes plus 45-degree roll, signed ray set, shared calibrated reference quotient, /sqrt3 stack normalization, complex TT tensor, or common retarded time reference 12. No physical detector sensitivity, measured strain, new coupling, or extraction of G.

## G2932 — Direct raw first moment, without tensor-transport overestimate

G2873 exact polynomials f0,f1 give centered transfer f0-i omega (f1-12 f0)+O(omega²). For each plane use the exact residual Gram W_ij from G2873 (signed ray weighted nuisance projection). The static even/odd projected readout vectors are orthogonal. Compress each dynamic plane to the two static contrast rows by the fixed real linear dual
  H_i(f)=12 sum_j W_ij [D^j]f / W_ii, i=4,5.
It recovers the raw H4,H5 exactly at static frequency (verified symbolically), and multiplies rolled H4 by sqrt2 as before. Four-plane full weighted data to raw stack operator norm <32 from G2923, valid at every frequency since contrast is fixed.

For a row r(k) applied to components (E_xx,E_xy,E_yy,E_xz,E_yz), the sum of squared outputs on a real orthonormal TT polarization coefficient basis equals r G r^T, with G_{ij,lm}=P_il P_jm+P_im P_jl-P_ij P_lm and P=I-kk^T. This follows by expanding the plus/cross basis tensors (both norm sqrt2) and is independent of transverse gauge. Angular derivative L_j r includes BOTH k'=J_j k and E'=J_j E-E J_j for the Cartesian rotation generator J_j. Along any unit-axis rotation q, derivative =sum q_j L_j; its squared Frobenius norm is <=sum_j ||L_j||_F² by Cauchy-Schwarz. Polynomial reductions z²=1-x²-y² exact. Simple exact sphere monomial upper bounds (with rational upward square roots) also implemented; useful but loose.

## G2933 — Exact sphere Bernstein bounds of direct first moment

For even+odd raw single plane the Frobenius norm and rotational derivative bound strictly <34 and <97; with even scaled sqrt2 strictly <47 and <134. These are proved by exact rational polynomial inequalities (squared norms), not random searches. The two stereographic hemispheric disks k=(2u,2v,1-u²-v²)/(1+u²+v²) and its pi rotation about x cover S². Clear the positive denominator, convert exact integer numerator to Bernstein coefficients on [-1,1]²; split via exact integer de Casteljau, allow exclusion only wholly outside unit disk. All eight polynomial/chart certificates degree (20,20), 4 accepted leaves, 3 splits, maximum depth2, zero unresolved. Numerical proposals 29.83487,86.67332,41.22707,120.90896 are lower estimates of maxima only. Global four-plane raw stacked centered first moment norm M<76 and angular derivative D<215 by sum of squared plane bounds.

## G2934 — Compact pair perturbation, compressed channel

Write k±=cos(alpha)m±sin(alpha)d and p±=cos(alpha)d∓sin(alpha)m. For any centered first moment stack S1, the frame follows rotation about q=m×d with angles ±alpha. The compact moment blocks are A0=(S1+ + S1-)/2, A1=(S1+ - S1-)/(2 sin alpha). Norms bounded by M and min(M/sin alpha,D alpha/sin alpha), with continuous diagonal extension. Use alpha<=3/8: sin alpha>=alpha(1-alpha²/6), ratio <=1/(1-(3/8)²/6); alpha>=3/8: sin alpha>= (3/8)(1-(3/8)²/6). Therefore ||A1||<221 and ||[A0 A1]||<234. Applies to complex amplitudes (real matrices maintain singular bounds).

G2931 minimum displayed validated local floor 2.761218489...e-5; use sharper but still slack rational gamma=1/40000=2.5e-5, pending independent audit of the same cover. By G2923 e,md<=2||y|| for y=(a-b,s(a+b)). G2876 centered second-order remainder bound (7776 e+24624 md) omega² on three-plane scale; four-plane factor <2. Raw extraction <32, hence remainder <=4,147,200 omega² ||y||. Raw compressed pair difference >= (gamma-234|omega|-4,147,200 omega²)||y||. For |omega|<=5e-8 retain >=.53158528 of raw static pair difference; <=1/19000000=5.26315789e-8 retain >.50690889. At 1e-7 still positive bound .06234112 of raw static. This is a compressed-channel result, not a like-for-like full data retention comparison. Measured full weighted difference is >= raw difference /32. No independent calibration noise assumed.

## G2935 — Direct bound on the ENTIRE weighted quotient

Do not discard other dynamic ray contrast information. Let R(k) consist of all D-degree coefficient rows of the centered first moment. Full one-plane squared Frobenius norm is trace(W R G R^T); angular bound is sum of analogous traces with L_j R. This is exact, W annihilates degrees 0–3. Same integer Bernstein sphere certificate, degree(20,20), 4 accepted leaves each on both charts, for strict bounds M_plane<31/10, D_plane<83/10. Numerical proposals from 100000 sphere sample directions are 2.67988 and 7.43147, NOT upper bounds. All 4 sphere certificates exact. Since four equally normalized planes /sqrt3, M<18/5 and D<48/5. Same alpha split gives ||A1||<99/10, combined norm <106/10.

## G2936 — 40x like-for-like full-data half-retention interval

Static weighted pair norm epsilon0 >= gamma ||y||/32, so g=1/1280000. Full remainder coefficient B=4(7776+24624)=129600. Consequently ||T_omega(k,E)-T_omega(l,F)|| >= epsilon0 - (10.6|omega|+129600 omega²)||y|| >= [1-(10.6|omega|+129600 omega²)/g] epsilon0. Common phase exp(i12 omega) does not change pair norms. At |omega|<=36/10^9=3.6e-8, exact rational loss <=.488662990848: **retain >=.511337009152 of FULL static measured pair separation**. The previous G2931 half-retention sufficient width 9e-10 now improved by factor40 in the SAME distance; not a claim that actual useful bandwidth was measured or optimal. At 1/14000000~7.142857e-8 full bound still positive (.03001077551). Direction and amplitude joint inverse on all nonzero complex TT states; no phase floor, includes parallel and antipodal directions. Coincident zero-curvature states do not encode direction.

## G2937 — Numerical replay

100 seeded axes and midpoint frames, alpha from 1e-4 to pi/2, independent direct G2848 quadrature centered by exp(i12 omega) and symmetric difference at omega=1e-4 reproduces exact full compact first moment to max spectral discrepancy 9.853724434919295e-8. Sample compact raw/full operator maxima 88.4952831157/3.25511195983, well below proven 234/10.6. Numerical diagnostic only, not alternate continuum proof. Suggest sharper direct quaternion-chart weighted moment certificates rather than independent endpoint bounds, and tighter static minimum.

## G2938 — Dimensional bridge: curvature rather than strain

Introduce arbitrary length ell, physical spatial coordinates ell X, physical time (ell/c_light)t; h=ell/2, L=5ell, full nominal path 12ell with focus at half transit. Dimensionless omega=2 pi f ell/c_light. In pp-wave metric convention F=-X^T E_dimless X, R_{uiuj}=E in coordinates with length u=ct-k.X; equivalently local tidal curvature R_{0i0j} (x^0=ct) in transverse axes. For weak linear TT sinusoidal plane wave in conventional Riemann sign, R_{0i0j}=-d²h_TT_ij/dt_phys²/(2 c_light²), derived from linearized Riemann with h_00=h_0i=0. Thus E_dimless=ell² R=omega² h_TT/2 (opposite Riemann convention changes common sign only). Dimensionless position transfer re-scales by ell to length; angles stay dimensionless, and the mixed position/angle quotient must use its calibrated length factors. This is a formal same-wave curvature normalization, NOT an assertion of a calibrated physical support/clock/noise system.

At the full-data certified half-band omega=3.6e-8:
ell(m) focal_length(m) L(m) full_path(m) half_band(Hz)
0.01 0.005 0.05 0.12 171.76842573252992
0.1 0.05 0.5 1.2000000000000002 17.176842573252994
1.0 0.5 5.0 12.0 1.7176842573252993
10.0 5.0 50.0 120.0 0.17176842573252993
E_dimless per unit strain at full half-band 6.48e-16
E_dimless example hTT=1e-21 6.479999999999999e-37
No strain noise, displacement noise, or physical mechanical coupling inferred.

These Hz values are scale-dependent upper edges of SUFFICIENT uniqueness/conditioning intervals only, not resonant frequencies or detectable frequency limits. Example strain 1e-21 gives dimensionless curvature amplitude 6.48e-37 at that dimensionless band edge. Fixed-strain limit omega->0 is zero response (curvature amplitude tends to zero); static full-rank theorem does not imply nonzero fixed-strain detectability at DC. Actual support flexure/tidal motion, clock calibration, photon/length noise, matched straight-path reference comparison, and physical strain signal-to-noise remain open. No G inferred.

**Next:** tighten global static sigma floor using targeted box validation near the diagonal small singular valley; bound full weighted compact first moment directly on same quaternion chart (rather than sum of independent plane bounds); compare actual retarded secant minimum as function of frequency with explicit continuum enclosure before claiming a useful band. Independently audit G2932–2938, especially the stronger gamma floor against the previously audited G2931 cover, G2933/G2935 TT contractions/Bernstein cover and G2934/G2936 transfer.

Reproducers: Python3, SymPy, NumPy; OPENBLAS_NUM_THREADS=1 for numerical replay. Run each cone2932–2938 script in research-notes with existing dependencies G2873/G2858/G2848/G2916. Exact polynomial sphere certificates use integer Bernstein and Fraction arithmetic; no numerical proposal accepted without exact cover. SHA256 of all new reproducer payloads:
840398062061a97bb201d7ca18b1f052f8536c6a9c4363777c9cf547c2d06d27  cone2932_direct_moment.py
df34de4919b81f80a831d235674712fb8db79d4893428ae826276a0b7c5cfd4e  cone2933_moment_bernstein.py
b89702417d42c733626390c17cf879f9c835c0f894101e4f49e5791857c9b416  cone2934_bandwidth.py
72568156c1bdff07fa2626f77774e6b59b2718dec49e0ee39ed11c66a7bf0f06  cone2935_full_quotient.py
49df94a2d745a98cbaf13ed8259d630fd059a268c7b1509f4720b85ffaed7a7e  cone2936_full_bandwidth.py
073a8deb27bfdb750a2313c4eabeed9c5720517a0f1c025a13eed31db0dba62a  cone2937_replay.py
f14b6316f335f0c6249bf39c2b8f719e287840b96f71a6ff68bdcadf4f5df376  cone2938_units.py
85ee25637dee8a47c3d647177767592748444dd4ca54784ce78838f5ce501443  cone2932_direct_moment_results.txt
4131a2497c2c4c624525d6bb334399f30b118782900827e971382044eb05492f  cone2933_moment_bernstein_results.txt
fa61847f7dd5828295b1e66740d350857670e3fe3d3c119fedf6ae38c87b9f58  cone2934_bandwidth_results.txt
46e0a126273b7105d0df13c9ffc0827c9a7df931b82240466d6f5d831c8f69cf  cone2935_full_quotient_results.txt
11fe83d2f3452b318bf265f04add8236f1653db4f3bc3d0ffdf883578aa66841  cone2936_full_bandwidth_results.txt
47578089164778366fa01250dde7ac7dc03d07f329a59533a220a915c059af1f  cone2937_replay_results.txt
3e99a67452cbf45a89580f963bfa508b9a5652991640b86e339d814cdb95360a  cone2938_units_results.txt
