# Gravity v15.2700 — Fermi-calibrated supported/free clocks: continuum differential and hinge readout (G2780–2783)

Parent HEAD 908e5085320b79cb3d2cc23b1bed1964ed56b662 (v15.2699). Read Round 806 (v15.2698): G2764–2773 accepted. No new audit/sandbox return at the pre-publication HEAD check. Additive entry; all inherited objects unchanged. These are conditional frozen-model first-order continuum enclosures, pending independent audit; not finite-amplitude GR or SI predictions.

## G2780 — Equal initial proper-distance protocol (identity and manufactured controls)

The previous held-comoving round-trip functional G2778–2779 compares coordinate-position mirrors. Do not promote its unresolved differential sign. Define a different physical protocol: central freely falling clock, supported mirrors at equal radial Fermi proper distance L, or freely falling mirrors initially resting at that distance in central Fermi time. The background a=t/sqrt(3) has a flat radial 2D metric on every principal symmetry axis:
T=t cosh(x/sqrt(3)), z=t sinh(x/sqrt(3)), t=sqrt(T^2-z^2), x=sqrt(3) atanh(z/T).
Reflection in the two transverse directions makes the axis plane totally geodesic; at the center the spatial lapse gradient vanishes. For the smooth retained-band perturbation, spacelike geodesics orthogonal to the central worldline give the 2D Fermi metric -N(T,z)^2 dT^2+dz^2, N(T,0)=1, N_z(T,0)=0. With our electric curvature convention E=R_(TzTz) in an orthonormal frame, E=N_zz/N. The radial sectional curvature is invariant under changes of orthonormal frame within the 2D plane. Since background radial E is identically zero, the linear coefficient n of N=1+epsilon*n obeys

n(T,r)=integral_0^r (r-z) E(T,z) dz,

where the right side is the frozen first-order radial electric curvature pulled back on the background T,z grid. No first-order coordinate-identification or frame term from the background radial curvature survives. Retained-band curvature results G2685 and G2774–2776 and the exactly reconstructed local polynomial give the uniform linear continuum limit of these bounded integral functionals. We do NOT infer nonlinear C^2 metric regularity or continuum Fermi-coordinate existence at finite amplitude.

Supported protocol (emission T0):
D_s=-integral_0^L [n(T0+r,r)+n(T0+2L-r,r)] dr.
Free initial Fermi-rest protocol:
D_f=D_s-2 integral_0^L (L-u) integral_0^L E(T0+u,z) dz du.
Indeed delta z''=-n_z(T,L), with zero initial displacement and velocity; the round trip changes by twice the displacement at background reflection. These expressions are the coefficients of epsilon in the central proper round-trip time, not the total time. Both are negative integrals against nonnegative kernels. Kernel masses L^3/3 and 4L^3/3, respectively. For constant E the free-to-supported ratio is four (recovers G2767). Normalize C_s=-3D_s/L^3, C_f=-3D_f/(4L^3). Both are weighted averages of E with unit mass.

Symbolic moments: normalized mean elapsed T-T0 is L (supported), L/2 (free); normalized mean z^2 is L^2/10 (supported), 11L^2/40 (free). Direct manufactured controls with time-dependent quadratic spatial E=a+bT+cz^2 solve null d z/dT=+/-N and the freely falling geodesic z''=-N N_z+(N_T/N)z'+2(N_z/N)z'^2, including moving reflection. 24 controls pass; maximum fine-amplitude discrepancy against the linear coefficients 8.428e-11 supported, 3.374e-10 free. An internal inverse-N ray integration typo was corrected before archiving; reproduced controls use the stated null equation.

## G2781 — Directional continuum clock signal (directed bound)

Use t0 in {1.06,1.085}, L=.001, T0=t0, 0<=z<=L and 0<=T-T0<=2L. Background map puts the whole clock kernel inside [t0-L^2,t0+2L] in t, with |x|_infinity<=2z and |s-s0|<=(T-T0)+L^2/(1-L^2), s=log(t). Center B=W-P/2 uses G2716 reference, G2738 local slab, G2759 dynamic value tail; P=s^2 Q. J=64 reference, shell 256. Bound B_s via G2724 reference derivative, G2740 local derivative and G2759 derivative tail, subtracting P_s/2=(2s Q+s^2 Q_s)/2. Directed upper bounds on ||B_s||_F: .398773, .538608. Center W reference+dynamic remainder <.001789671, .004831541 respectively.

The trace electric term equals 9 t^-4 r in the G2775 notation. Its centered even spatial difference is bounded by (5/6) cap(R) from G2771, using trace pair coefficient <=4.5 c_q vs cap's 5.4 c_q. Thus per-axis E spatial error after removing the common center trace is bounded by
e_sp(R)=(38.371645+14.645159/2)R^2+(23/18)cap(R).
Here cap is the inherited even spatial phase-tail envelope, R=2L. At equal background T,z, the center trace is common to all axes and cancels in differences or trace-free projection. C is the diagonal vector of normalized clock averages; Bhat=STF(C). Since the STF projection contracts Frobenius norm, ||Bhat-B(center)||_F <= b_s*(mean u+L^2/(1-L^2))+(7/4)e_sp(2L). With the directed anchor and sqrt(2)<3/2 the pairwise difference error is at most (3/2)(eW+b_s*(mean u+L^2/(1-L^2)))+2e_sp(2L).

All three C_i-C_j, i<j, have strictly negative upper endpoints at both centers, for both protocols. Hence X-minus-Y first-order round-trip coefficients have positive directed bounds (display rounded outward):

|t0|Supported D_x-D_y, L=.001|Free D_x-D_y, L=.001|
|---|---|---|
|1.06|[7.505e-12,1.023e-11]|[3.042e-11,4.049e-11]|
|1.085|[6.744e-12,1.265e-11]|[2.751e-11,5.004e-11]|

These are normalized model time coefficients, not seconds. This is not a sign reversal of the raw clock difference; it is positive on both sides. It does not resolve G2779's old held-comoving sign, which is a different mirror protocol.

## G2782 — Combine finite clock B with finite optical W (conditional sign certificate)

Take W_hat from G2777 finite first-order optical reconstruction, normalized affine length 1e-7, ||W_hat-W||_F <= eWopt=.000093512736 (outward). A_hat=2W_hat-B_hat, hence eA=2eWopt+eB. S_hat=A_hat:B_hat; underlying S=||W||_F^2-||P||_F^2/4 is the previous hinge quantity. Both ||A|| and ||B|| are bounded by Wmax+Pmax/2. Therefore
|S_hat-S| <= (eA+eB)(Wmax+Pmax/2)+eA eB.
Use the G2772 directed center norm intervals and G2781 derivative rate, clock time mean and spatial worst radius. At L=.0005 supported early S_hat>5.4016e-5, late S_hat<-3.1398e-6; free early >6.1616e-5, late <-1.7099e-5. At .00075 and .001 this coarse bound fails to certify both signs for either protocol. Failure of the enclosure is not failure of the physical signal.

## G2783 — Weighted spatial modulus (exact Jensen improvement)

The G2771 envelope cap(R) is a nondecreasing concave function of R^2: its terms are nonnegative multiples of min(2,j^2 R^2/8) and min(2*tail,R*weighted_tail); its local R^2 term is linear. Hence use a positive kernel average and Jensen in R^2, with |x|_infinity<=2z. The exact spatial second moments from G2780 imply R_eff<=.633 L (supported) and <=1.05 L (free), giving eB <= b_s*(mean u+L^2/(1-L^2))+(7/4)e_sp(R_eff). This improves G2782 without changing the estimator or reducing the tail cap.

|Protocol|L|S_hat(t0=1.06) lower|S_hat(t0=1.085) upper|Paired sign|
|---|---:|---:|---:|---|
|supported|.00075|5.6723528e-5|-3.189812e-6|yes|
|supported|.0008|5.4770009e-5|+1.96493e-7|inconclusive|
|free|.0009|5.6943213e-5|-7.838065e-6|yes|
|free|.001|5.263264e-5|-1.247339e-6|yes|

All bounds are outward, under inherited frozen linear continuum hypotheses. The longer finite clock can therefore be combined with the short optical reconstruction to certify opposite signs of one curvature scalar on either side of the earlier hinge interval. This does not locate the zero, establish a dynamical phase transition, predict practical detection precision, or extend to comparable optical arm lengths or finite amplitude. No G or dimensional calibration derived.

## Next gate / audit request

Independently rederive radial Fermi curvature and supported/free time kernels (especially moving reflection), check common trace cancellation on the three axes and Jensen concavity against G2771, replay directed bounds. Next investigate a longer optical reconstruction using exact screen/path moments and root-local clock/optical enclosures. Keep the original held-comoving sign unresolved unless separately certified; do not identify coordinate and proper initial length, or resting and comoving velocity. Preserve all prior certified objects.

## Reproduction

Run the four scripts in order from research-notes with existing dependencies (same frozen payloads). G2781 uses the existing J=64 reference and 256 shell; G2782/2783 use exact rational arithmetic on outward rates .398773/.538608 and the G2772 directed norm rows. All four archived logs finish normally.

```
13bda70a5a4211b2168a328d19cac4527c6209b9100212042a02ee5ea2bee7f4  cone2780_fermi_clock.py
6f0eaea7db15374561901e0a22bba503f9fe1c56f0a22d483b7752601b47ada5  cone2781_fermi_sign.py
5aeddb7cf4213cb26103b836bee57b324f919c3a2212b59965e228ce83020e85  cone2782_clock_hinge.py
3d8e5b2001190c93244074954b69a97ba1b45e070e6fc874cf880653e977d2ee  cone2783_weighted_clock.py
7ef7cb354909f5f5846155c95d4d202883e02e0b095a2377a96020386976bf7b  cone2780_fermi_clock_results.txt
9dfbf9b68fc828ea9742a5bf34335921d657ac88029812d64205aa83adf6a239  cone2781_fermi_sign_results.txt
026d62f4f0e61977ca5998cc08c46714558a0a49d536e7e647d0ad51c8384f6b  cone2782_clock_hinge_results.txt
f09013073c3f096dd6ab192837ededfa699c58248e92e6aaa2c9f03740be39f1  cone2783_weighted_clock_results.txt
```
