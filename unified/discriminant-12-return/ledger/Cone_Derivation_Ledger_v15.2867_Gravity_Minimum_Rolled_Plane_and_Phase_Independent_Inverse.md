# Cone Derivation Ledger v15.2867 — Gravity: minimum rolled-plane remedy, phase-independent jet inverse and bandwidth (G2893–2898)

2026-12-27. Additive continuation from v15.2822 (2002993); Audit Round 822 v15.2823 (83f295a) independently re-executed all G2879–2892 scripts and confirmed both bandwidth constants exactly, zero discrepancies, with explicit independent-method coverage gap on G2879 row norm. G2893 supplies a different direct TT-frame derivation for audit. Live HEAD at initial check held the audit liveness-only commit b277a43; no new scientific gate since Round 822; precommit liveness ledger advanced version numbering through v15.2866 (467cf36). No previous files modified; fresh independent audit requested.

Scope: same fixed idealized first-order vacuum pp-wave curvature response, signed parabolic rays q=2..7, h=.5,L=5,c=1, same nuisance projection and synchronized complex phasor. k real unit, E complex symmetric transverse tracefree tensor, nonzero, E=A(pp^T−qq^T)+B(pq^T+qp^T) in real transverse frame. All new global results below WITHOUT phase-floor eta (includes linear and elliptical polarizations). Direction unobservable at E=0; fixed known direction amplitude map retains rank. Distinguish formal zero-frequency jet (static data plus first retarded derivative) from actual static data at w=0, and actual nonzero frequency response. No inferred physical Hz, detector noise, G, strain sensitivity, or arbitrary independent waveform spectra. Coherent multi-frequency assertion G2897 still needs common complex tensor after known relative spectral factors.

## Baseline obstruction — not removable by frequency synthesis

G2856 proved exact all-frequency collision for k=e_i, E=e_{i+1}e_{i+1}^T−e_{i+2}e_{i+2}^T versus k'=-e_i,E'=-E in original three cyclic planes. In plane normal to k, nominal plane phase t−k·X=t, E_zX=0, k_z E combination unchanged; in other planes k_z=0 and (EX)_z=0 on planar X, hence zero raw response. Holds unprojected, for all rays and frequencies. No number or distribution of coherent frequencies, moments, or postprocessing of these original three readouts can distinguish those exact states. G2896 numerical replay confirms; linear-polarization local gain from G2892 cannot contradict this global obstruction. This is a negative theorem, not an optimization failure.

## G2893 — Direct TT-frame odd row identity; one complementary roll

Let x=k_x, d=1+x>0, e_x,e_y,e_z fixed axes. Transport e_y,e_z by the minimal proper rotation from e_x to k:
p=e_y−y(k+e_x)/d, q=e_z−z(k+e_x)/d.
Equivalently P=d p=(-yd,d−y²,−yz), Q=d q=(-zd,−yz,d−z²). Exact checks on x²+y²+z²=1 give P,Q transverse, norm²=d², orthogonal, P×Q=d²k. Then from Ek=0,
-d² p^T E q = -d² E_yz+d z E_xy+d y E_xz−yz E_xx = H5(k,E)
(the last equality by explicit G2854 formula). Thus H5=-d² B in this basis. This direct geometric calculation uses no projector covariance contraction and closes the G2879 independent-method proof gap on our side (subject to external audit). Real amplitude row norm d², squared d⁴. At k=-e_x, H5 vanishes directly in TT components.

New fourth plane is original xy plane rolled by +45 degrees around e_x, R=[[1,0,0],[0,1/sqrt2,-1/sqrt2],[0,1/sqrt2,1/sqrt2]], proper. In rotated lab coordinates the transported p',q' equal (p+q)/sqrt2,(-p+q)/sqrt2 in physical space, since rotation about the base axis commutes with transport. Therefore p'^T E q'=-A. Exact symbolic check of H5(R^T k,R^T E R) on both scaled TT basis tensors gives +d² A. Hence two odd channels b_x=-d² B and b_x^r=d² A, with norm²=d⁴ tau, tau=|A|²+|B|². This removes the phase-margin dependency for the paired x axis. Both vanish iff k=-e_x for nonzero E.

Their first odd retarded jet contrasts are j_x=d b_x,j_x^r=d b_x^r by G2879 (same x in both orientations). Let b=(b_x,b_x^r),j=(j_x,j_x^r). If b!=0, d=(b^* j)/(b^* b) exact real, recover x=d−1 and A=b_x^r/d²,B=−b_x/d². If b=0, x=-1 and direction fixed; original static known-direction rank determines E. No ellipticity. One added roll is distinct from arbitrary fourth-plane rotation of G2856; can be built mathematically as proper rotation only, no physical layout claim.

Useful frame transition: between x-transports p,q and y-transports r=e_z−z(k+e_y)/(1+y),s=e_x−x(k+e_y)/(1+y), r=C p+S q,s=−S p+C q,
C=−z(1+x+y)/[(1+x)(1+y)],
S=(x²+xy+x+y²+y)/[(1+x)(1+y)].
Exact checked symbolic inner products and C²+S²=1. Cyclic y→z version has cosine numerator −x(1+y+z), sine numerator y²+yz+y+z²+z=((1+y+z)²−x²)/2. These identities handle degenerate zero odd channels below.

## G2894 — One extra plane suffices for GLOBAL phase-jet inverse (all nonzero complex TT tensors)

Data required: original static six coefficients M=(H4_x,H5_x,H4_y,H5_y,H4_z,H5_z); fourth roll odd static b_x^r; first odd moment j_i=(1+k_i)b_i for all four planes. (The full static+first phase jet contains these, exact extraction as G2879/G2883 from the six q samples; no high polynomial extrapolation outside samples.) Suppose two physical states have equal data. By paired x argument G2893, either both k=-e_x (then known-direction static rank G2858 gives E equal), or they have same x>-1 and the same complex A,B in respective x-transported frames, not both zero. Need exclude k≠l with same x and yz on circle.

Let L(x,y,z) be 6x2 scaled static matrix with columns sym_map(k,P P^T−Q Q^T), sym_map(k,P Q^T+Q P^T), so M=L(A,B)^T/d². Entries polynomials, reduced modulo sphere by monic division in z. Nonzero complex common (A,B) in any 2-column kernel implies all 2x2 minors zero; exact eliminations over QQ valid for complex kernel as well as real.

Case I: both unpaired b_y,b_z nonzero, equality of j/b fixes y,z, no collision.

Case II: at least one unpaired channel nonzero (but not both); its coordinate fixed, other coordinate can only reflect sign by unit sphere (if zero, no distinct state). For z reflection, set N=L(x,y,-z). Rows of L−N and rows 5 of L,N (zero z odd channel; 0-based) annihilate common amplitude. Saturate by z(1+x)≠0 using variable t with 1−t z(1+x)=0. All 2x2 minors plus sphere and saturation relation yield Groebner basis [1] over QQ, grevlex. Analogous y reflection with row 3 and 1−t y(1+x). Both exact exclusions.

Case III: b_y=b_z=0 for both. If x=0, use k=(0,y,z), l=(0,Y,Z), each unit circle. Rows even 0,2,4 of L−N plus odd 3,5 of L and of N annihilate common amplitude. Saturate by nonzero squared chord (positive for distinct real directions) with 1−t[(y−Y)²+(z−Z)²]. Exact Groebner basis [1]. This includes endpoints y=-1 or z=-1.

For x!=0, neither y,z can equal -1. In transported y-frame b_y=0 implies cross amplitude zero, plus amplitude nonzero. b_z=0 then requires sin(2psi)=2 C S=0 for y→z frame rotation (even for complex plus amplitude). G2893 cyclic expression implies either y+z=-1 (C=0), or (1+y+z)²=x² (S=0); hence y+z=-1+a x, a∈{-1,0,1}. Same for l: Y+Z=-1+b x. Compare unordered branch pairs (six combinations). Substitute z=-1+a x−y, Z=-1+b x−Y. If a=b, equal sum and sum squares imply distinct pair must swap, Y=-1+a x−y,Z=y; saturate x(1+x)(2y−(-1+a x)). If a!=b, distinct automatically since x!=0, saturate x(1+x). Reduce 2x2 minors of same seven rows against sphere equations (exact QQ), then add saturation and Groebner over remaining variables. All six bases [1]. The product ideal certifies absence even of complex solutions satisfying saturation, stronger than needed. No approximations or numerical grid.

Thus all nine elimination cases close. Equal data imply equal direction and E. **Global jet injectivity for EVERY nonzero complex TT amplitude**, no phase floor. One extra plane is minimal by count within extensions of original three cyclic model, because no data synthesis from three alone can remove G2856 exact collision. Not asserting arbitrary four orientations work; only this explicit 45° roll, only the defined detector model, and only static-plus-first-phase data at zero.

## G2895 — Everywhere jet immersion; actual four-plane finite-frequency existence theorem

Real amplitude domain tangent at x>-1: paired x jet implies zero data derivative => dx=dA=dB=0 (differentiate j=d b and b not zero). Off poles x!=±1 remaining sphere tangent proportional to (-z,y) in (y,z). In scaled L from G2894, d constant along this tangent. Let D=y ∂_z L−z ∂_y L. Rows D (six) and z L_row3, y L_row5 must annihilate (A,B) for a nonzero tangent: latter from differentiating j_y=(1+y)b_y, j_z=(1+z)b_z with both output derivatives zero. Exact 2x2 minors and sphere with 1−t(1−x²) give Groebner basis [1]. Derivative of sphere-reduced representative along tangent valid because tangent annihilates sphere constraint. Hence only zero direction tangent.

At poles x=±1 use smooth stereographic frame centered there. For +x first-order germs k=(1,2u,2v),p=(-2u,1,0),q=(-2v,0,1); for -x proper diag(-1,-1,1) applied to all. Jacobian of original static high coefficients in (u,v,A,B), rows 2..5 determinant -40(A²+B²) at +x and +40(A²+B²) at -x. Thus real differential rank4 at every nonzero real TT state. For complex amplitude, split real/imag output (jet is real-linear in TT coefficient rows). At least one quadrature nonzero ensures dx etc and its amplitude variation zero; remaining quadrature derivative then only amplitude at fixed direction, injective by G2858. Hence rank6 on full nonzero complex TT bundle.

Let T4_w be actual centered projected four-plane phasor map, and J4_w be scaled odd first-moment contrasts (linear functional of T4_w divided by w for w!=0). Since contrast annihilates T4_0, J4_w extends analytically through w=0; real k,E derivatives converge on local smooth frame charts, jointly analytic in w. Extended F_w=(T4_w,J4_w); F0 contains data of G2894 and is injective and immersive on nonzero complex TT bundle. For nonzero w, equality of T4_w implies F_w equality since J4_w deterministic linear functional of T4_w at same w (no extra physical sample required).

Existence of uniform epsilon>0: if distinct-state equal T4_w occurred for a sequence nonzero w_n→0, rescale both amplitudes by common positive m_n=max Frobenius norms, preserving data equality, to max norm1. Compact bounded TT bundle including zero (closed constraints) gives subsequence limits. Analytic continuity of F_w and static rank G2858 on original three planes exclude either limit being zero (one has norm1; equality of T0 impossible if other zero). F0 equality forces common nonzero limit. In a small local frame coordinate ball about limit, choose six real output directions giving invertible differential of F0 at center. By joint C¹ continuity choose convex ball and small |w| where this projected derivative differs in operator norm from central invertible matrix by <half its min singular value. Integrate derivative along segment: projected F_w pair difference norm lower-bounded by half singular value times coordinate difference. Uniform local injection contradicts convergent distinct equal-output sequence. Therefore **there exists epsilon>0 such that T4_w is globally injective on all nonzero complex TT states for 0<|w|<epsilon**, no phase floor, single nonzero frequency. No quantified epsilon yet. F0 contains jet data, so this proof does not assert T4_0 alone globally injective. Does not bound physical noise; scaled J extraction grows as 1/|w|. Need explicit quantitative lower pair-distance bound for this four-plane geometry to obtain numerical epsilon.

## G2896 — Actual-frequency four-plane survey and exact obstruction replay

For each axis aligned plus case G2856 compute raw transfer at w=0,.002,.03,.1,.4,.8. Three-plane raw defect exactly zero in all 18 numerical cases (analytic reason above). Added 45° plane projected defect norm (normalization /2 for four planes):
| w | x antipodal | y antipodal | z antipodal |
|---:|---:|---:|---:|
|0|.3150658|.1575329|.1575329|
|.1|.3129294|.1651198|.1651198|
|.4|.2823988|.2689599|.2689599|
|.8|.2018448|.5386865|.5386865|
These are specific known pairs, not all antipodal states. At w=0 the fourth static mismatch nonzero follows G2893; analytic phase makes exact equality of these fixed nonidentical pairs possible at most at isolated frequencies (if any), not excluded for all w.

306 directions (300 Fibonacci+axes), eight amplitude states per eta=0,.05,.25,.5 (duplicate helicities at eta=0), test same six frequencies. Vectorized quadrature for added roll via local rotation; independent scalar G2848 check at one direction each frequency <1e-12. Compare full three and four stacks normalized /sqrt(number planes). Direction finite differences 1e-5 along transported transverse tangent frames, project complex angular derivative off arbitrary complex amplitude changes. Pair ratio smallest directional residual after arbitrary complex amplitude fit at any other sampled direction, divided by true response norm and chord. Subtraction-based principal residual near zero has numerical floor; exact obstruction independent. For eta=0:
| w | 4-plane min local relative angular gain | 4-plane min sample pair residual/chord | 3-plane sample pair |
|---:|---:|---:|---:|
|0|.0730287|.0611783|0|
|.002|.0730774|.0611877|0|
|.03|.0837158|.0639402|0|
|.1|.1166905|.1263239|0|
|.4|.1716109|.1462259|0|
|.8|.0981948|.0664961|0|
No sampled four-plane collisions, but no all-frequency continuum theorem. Additional plane normalization sometimes reduces known-direction minimum sample gain vs original three, so no claim more planes always improve every normalized metric. Static alone still not globally certified. These ideal noiseless model outputs not physical precision.

## G2897 — Explicit phase-independent quantitative alternative with six planes

Pair each cyclic axis with its own 45° roll from G2893: base three group, rolled three group. Each group normalized /sqrt3 (concatenate without further normalization, preserve original three data convention). For each i norm of two-component b_i(0)=(−(1+k_i)² B_i,(1+k_i)² A_i) equals (1+k_i)² ||E||_F/sqrt2; EVERY nonzero amplitude, no eta. j_i=(1+k_i)b_i. Repeat G2884 good-coordinate comparison with vectors per coordinate rather than scalars, choosing endpoint k_i or l_i>=-5/7. At most one bad coordinate; d_chord<=sqrt2 norm(delta good). For comparable amplitude branch both >=m/16, each selected pair norm > (8/147)||E||; if bias <[(8/147)-1/19]||E||, selected finite-frequency pair norm > m/304. Coordinate product difference norm yields md_chord <=456(||delta J||+2||delta B||+||delta R||) with no 1/eta. For original group full transfer static transport and amplitude disparity use same G2884 constants since original data retained, epsilon joint norm bounds each group. Dual B<=11, J<=66/|w| remains for concatenated two groups by block diagonal norm. Each group separately has G2883 Lipschitz bounds since any rotated plane inherits same coordinate/integration bounds; concatenation uses factor sqrt2<3/2 on E,k derivative and remainder constants. In particular B error <=1.5(80.634|w|+85536 w²)||E|| and R pair <=1.5[|w|(88.366 e+274.132 md)+w²(1368576 e+5588352 md)]. Exact arithmetic at |w|=25/1e9: static transport e<=43 epsilon+293 md, disparity epsilon>.0012 m, pair norm margin, contraction K=456*1.5[|w|(293*88.366+274.132)+w²(293*1368576+5588352)]<=.447601640429<.5. Thus phase-independent global injectivity for six planes at 0<|w|<=2.5e-8 (not static alone). Conservative sufficient interval, not minimum-plane result.

Coherent joint version G2887–2888: all frequencies share common E after known relative spectral normalization. Static transport uses original group synthesis T*, Q=I W^p; e<=43 S epsilon+293 md. Selected pair B* margin if (3/2)Q Be<8/147−1/19. R* bias bound (3/2)Q(Re e+Rk md), so K=456*(3/2)Q(293 Re+Rk)<.5, no phase margin. Same dual factors for two group stacks, amplitude disparity proof. Check rational W on nonoptimal grid with 95% last accepted; monotonic constants for smaller positive W. Examples:
| p | equally spaced W upper | octave W upper |
|---:|---:|---:|
|2|1.801e-6|1.801e-6|
|3|.000156846|.000190004|
|4|.001574078|.00246316|
|6|.017540909|.0493532|
|8|.063281972|.331547467|
p=8 octave W=331547467/1e9, K<=.329238300, lowest W/128=.002590214586. Six-plane budget differs from four-plane and previous three-plane, this is not a performance comparison. No arbitrary unknown waveform or noise margin; derivative extrapolation and divided contrasts amplify noise. Four-plane minimal geometry remains analytically preferable by count, with quantitative band still open.

## G2898 — Adversarial four-plane STATIC-only probe (not a certificate)

Question whether phase jet is even necessary for static inverse on this explicit roll. Compress all four static plane blocks as G2859, weighted real 8x2 matrix, normalization /sqrt4. For candidate distinct directions compute min singular of (I-Q_l Q_l^T)Q_k from QR bases (sine of smallest principal angle), divide by chord. Allows arbitrary nonzero real/complex amplitudes in either plane, not just 8 sampled polarizations. A zero ratio at distinct directions would be a static collision. 306-direction sampled min ratio .042175138. Refine 20 sampled low-pair starts and 60 random paired starts (Nelder-Mead max500 iterations, no bound on angular wrapping, exclude chord<1e-7 to avoid divisions by zero). Smallest reported ratio .0034276007 at chord .000610352 (iteration cap, near-diagonal; not converged). Multiple far-distinct optimizations converge to ratio .0121583680 at chord 1.85586637, one representative theta,phi=(.56775458,-2.79710636) versus (2.31052622,1.51771106). No zero found, but solver minima and finite sampling not interval global proof. Do not infer certified static injection or explicit frequency window from this test. Near-diagonal weak patch significantly below coarse samples; motivates treating near-diagonal angular Gram and far-pair separation separately.

## Decision / next gates

Original three-plane exact all-frequency aligned-linear antipodal obstruction is irreversible by coherent synthesis. A fourth rolled plane is sufficient and minimal by count for *formal phase-jet* global inverse, and analytic continuation + everywhere immersion prove a uniform nonzero actual single-frequency neighborhood with no polarization phase restriction. Explicit conservative bound now available for six-plane alternative; for four-plane minimum geometry, epsilon not quantified. Next: certify four-plane joint/jet pair distance (near-diagonal angular Jacobian and far-pair interval bounds) or establish four-plane static-only inverse if possible, then explicit nonzero-frequency band; test rolled orientation perturbations and nuisance stability. No physical detector calibration, unmodeled flexure, arbitrary spectral normalization or experimental performance claim. Audit requested G2893–2898.

## Reproduction artifacts

Python, NumPy, SciPy, SymPy (exact QQ Groebner calculations); OPENBLAS_NUM_THREADS=1. Six new scripts and six output captures; dependencies G2854, G2848, G2843, G2875, G2887, G2890 and transitive dependencies. SHA-256:
9bb615d6d89784ae42254c9a728f2e45f772e07ea7fba6fbaa750acc5fdaa054  cone2893_rolled_odd.py
8eb5c136788d2f46f3429091a5b7200c5ef08957347e1ea14982fef49ef48631  cone2893_rolled_odd_results.txt
91015e136cfd1176477be1c795e72481a2c77427bdf38866bfc2217784273d47  cone2894_four_plane_global_jet.py
abb3c2a5e34c274606c381dd919960ad1724bc489f6b12b6c048da5f353ca0e5  cone2894_four_plane_global_jet_results.txt
73b1cde30fa6454d15c5630c62f48b7a7a685296b1d5f5de74d8c81f8d1ada44  cone2895_four_plane_jet_immersion.py
9749244a7496558a06166f023482bb8d12f9ed76eed860fccaca98d7f3d8fda4  cone2895_four_plane_jet_immersion_results.txt
a91beaf1f13e438393da6c5a7c8306e21c797a7a1f276dde42c535329cf869ef  cone2896_four_plane_survey.py
bd8d9d95a4435843a72ea062f8a8ba5f143dc9949d77310684fb9417e95272ef  cone2896_four_plane_survey_results.txt
05352323b9f3394efdefa0acbcb7855b9a3829af67e3d4b745c1336d156f2381  cone2897_six_plane_band.py
a817d4a89d4946a38a9c3b8e21bc8a3d225213af9d85bf3cd891b713d7aa97aa  cone2897_six_plane_band_results.txt
5e0bde39867853fb1e226aac822ba677b34b222bc2054161d83670fd275c36f0  cone2898_static_four_adversarial.py
3d804404bea6bc5d9f533945aef54319ab025bc7196d52263723cc3c1cada4ac  cone2898_static_four_adversarial_results.txt
