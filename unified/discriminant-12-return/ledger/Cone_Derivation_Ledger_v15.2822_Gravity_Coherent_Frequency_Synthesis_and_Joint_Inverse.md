# Cone Derivation Ledger v15.2822 — Gravity: coherent frequency synthesis, joint inverse and noise tradeoff (G2886–2892)

2026-12-25. Additive continuation from v15.2821 (195f208). Live HEAD at drafting unchanged; G2879–2885 independent audit still pending. These gates inherit that dependency and require independent audit.

**Scope and essential NEW assumption:** same three cyclic ideal parabolic planes and fixed synchronized complex phasor readout of first-order vacuum pp-wave curvature, h=.5,L=5,c=1. At the chosen positive normalized frequencies, k is common AND the complex TT tensor E is common after division by known nonzero complex spectral factors (including phase reference), if any. This is a coherent controlled-input or specified spectral-shape model, NOT the general inverse problem with arbitrary unknown independent Fourier amplitudes per frequency. No negative-frequency conjugation trick: all nodes are strictly positive. A common real transverse basis for k at all frequencies; phase floor eta=|Im(conj(A)B)|/(|A|²+|B|²) in (0,1/2] for global certificates. Numerical tests also include eta=0 but no corresponding theorem. No physical Hz, G, strain, detector noise model or apparatus performance inferred. Frequency halfwidths below refer to a joint vector, not injectivity at each frequency alone.

## G2886 — Exact positive-frequency bias cancellation

Let T(w) be centered, whitened projected full transfer G2876, and B(w),J(w) the three-component centered odd contrasts G2883:
B=12 L_(2,2)o, J=96 i/w L_(3,3)o.
Both extend analytically at zero because the unscaled J contrast annihilates T(0). B(0)=H5, J(0)=diag(1+k_i) B(0). Use p positive frequencies w_j=j w, j=1..p, common E. Lagrange evaluation at zero has exact coefficients a_j=(-1)^(j-1) binom(p,j). Then sum a=1, sum a_j j^n=0 for 1<=n<p, sum a_j j^p=(-1)^(p-1)p!. Apply same linear combination to any analytic vector T,B,J. Leading finite-frequency bias is order w^p, not just numerical observation. Example p=2: 2 f(w)-f(2w); p=3: 3 f(w)-3 f(2w)+f(3w).

For deterministic joint readout error epsilon=||(delta T(w_j))_j||_2 with no assumptions on correlations, define S=(sum a_j²)^.5, Sj=(sum a_j²/j²)^.5. T synth dual <=S; B synth <=11 S; J synth <=66 Sj/|w|. Implementation uses exact rational outward sqrt to .001. p=2 S<=2.237,Sj<=2.062; p=8 S<=113.442,Sj<=32.608. Higher-order cancellation therefore has a cost. For independent equal-variance whitened noise, these are corresponding amplitude factors, not improvements in sensitivity; fixed total signal energy or relative-normalization error would change the noise comparison. No assumption that experimental noise is white.

## G2887 — Uniform interpolation remainder via derivative bounds

General distinct positive nodes w_j = W r_j, 0<r_j<=1, max r=1. Lagrange a_j=prod_{l!=j}(-r_l)/(r_j-r_l). For complex vector-valued C^p f on [0,W], exact interpolation identity
f(0)-sum a_j f(W r_j) = prod_j(-W r_j) f[0,Wr_1,...,Wr_p].
Divided difference of order p is integral of f^(p) over the standard p-simplex evaluated at convex combinations of its arguments (iterated FTC); simplex volume 1/p!, so norm bounded by Q sup ||f^(p)||, Q=W^p prod r_j/p!. Apply to a difference of two physical states, not just separately to outputs. For equally spaced j w, Q=w^p. This improves over triangle bounding each Taylor remainder separately. No unproved real scalar mean-value claim for complex vectors.

G2873/G2876 centered unintegrated response (alpha+w beta) exp(-i w u), |u|<=6, |delta u|<=6d, |alpha|<=48||E||, |beta|<=72||E||, direction differences fixed E bounded 60||E||d,144||E||d. Integration/whitening/projection factor <=6. Fix max frequency W>=0; A=48+72W, Ak=60+144W, B=72, Bk=144. Exact p>=1 derivative coefficients for full T (E variation e, direction variation md):
Te(p,W)=6 [A 6^p+p B 6^(p-1)],
Tk(p,W)=6 [Ak 6^p+A p 6^p+p Bk 6^(p-1)+p(p-1)B 6^(p-1)+6 W (Te/6)].
Derive by product rule f^(p)=[(alpha+w beta)(-iu)^p+p beta(-iu)^(p-1)]exp(-iwu); telescoping powers and phase |delta exp|<=6W d. For fixed direction E bound is Te||E||. With pair e=||E-F||, d=||k-l||, m=max(||E||,||F||) use Te e+Tk md. All rational coefficients nonnegative increasing in W.

For B dual norm<=11, Be=11Te(p,W), Bk=11Tk(p,W). For J remove apparent singularity exactly: if D_J is i times the real contrast dual (norm<=66), J(w)=D_J integral_0^1 T'(s w) ds; derivative p is integral s^p T^(p+1). Thus Je=66Te(p+1,W)/(p+1), Jk=66Tk(p+1,W)/(p+1). Define R(w)=J(w)-diag(1+k_i)B(w), R(0)=0. R derivative pair bounds Re=Je+2Be, Rk=Jk+2Bk+Be, since diag norm<=2 and direction difference <=d. Hence synthesized R* pair discarded bias <=Q(Re e+Rk md); synthesized B* error <=Q Be||E||; full transfer synthesized error pair <=Q(Te e+Tk md). Check p=2,W=0 derivative bounds /2 against all six G2883 Taylor remainder constants exactly. This is valid for all real positive frequencies in the interval, not limited to formal Taylor polynomials.

## G2888 — Global injectivity of coherent joint data, p=2..8

General notation: T*,B*,J*,R* are extrapolants, S=(sum a²)^.5, S_J=(sum (a_j/r_j)²)^.5. epsilon=joint unweighted-across-frequency Euclidean norm of differences of centered full whitened transfer. Then ||delta T*||<=S epsilon, ||delta B*||<=11 S epsilon, ||delta J*||<=66 S_J epsilon/W. (For equally spaced r_j=j/p, S_J=p Sj.) From G2874/G2884 static tensor transport e<=42 eps0+289 md with eps0<=S epsilon+Q(Te e+Tk md):
e <= [42 S epsilon+(289+42 Q Tk)md]/(1-42 Q Te).
Impose exact checks 42/(1-42QTe)<43, (289+42QTk)/(1-42QTe)<293. Thus e<=43 S epsilon+293 md. Fixed-state synthesized norm between (.024-QTe)||E|| and (.36+QTe)||E||. If smaller norm < m/16 (including zero), pair difference of synth > .0012 m if .024-QTe-(.36+QTe)/16>.0012. Then md<=1667 S epsilon.

Comparable branch use G2884 good coordinates k_i or l_i>=-5/7, at most one missing; d<=sqrt2||delta good||. Each selected |B0_i|>(8/147)eta ||E||. If Q Be <=eta [(8/147)-1/19] with strict inequality, then selected |B*_i|>eta m/304. Using J*=diag(1+k_i)B*+R*, pair difference gives md<=456/eta (||delta J*||+2||delta B*||+||delta R*||). Substitute:
(1-K)md <= C epsilon,
K=(456/eta)Q(293 Re+Rk),
C=(456/eta)[66 S_J/W+22 S+43 S Q Re].
If K<1/2 then md<=2C epsilon, same tensor-transport bound. Equal data implies same k,E (nonzero states); zero isolated in amplitude gain. No claim of stable direction for vanishing amplitude. At W=0 use static theorem, not extrapolation. This proof controls joint inverse without requiring that any individual node lies inside G2884 single-frequency band.

For equally spaced frequencies j w, Q=w^p. Search rational nonoptimal base coefficient c on 1e-9 grid, retain floor of 95% of last accepted. For all w<=c eta^(1/p), eta<=1/2, use W<=p c for derivative constants, Q<=c^p eta<=c^p/2; contraction K<=456 c^p (293 Re+Rk). Check all inequalities using exact Fraction arithmetic. Example circular eta=.5:
| p | c (base) | base w max | highest W max | K upper |
|---:|---:|---:|---:|---:|
|2|551/500000000|7.7923e-7|1.5585e-6|.450305|
|3|59847/1e9|4.7501e-5|.000142502|.428663|
|4|435487/1e9|.000366200|.001464798|.407225|
|5|356053/250000000|.001239849|.006199243|.386798|
|6|48867/15625000|.002786275|.016717650|.367337|
|7|5474261/1e9|.004958168|.034707174|.348800|
|8|4159887/500000000|.007629266|.061034131|.331153|
At p=8 even the *lowest* node is >380000 times G2884 single-frequency circular halfwidth 2e-8, but this is a DIFFERENT inverse problem (joint data and common tensor); do not describe as same single-frequency improvement. Joint certificate validates all scales at fixed node ratios up to indicated bound, not arbitrary node selections in interval. No order-optimality claim. Pair inverse coefficient C extremely conservative, grows as 1/W at small W and with noise factors.

## G2889 — Noiseless and controlled noise comparison

306 directions (300 Fibonacci+axes), eight amplitude states per phase floor .05,.25,.5. Same unit complex amplitude at all frequencies. Fixed highest W=.002,.01,.03,.061,.1,.2,.4; p=1,2,3,4,6,8 equally spaced. Evaluate actual vectorized G2848 quadrature, use G2885 odd dual. Compute ||J*-(1+k)B*||/||B*||; oracle diagnostic ratio error |Re(J*/B*)-1-k_i| on true k_i>=-5/7 (not a deployable selection). At eta=.25, W=.1:
| p | median abs coordinate error noiseless | 95% coordinate error noiseless | 95% error sigma=1e-6 |
|---:|---:|---:|---:|
|1|.0426821|.173498|.173143|
|2|.00899303|.0412022|.0458364|
|3|.000280242|.00182247|.0483693|
|4|.0000372996|.000137013|.102413|
|6|5.1104e-8|1.5492e-7|.358279|
|8|4.4406e-11|1.6089e-10|1.30492|
At W=.4 p=1,4,6,8, median noiseless errors .317048,.00650469,.000123403,1.28345e-6; 95% error under sigma=1e-6: 1.09388,.037383,.087929,.316133. At tiny W high-order floating cancellation may reach numerical floor; do not infer additional digits. Synthetic independent circular complex Gaussian RMS sigma per full projected whitened readout per frequency, seed 2889, eta .25 all states; sigma=1e-8,1e-6,1e-4. Compute both B,J noise from same readout (their correlation preserved); common phase rotation preserves circular law. Same amplitude per frequency (not fixed total energy), no physical noise estimate. At higher order bias decreases but noise rises steeply; at W=.1 sigma=1e-6 95th percentile favors p=2 or 3 over p=8. At W=.4 sigma=1e-6 p=4 best among tested 95% ratios. Raw extrapolated ratios are not robust universal estimators. Full tables retained.

## G2890 — Geometric frequency design

Use exact rational nodes r_j=rho^(p-j) j=1..p, or equally spaced. General Lagrange weights and moment identities checked exactly; Q=I W^p, I=prod r_j/p!. General proof G2888, now W<=c eta^(1/p); use derivative bound at W=c, Q<=I c^p eta<=I c^p/2. Search c on rational grid, retain 95% as G2888. p=3,4,6,8, rho in {.8,.75,2/3,.6,.5}, plus equally spaced. Example p=8, eta=.5:
| design | certified W | S upper | S_J upper | 66 S_J/W edge |
|---|---:|---:|---:|---:|
| equal | .06103414 | 113.442 | 260.859 | 282083 |
| rho=2/3 | .11825150 | 33.183 | 377.667 | 210788 |
| rho=3/5 | .17039719 | 13.019 | 325.134 | 125934 |
| rho=1/2 | .31953400 | 4.970 | 492.231 | 101671 |
For rho=1/2, p=8: exact c=348454299/1e9, K<=.329130188; eight positive octave-spaced nodes W/128,W/64,...,W. At eta=.5, highest W<=.319534001..., lowest at edge .00249636, both much above G2884 single-frequency band. Even at fixed W geometric S_J may exceed equal-node S_J, while B gain improves; cannot compare J noise at different W as if frequency held fixed. The table edge comparison uses each design's own certified W. This is a restricted rational family search, not a noise-optimal result. Extrapolation certificate has large deterministic worst-case constants, not the observed noise errors.

## G2891 — Retain full data: compare initializers then variable projection

12 held-out directions uniform in cos(theta),phi, seed 2891; eta=.25, alternate eight helicity/polarization states. Four positive nodes [W/8,W/4,W/2,W] with exact weights [64/21,-8/3,2/3,-1/21]. Test W=.1,.4, synthetic sigma=0,1e-6,1e-4 same readout convention as G2889. All three starts use SAME full coherent nonlinear variable projection: jointly stack raw transfer at all frequencies, solve complex two-amplitude least squares for each direction, optimize two angular parameters by real/imag residual. Initializers: (1) G2870 static rational recovery applied to highest frequency alone; (2) same recovery to centered extrapolated full T*, (3) two largest measured |B*| ratio coordinates, clip and infer missing component with both signs, choose by smallest full fit residual (G2885). No true direction used in seeds. No rescue multistart; finite numerical examples.

Selected max error in degrees, over same 12 states:
| W | sigma | highest static final | coherent static final | coherent marker final |
|---:|---:|---:|---:|---:|
| .1 | 0 | 88.6462 | 1.274e-8 | 1.838e-8 |
| .1 | 1e-6 | 88.6461 | .000275706 | .000275707 |
| .1 | 1e-4 | 88.6346 | .050801 | 106.2056 |
| .4 | 0 | 139.2352 | 2.679e-9 | 4.360e-9 |
| .4 | 1e-6 | 139.2352 | .000204882 | .000204882 |
| .4 | 1e-4 | 139.2308 | .030219 | 95.5961 |

At W=.4 noise-free, max seed errors highest static 111.741°, coherent static .7161°, coherent marker 1.8845°; static coherent fit max residual relative 4.45e-11. At sigma=1e-4 marker starts often very poor, can converge to wrong direction. Coherent static clearly preferable in this example set; not universal guarantee, no physical noise calibration. This example W exceeds p=4 provable coherent joint band: numerical only. Highest frequency alone used only for seed, NOT separate fit to its data; all final fits use identical full stack. Thus distinction is initializer performance rather than model fit superiority from extra data. No claim all 12 independent statistical samples suffice to establish probability.

## G2892 — Coherent amplitude constraint adds angular information

For fixed state and tangent v, each frequency contributes derivative j_i(v) and complex amplitude matrix M_i. After eliminating unknown common complex amplitude variation b, local squared angular response is min_b sum ||j_i(v)-M_i b||². Independently varying amplitudes yields sum min_{b_i} ||j_i(v)-M_i b_i||². Exact first quantity >= second for each real tangent v; hence real 2x2 angular Gram difference PSD. This holds without phase floor when expression well-defined, does not imply injectivity. Derivative direction frame transported consistently across frequencies. Coherent constraint can add genuine information even allowing independent fit at each node in comparator. Equal-scale metric (divide stacked derivative by sqrt(p)) for comparison with a single highest node; no claim statistical performance.

Sample 306 dirs, 8 amplitude states per eta=0,.05,.25,.5, 1e-5 tangent finite differences, G2875 vectorized quadrature; compare common projected QR, independent per-node QR, highest frequency alone. Check PSD numerically >=-1e-11 (exact proof above). Selected minimum real/imag angular singular gain (unit amplitude, equal-scale):
| p,W | eta | common | independent | highest |
|---|---:|---:|---:|---:|
|4,.1|0|.0157957|.0113750|.0125483|
|4,.4|0|.0432590|.0290710|.0242047|
|4,.4|.05|.0429247|.0293756|.0245234|
|4,.4|.25|.0563389|.0431750|.0336927|
|4,.4|.5|.0761560|.0595874|.0456297|
|8,.319|0|.0349056|.0261589|.0204457|
|8,.319|.25|.0522699|.0405588|.0231509|
At p=4 W=.4 eta=0, common/independent median state-local singular ratio 1.1525, max 3.05985. Every sampled linear polarization had positive local gain; this is NOT a rigorous continuum or global linear-polarization result. The original static antipodal ambiguity and lack of eta=0 certificate remain open. Cannot infer singular value lower bound between samples. No physical wave amplitude or SNR guarantee.

## Decision / next gates

Keep the direct moment identity as structural certificate, but for numerical inverse use coherent static extrapolation only for initialization and full raw vector variable projection to avoid dividing by small frequency/odd contrast. Main next questions: (1) quantify spectral tensor mismatch (unknown amplitude changes and phase calibration errors) as adversarial perturbations; (2) test eta=0 global pairs including previously ambiguous axes, derive exact/no-collision certificate if possible, record negative results; (3) use exact joint Gram/derivative intervals rather than highly conservative extrapolation for certified noise gain. No experimental calibration, arbitrary-waveform claim, or independent audit yet. G2879–2885 and these gates pending.

## Reproduction artifacts

Python, NumPy, SciPy, SymPy, OPENBLAS_NUM_THREADS=1. Seven scripts, seven output captures, prior dependencies G2883, G2885, G2875, G2870, G2867, G2848, G2843, etc. SHA-256:
6ab7ff3d8b4b7b0d8fe4501c39c1e35cbddbd9e51886f5f73204b8a2a381abc5  cone2886_coherent_extrapolation.py
923c173ce64424dddb9334ea62d64102a6de421ed55abf41aae46ec1d939d27d  cone2886_coherent_extrapolation_results.txt
64dd56d2937be2282081cba75c612c1df779d0636ff5038d2d7262dc21afcf7e  cone2887_coherent_derivative.py
a9a32c6a85bc00d9559cdcf22343f1bb257188e1a1592e5a579ff24727106240  cone2887_coherent_derivative_results.txt
16b240cf3d53c12a067c18e03447bbfee9ac614c0ef4166d3d49bd3b617d4e97  cone2888_coherent_band.py
76dad7c78686e57275ec6b8d7cb4a444b6e31339ad7749bfb76254cb0c9a878e  cone2888_coherent_band_results.txt
608aaa119c600f47fbe88fba5f8f6144fdbcd2343147e0a6afe33dc313a963ef  cone2889_coherent_survey.py
415d0b39de34ca6d5df453045694e1b023fe9aa5196808168c5dfa02ea8acea9  cone2889_coherent_survey_results.txt
885043e6f8183158674549cb728ce26ae2fd00429140e133556ca94ef17346be  cone2890_frequency_design.py
566869500c30db671a6cff584a6f022d25fe8933e23acd3a066b69c5a8330eac  cone2890_frequency_design_results.txt
004b6f8d2e57a98d000c7fc6bb140fb0ac28ab036aad6152e13d4c688060c29e  cone2891_coherent_fit.py
4a2000a72adb6d15a0cb3116f1e75de0bf9e97d1d64c84212cc7e734e74b54ea  cone2891_coherent_fit_results.txt
fcd9e7e61c408343306f4e300e2e94bc054855c997e1c1829d03400d4f753cdf  cone2892_coherent_angular_gain.py
db11b91ca663eba2b895d25347a12dde0f89bebb66bc7e1e21a142e786e7d44e  cone2892_coherent_angular_gain_results.txt
