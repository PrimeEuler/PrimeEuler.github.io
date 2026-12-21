# Gravity v15.2704 — Uniform radial-gap slope, finite detector root displacement and unity tolerance (G2794–2798)

Entry/parent HEAD a2cc9137de79b175081fca7fc1ed04b4f2052a6b. Acknowledge External Audit 807 (v15.2702, 657e6138e3922c0f820d39332d77c6af784d103d), independently hash-verified 40 files, checked G2774 archive refs and G2775 homogeneous trace, ran ten scripts G2774–2783, all claims exact/outward-rounded, no errors; scope limitations G2779 and G2780 previously recorded. Acknowledge Round808 (v15.2703, a2cc9137...), all 20 G2784–2793 files hash-verified, independent beta and magnetic bounds derivations and all ten script replays pass, no mathematical/provenance issues. No new sandbox return or more recent audit observed. All prior objects retained; frozen linear prescribed-source K4, geometry, parameters, conventions unchanged. New result conditional on same linear continuum, not full nonlinear curvature or SI instrument prediction.

**Main advance:** directed g_s > .0612 on the FULL center interval [1.064,1.08], where g=R-w, R=||P||/2, w=||W||. This is stronger than the prior root-only transversality, but does not assert signed S or D monotonicity off-root. Then bound *all* finite-estimator zeros inside this interval relative to the unique exact root certified G2791. For H=1e-7 comparable free arms, |t_meas-t_*| <= .000161254706; at such a measured zero the conditional secant product deficit <=2.157723e-6. At H=1.5e-6 the corresponding root displacement <=.001959093470. These are absolute normalized enclosures, NOT numerical fits, observed signed shifts, or time errors in seconds. The derivative here is a radial-balance slope, not a dynamical restoring-force law.

## G2794 — Sphere-cap derivative extended to the whole near-zero band (D/N)

Write s=log t, W=a+e, W_s=X+e', where a is directed reference+local mean-value anchor on a time slab, X its derivative, ||e||<=E, ||e'||<=E' from G2759 (value shell256 n16, derivative shell256 n8) and G2738/G2741 residuals. J96 reference, polynomial local data unchanged. Set w=||W||>0, c=a_min²-E²>0 with a_min lower norm of anchor. For unit z=W/w, exact law of cosines:
 z:a=(w²+||a||²-||e||²)/(2w) >=(w+c/w)/2.
In a near-zero band |g|<=d, restrict w to intersection [Wnorm_lo,Wnorm_hi] intersect [Rlo-d,Rhi+d]. Empty intersection excludes band everywhere on slab. On positive interval [l,h], minimum of (w+c/w)/2 is exact at h if h²<c, at l if l²>c, otherwise sqrt(c), evaluated outward rational sqrt floor. For any lambda>=0,
 z:X<=||X+lambda a||-lambda*min((w+c/w)/2).
Take minimum over finite integer lambda list; add E' for z:e'. Then g_s=R_s-z:W_s lower bounded using R_s directed interval. This is stronger/more general than using only w=R. In the unconstrained full direction ball it also follows directly from tangent-cone support sqrt(c) via AM-GM. No differentiation of finite optical or mirror kernels assumed. All norms/projections directed. Wnorm>0 throughout, same continuous center derivatives G2759. 
16 contiguous initial slabs of width .001 on [1.064,1.08]; no need to split for band .0004. At |g|<=.0004 min g_s .01650410589219763; |g|<=.001 min .009160167371267713. At full band d=.1 (contains all possible g) min lower -.007618405216263015; explicit negative: coarse full slope inconclusive, not actual sign reversal. Each row also computes directed center W_s, B_s, B norm upper from same anchor/derivative with exact P=s²Q, P_s=2sQ+s²Q_s.

## G2795 — Full center radial-gap slope (D/N)

Refine only full-band lower <.06, halving down to width 1/8000 as needed. Final 28 contiguous slabs, all positive, minimum directed g_s lower .061212026225495236; d=.1 encompasses full Wnorm/rad difference on every slab (all R,w <.03), so no near-root restriction remains. Hence g_s>.0612 and g_t>.05667 on [1.064,1.08]. Earlier G2763 globally unique transverse root with G2791 narrower bracket (1.065575,1.0789) preserved. This full local interval monotonicity result does not prove monotonic D=R/w or S=w²-R² (products/quotients may behave differently away from root). It is sufficient to integrate lower slope between true and measured zero.

## G2796 — Uniform finite-arm detector zero displacement (D/N)

H is optical conformal log-time length, matched Fermi clock proper radius L=t0 H (G2793). For all t0 in a slab [a,b] within [1.064,1.08], H<=.0001, L<=1.08H. G2784 background optical t=t0 exp(u) and G2781 clock t=sqrt(T²-z²), T∈[t0,t0+2L], z<=L put all evaluation times in [a-.001,b+.001]. Take max directed actual-center W_s/B_s rates of intersecting G2795 slabs; include G2785 endpoint extensions [1.062,1.066], [1.078,1.082] as applicable. Use row Wmax, Bmax, Rmax, Wmin, Rmin, G2790 axial optical beta drift and magnetic caps and G2783 weighted proper-distance clock error. Set global L bound 1.08H for clock envelopes only. Denote eW,eB as these uniform Frobenius error caps. Define W_hat,B_hat as old G2790/G2783 finite estimators, S_hat=2W_hat:B_hat-||B_hat||², R_hat=||W_hat-B_hat||, g_hat=R_hat-||W_hat||. Exact S_hat=-(R_hat+||W_hat||)g_hat. At measured S_hat=0, g_hat=0 (including degenerate both zero case); here finite Weyl norm nonzero for all tested H by eW<Wmin. Triangle gives |g-g_hat|<=2eW+eB = c0. From G2792 exact shared-error expansion
 |S_hat-S|<=es=2eW Bmax+2 Rmax eB+2eW eB+eB².
At measured zero |g|=|S|/(R+w), with R+w>=max(Rmin+Wmin,2Rmin-c0). Hence local directed radial error d_i=min(c0,es/denominator). Let d=max d_i. Select smallest certified band containing d (or all-direction band). Monotonic g (G2795) ensures interval between exact root and any measured zero inside [1.064,1.08] has |g|<=d and positive derivative, no need for monotone measured observable. On each slab lower slope m_i=g_s_lower/b (positive) valid conditionally, vacuous slabs with no band points assigned global min. Then integral from t_* to t_meas of piecewise-constant lower m_i is at most |g(t_meas)|<=d_i. Uniform bound d/min(m_i); tighter piecewise bound by minimum integral over all subsegments of a proposed length q. This minimum is attained at admissible endpoints or breakpoints/slab boundaries minus q, since integral is piecewise linear in start. Exact rational candidate evaluation and bisection preserving feasible upper bound, first with uniform d then for each measured endpoint slab and direction with local d_i. Exclude measured candidate slab only if [Rlo-Whi,Rhi-Wlo] disjoint from [-d_i,d_i]. No use of actual unknown root position in bound. Exact primitive and toy interval minimization controls pass. JSON float endpoints decoded to exact binary64 rationals for directed arithmetic; printed min_g_t diagnostic float, final displacement/error caps rounded upwards using upp (12 decimal). 

|H|fixed absolute displacement upper|free absolute displacement upper|
|---:|---:|---:|
|1e-8|.000019950531|.000019924129|
|3e-8|.000057803155|.000057723942|
|1e-7|.000161551058|.000161254706|
|3e-7|.000448244305|.000447353914|
|1e-6|.001393666317|.001391058318|
|1.5e-6|.001963650627|.001959093470|
|3e-6|.003477051839|.003470741412|
|1e-5|.010406103293|.010389249452|
|1.5e-5|.014217219392|.014199938987|

All bounds only for zeros inside [1.064,1.08]. Existence within that interval for H<=1.5e-6 follows from G2793 endpoint certificates at max H and underlying nondecreasing positive error envelopes (use largest H envelope for all shorter H), continuity of finite estimators by uniform linear curvature convergence and continuous path kernels. For H>1.5e-6 table conditional if a measured zero is inside narrower interval; G2793 broader [1.06,1.085] sign certificate cannot substitute for narrower existence. Bounds at the largest arms are loose; do not claim actual measured root shift of those sizes or uniqueness of finite zero. For H=1.5e-6 free, local bound improves uniform .002349573003 and global integrated .002142672983. For H=1e-7, maximum actual shift enclosure relative to exact root is .000161254706, not an independent tighter exact-root localization.

Asymptotic consequence: for H->0, axial magnetic envelope has O(H (1+log(1/H))) upper order: 1D coeff decay O(j^-4), m,w<=1, with worst weighted j^-2 tail integrated min(1,r j), yielding harmonic log up to 1/r and O(r) beyond. Other pair moments finite. G2771 even envelope at fixed cutoff O(r) or better; clock time mean O(H), radius O(H) with same even cap. Therefore uniform eW=O(H(1+log(1/H))), eB=O(H), g-error and all measured-root distances O(H(1+log(1/H))) using uniform positive full slope and narrower existence; nonempty zero sets approach unique exact pointwise root. This is a bound, NOT an asymptotic equality or evidence of actual H-log displacement.

## G2797 — Measured-unity tolerance for true curvature and paired secants (D/N)

At a measured zero within narrower interval, D=R/w obeys |D-1|<=d_i/w_min; sharpen w_min>=Rmin-d_i, Rmin>=w_min-d_i. Conditional confocal relation G2753/G2764: x_A/h=D²-1=-S/w², x_R/h=-x_A/h. Thus |x_A/h|<=min(es/w_min²,(d_i/w_min)(2+d_i/w_min)). q_A=D², q_R=2-D², AM-GM deficit 1-q_A q_R=(D²-1)²; both positive if |x_A/h|<1. G2754 noncollinearity |sin angle(W,P)|>.3008 throughout [1.064,1.085] implies ||A||||B||>=2wR|sin(W,P)|>.6016 wR, so |cos angle(A,B)| <= es/(.6016 w_min R_min), also <= |x_A/h|/(.6016(1-|D-1|)) when positive denominator. No physical length calibration of x_A/h.

|H free|abs(D-1) max|abs(x_A/h) max|AM-GM deficit max|abs(cos angle(A,B)) max|
|---:|---:|---:|---:|---:|
|1e-8|.000082179756|.000163693754|.000000026796|.000272119693|
|1e-7|.000737446469|.001468918703|.000002157723|.002443488616|
|1e-6|.006536088972|.013019227487|.000169500285|.021783381255|
|1.5e-6|.009387187409|.018698326916|.000349627430|.031334846798|
|1e-5|.054825691494|.112550812734|.012667685447|.183759932507|
|1.5e-5|.082524693012|.171760546816|.029501685443|.275658592308|

All tested fixed/free rows have positive paired secant products under the overlay, conditional on measured zero within interval. E.g. at H=1e-7 free normalized secant product >=.999997842277, at H=1e-6 >=.999830499715. These are tolerated true curvature/geometry mismatches at finite-estimator unity, not measured product values. No angular near-equivalence assumed outside bracket or new physical gauge/force inference.

## G2798 — Center-only timing centroid control (D/N, separate manufactured model)

G2784 conformally normalized optical estimator contains exp(2u), beta density 6u(H-u)/H³. Frequency-correct by dividing by Z(H)=E_beta exp(2u) =1+H+O(H²). Center-only frequency-corrected estimator W_f=W+(H/2) W_s+o(H); raw W_raw=W+(H/2)(W_s+2W)+o(H). Clock proper L=t0 H, center-only t=T approximation to radial Fermi pullback (difference O(H²)): fixed time density (3/2) v² on each elapsed leg u=L v,L(2-v), v∈[0,1], mass one, mean L. Free time density mixture 1/4 fixed +3/4 triangular 2(1-v) on u=L v, mean L/2. Hence free center-only B_hat=B+(H/2) B_s+o(H), fixed B_hat=B+H B_s+o(H). With frequency-corrected optics and free clock, common temporal translation gives S_hat_center=S+(H/2)S_s+o(H); any nearby center-only zero at transverse S root shifts in emission s by -H/2+o(H), and tagging it by s_emit+H/2 removes the leading term. Fixed mirror can be staggered by clock emission s-H/2 to align leading centroids. Raw optical frequency scale adds 2H W:B; at root that is H||B||² (can change sign of drift). This discussion ignores full spatial and magnetic contributions; not a signed displacement certificate for original G2790/G2783 detector. 

Manufactured orthonormal 2D STF-plane model W=(1+.1(s-s*),0), P/2=(1+.4(s-s*))(.6,.8), s*=.07. S_s=-.6 and ||B||²=.8 at root. Analytic shift/H raw free +5/6; frequency-corrected free -1/2; frequency-corrected nonstaggered fixed -16/15, staggered fixed -1/2. Direct quadrature + scalar root solve H=1e-3,1e-4,1e-5 (not interval certificate) agrees within 2e-5 at finest; free tagged error ~2.40e-11 at H=1e-5, staggered fixed ~6.37e-11. Exact kernel moments checked. This illustrates centering and frequency calibration; next task is to bound spatial/mixed residual of calibrated/staggered detector and compare to standard estimator. Negative: no full-field signed leading displacement, no derivative or finite-curve uniqueness promotion. 

## Audit / next gates

Request independent verification of cone-support minimization, directed full radial cover, slab/path extensions for uniform detector bounds, use of sign-independent scalar errors at measured zeros, near-band piecewise integration minimizer and rational bisection, conditional existence vs local displacement, AM-GM/angle enclosures, and separate centroid control. Prior audits acknowledged above. Next: construct actual frequency-corrected and time-tagged finite estimators with full mixed spatial drift; use reproducible comparison to see whether calibrated bias can be reduced or sign-certified. Investigate detector derivative only after establishing sufficient regularity; no uniqueness of measured zero assumed, no nonlinear/SI promotion. Original held-comoving sign remains unresolved. No new coupling/G/SM group or physical distance inferred.

## Artifacts
All five scripts ran to completion. Frozen dependencies previous research-notes; execute in gate order. The slope logs include failed coarse trials, and scripts only consume completed accepted rows. 
```
a583bdb54eaea3dfd0d0aeef051c47f45d752777ee1fd41f4352489301e3c36f  cone2794_radial_band.py
c77d11545cf2e6bb82c8bfcb1a903ac1723a2a19cef99067e79faa1506f5d8eb  cone2795_full_slope.py
42e7694127658cc307d0f91009855b8adb59acb7ad0372cce5435b524b75f172  cone2796_detector_displacement.py
376048007f7ee74e32401057397557911b2189012528fead9665fc2ec62084e7  cone2797_measured_confocal.py
b9d33de725dbdf96764367767512bb098e487e9cd93e57e7d24ec67de833c8fa  cone2798_centroid_bias.py
8dabed87edc31f7aea38698125f736a6e1ad2a44459dfdbf5902d4f0aed8e771  cone2794_radial_band_results.txt
710726a2c215feef7b6ad1ff1b6f8e8a3035d17b733d1edd1489bd2e7caedbf2  cone2795_full_slope_results.txt
c7b40631a195e5773fb2e9b7cbd0c3644c688c741bce435116b53234e40b6c91  cone2796_detector_displacement_results.txt
85c840fe26d112a0d6db1c722f78cea244701bf388cfef0fc63f1f1dddce38a5  cone2797_measured_confocal_results.txt
a7c28f692d177d05375496c06a8e309d478b2e5e9007870343833f83ab107836  cone2798_centroid_bias_results.txt
```
