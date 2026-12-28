# Cone Derivation Ledger v15.2896 — Gravity: planar strong-plane fold, twelve cancellation and exact cyclic tangent defects (G2959–2966)

2026-12-28. Additive continuation from v15.2895 (2780936). Live HEAD checked: external audit still Round826 v15.2890 (c6c46cd) clearing G2932–2938; G2939–2958 await independent audit. New entry is structural/analytical, not another global target cover. Same ideal four-plane static curvature quotient, signed rays, normalized TT amplitudes and weights. All exact claims concern the modeled real or complex linear algebra, not detector strain sensitivity, mechanical coupling, physical radiation, or G.

## G2959 — A regular planar chart near the observed weak mode

G2950 weighted upper witness has k approx (-.982382676,-.186880249,.000225187), close to negative x axis in xy plane; tangent d approx(-.06088547,.31891996,-.94582399). Neither on nor close to the old odd discriminant-12 caustic in the x-centered stereographic coordinates: u~-10.60775,v~.012782,H/C~-.09413, rather than ±sqrt3 or H=0. This diagnostic rules out interpreting the numerical candidate as that specific caustic; not a global classification.

Use r=tan(half-angle from -x in negative y direction), k=((r²-1)/(1+r²),-2r/(1+r²),0), p=(-k_y,k_x,0), q=e_z, orthonormal orientation k×p=q. Let d=t p+q unnormalized, normalized by sqrt(1+t²); finite t covers this tangent chart. Fix local polarization basis E+=pp^T-qq^T, Ex=pq^T+qp^T. Parallel transported tensor derivative along d is E'=-k(Ed)^T-(Ed)k^T, from rotation along the great circle, retaining TT. For diagonal compact matrix use static columns S(k;E) and D_d S=direction + tensor derivative. Multiply derivative block columns by 1/sqrt(1+t²) to obtain actual compact normalized matrix. TT basis used by G2916 differs only by spin-two orthogonal rotation in each column pair, so singular values unchanged.

Exact rational planar 8x4 matrix derived in r,t (rows 0,1 original x plane; 2,3 y; 4,5 z; 6,7 rolled x). Raw H4 rolled even rescaled sqrt2 as before. Output includes all entries and six cyclic 4x4 minor factors. At r=0 both x-plane pairs have zero static and angular derivative rows; near r=0 original and rolled x even static O(r³), angular O(r²), odd static O(r^4), angular O(r³) for bounded t. In particular paired odd static factor (1+k_x)^2=4r^4/(1+r²)^2. This is a genuine chart-independent near-negative-axis suppression (not an arbitrary denominator blow-up). Six cyclic minor numerator Groebner elimination recorded; common gcd is constant2, not a nonconstant saturation. Do not infer global cyclic rank locus from this single chart.

## G2960 — The strong two-plane fold

Take J=rows2:6 (the four y/z-plane rows). With x=k_x, y=k_y, x²+y²=1 and d=t p+q, exact determinant (reduced modulo x²+y²=1):
  det J=2(1+y)^2 x [A(y)t²+12 x y^4 t+B(y)],
where
  A(y)=-3y^5-6y^4+13y^3+y²-7y+5,
  B(y)=18y^6-33y^5+24y^4+7y³-41y²+23y+5.
At r=0 J determinant=-10(1+t²), hence no strong-plane null at the pole itself. On r∈(0,1/4), x<0,y∈(-.5,0), A>0 (lower 5-6(.5)^4-13(.5)^3>0, other terms nonnegative), so nondegenerate quadratic. Discriminant rational numerator factored in capture; exact rational root isolation in (0,1/4) uniquely identifies simple root r_f∈(10589/125793,699364/8308159)=.08417797492706... to .08417797492802..., with negative discriminant at .08 and positive at .09. Thus real t roots emerge at a fold. This is a local planar direction/tangent rank-three fold, not the previous odd caustic.

Use cofactor v_j=(-1)^j det J3[:,others] with J3=rows(2,3,5). Exact J3 v=0 and row4 v=det J. On relevant rectangle r∈[.09,.10],t∈[.2,.5], last component v_3=-2(r-1)^6(r+1)^2 [r²t+r²-4r-t+1]/(1+r²)^5 !=0 since inner >=1-.4-.5>0. Thus J3 rank3, and on determinant-zero branch J rank3, with explicit unique null up to scale. Normalize actual vector as (v_0,v_1,sqrt(1+t²)v_2,sqrt(1+t²)v_3). Four strong rows vanish exactly; weak x-plane rows are the remaining residual.

## G2961 — One-dimensional branch explains the numerical weak valley

Numerically search t roots of exact det J=0 over r∈(r_f,.2). Actual weighted Rayleigh gain along normalized cofactor vector on positive branch: min proposal at r=.09408556457186248 and t=.3416293492746151, gain 9.168377722910263e-5. Relative to G2950 full compact numerical candidate 9.160774480422722e-5 ratio1.000829978 = .0830% higher. Planar full eight-row SVD (not restricted to exact strong null) candidate 9.168000111098842e-5 at (r,t)~(.09408273,.34162685), nearby. Other branch search over same interval diagnostic gain ~.000307488 at fold edge; not a certified global min. Strong rows residual numerically <7e-17; exact vanishing follows algebra. Direction block norm .192144, amplitude block norm .981367. Thus candidate is mostly compensating amplitude change coupled to outgoing direction deflection; same mechanism as full witness. NO claim full global min attained on this branch, no claim off-plane/c<1 exclusions.

## G2962 — Exact algebraic fold witness and energy partition

Take rational r=394623/4194304, positive algebraic root t of strong quadratic in exact interval (63599613/186166570,37041232/108425803) = .341627462975764... . Use arithmetic in Q[t]/det_r to evaluate cofactor vector, exact x residuals and norm, with isolating interval for sign of linear remainders. Assert four strong rows identically zero modulo quadratic, cofactor weighted norm nonzero. With actual squared readout weights, verify exact normalized Rayleigh interval (9.168e-5,9.169e-5). Energy fractions bounded from exact rational linear remainder intervals:
  original x even .0427582863, original x odd .00010275077,
  rolled x even .0585007267, rolled x odd .8986382362.
Thus ~89.86% of surviving squared response is rolled x odd, and ~95.71% rolled plane combined. This is exact algebraic witness on strong fold, not an upper/lower for actual global optimum beyond upper witness. Initial symbolic assertion incorrectly used structural equality after cancel; corrected to exact cancellation of difference. Successful output only.

## G2963 — Literal 12 cancellation factor in both original x rows

For cofactor v as above, exact factored original x-plane rows (even 0 and odd 1) share factor
  Q=(1+r²)(1+t²)-12r=(1+r²)(1+t²+6y).
Specifically row1 v=-16 r³(r-1)^6(r+1)^3 Q/(1+r²)^7,
row0 v=-4 r²(r-1)^6(r+1)^3 (r^5+3r^4-16r³-5r-15) Q/(1+r²)^9.
This is why original x residual is additionally suppressed near branch (besides r-power). A literal 12 appears here by elimination, but NOT the discriminant12 caustic of G2906; no physical relation asserted.

On Q=0, strong det becomes linear in t (after nonzero scalar factors). Forced t=-(r^6-8r^5+r^4+8r³+r²-8r+1)/(2r(r-1)(r+1)(1+r²)). Substituting into Q gives product of two reciprocal sextics/positive denominator:
  f1=r^6-6r^5+r^4+12r³+r²-6r+1,
  f2=r^6-10r^5+9r^4+4r³+9r²-10r+1.
Exact root count proves no intersection Q=0 and strong branch in r∈[.09,.10]. Near cancellation is not exact at observed weak fold. Reduction 2 f1/(1+r²)^3=2-y²+6y-6y³ (discriminant2636, NOT12); 2 f2/(1+r²)^3=2+3y²+10y-6y³. G2966 distinguishes genuine vs vanished-cofactor factor.

## G2964 — Restricted exact lower bracket for the fold branch

On r∈[.09,.10], exact root counts for determinant at t=0,.2,.5 and leading coefficient prove one positive root in [.2,.5] for every r in range. Leading sign positive after stripping harmless scalar; t=0 and .2 negative, .5 positive. Nonzero v_3 from G2960. Remove common nonzero polynomial factor K=2(r-1)^5(r+1)/(1+r²)^6 from v, giving polynomial V. Define polynomial R_i=(1+r²)^4 C_i V for x rows i=0,1,6,7, norm N=V0²+V1²+(1+t²)(V2²+V3²). Exact inequality for normalized strong-branch gain >9e-5 after clearing denominator: F=sum w_i² R_i² - (9e-5)^2 (1+r²)^8 N>0 restricted to det=0.

Map r∈[.09,.10],t∈[.2,.5] affinely to [-1,1]^2. Exact rational/integer Bernstein coefficients (degree det(12,2), F(28,4)), recursively bisect; accept if F strictly positive on entire box; exclude if det strictly one sign. 86 accepted, 2 excluded, 87 splits maxdepth12, zero unresolved. Thus restricted branch inf in (or >= strict by compactness) 9e-5 to <9.169e-5 combining G2962 point; exact, not numerical branch search. It is lower bound on this chosen cofactor Rayleigh gain only, NOT lower bound on the smallest full matrix singular value. The latter can be smaller by relaxing exact strong-plane cancellation, or moving off plane/away from diagonal.

## G2965 — Exact shifted Schur point certificate and amplitude/direction mechanism

At G2950 exact dyadic weak witness, form full weighted Gram G=C^T W² C=[[A,B],[B^T,D]]. A is amplitude block, X=A^-1 B and R=D-B^T A^-1 B the amplitude-eliminated direction Gram; exact output norm²=(a+Xb)^T A(a+Xb)+b^T R b. General lower bound sigma(C_W) >= [1/s²+(1+||X||²)/rho²]^-1/2 if A>=s²I and R>=rho²I, via 2x2 triangular norm (Frobenius upper). Exact local tests s=.047, rho=.000476, ||X||<5.3 give >8.82539e-5. Shifted Schur exact: for lambda, if A-lambda I>0 and D-lambda I-B^T(A-lambda I)^-1 B>0 then G-lambda I>0. At lambda=(9.1607e-5)² both 2x2 positive (positive leading and determinant); at lambda=(9.1609e-5)² second determinant negative. Thus exact point singular bracket (9.1607e-5,9.1609e-5), not global lower. Exact sqrt residual eigen bracket .000476<sigma_min(R^1/2)<.000477. Optimize amplitude exactly for fixed prior witness b via a=-Xb; normalized Rayleigh gain 9.1607903889e-5, amplitude/direction squared fractions .9629748096/.03702519037. The weak mode is quantitatively dominated by compensation in polarization. A few overly optimistic proposed amplitude floors (.1,.05) failed exact PD; correct certified .047 used. This is a negative numerical proposal, not a proof failure or changed model.

## G2966 — Two genuine cyclic-six tangent rank defects, fourth plane lifts both

For sextic f1 and forced t G2963, exact modular arithmetic Q[r]/f1 (denominators invertible): cofactor nonzero components [0,2,3], gcd with f1=1; all six cyclic rows vanish modulo f1, gcd of both rolled residuals with f1=1. Thus at every real root in analyzed range, nonzero compact null vector for three cyclic planes, but at least one rolled row lifts it. Exact isolation/count on 0<r<1 yields precisely two f1 roots r~.1850262673 and .5886724007. Under f2, all cofactor components identically zero modulo f2; cannot infer a null from this reconstruction (spurious cofactor branch, not necessarily absence of other null). Roots there ~.1119688895 and .6590316280. No claim finite-separation global collision. These are diagonal linearized real TT tangent defects: differently from generic independent-quadrature identifiability theorem. Fourth plane's role demonstrated algebraically, not merely numerically.

**Decision:** Near-diagonal weighted weak numerical valley is explained (within .083% in one-dimensional diagnostic plus exact restricted bracket) by strong y/z rank-three fold + near original-x twelve cancellation + suppressed x-axis rows; rolled x mostly lifts this mode. Not a global minimizer proof. Global weighted floor remains G2958 1e-5, no new bandwidth claim. Next: generalize shifted Schur bound to near-diagonal full quaternion chart, use fold residual to stratify and certify outside/inside collar, reduce global conditioning gap without brute force. Compare mechanical/readout calibration only after mathematical inverse; no physical sensitivity inferred. Independent audit requested G2939–2966.

## Reproduction
Python3 SymPy NumPy SciPy, OPENBLAS_NUM_THREADS=1. Run cone2959–2966 in order with prior dependencies G2854, G2858, G2950 chart table regenerated from G2919. Python Fraction exact table hash as v15.2895. Numerical optimizers G2961 and diagnostic norms only; exact scripts verify algebraic identities, root isolations, modular arithmetic and coefficient bounds. Outputs are stdout. SHA256 new files:
59135a6f0e9973181fee5a031ce89eddd0a2f6206160f3ef73bc6e385e886698  cone2959_planar_weak_mode.py
883f770a8ca7afb7244e4ce1f665bcd9f22c3a20bee988f3ede82eec6535a3e3  cone2959_planar_weak_mode_results.txt
f9550d23b7a0bdc2275cbe1a19e4e68c1ed983a20d50069ea56d6af8d64c2008  cone2960_strong_plane_fold.py
704f8564cf031415dd03ae0239992cba329b98fec2ca1a46d2d689f64e3772d0  cone2960_strong_plane_fold_results.txt
de9e97020c99935dbd8af36e96f869db3f2ac0c0b100bc138db73d93aee2e27c  cone2961_fold_branch.py
9b46499ef0ed0e4c6a54d8eb5663010e07ff070da2d754c049aa64e2dc2ca48c  cone2961_fold_branch_results.txt
a0af6f65dd7d81e8df4e1bb2d9737a3042a3c88b156d8760a0b57ea32d873922  cone2962_fold_exact_witness.py
4a41a2aa3600d3eb2d4a700760c529eb7f3399d60b3b1eaaf0df585bbbd4e12b  cone2962_fold_exact_witness_results.txt
82f461ba2ab88566630d577aa5c22a9568bfffa8f9c7b0cee66674c9f64ab987  cone2963_twelve_cancellation.py
d1cfe211c2ff5c3cfb36700eacba0ded20c191d19604f4b0c5e1686561fa5165  cone2963_twelve_cancellation_results.txt
0414d355a7a6a01622fe09eeb7d4209b7d76c1ed093b125c398b78d0545731fe  cone2964_fold_bracket.py
aca649031861b8f1f21180b8c57bb3b31abd09ba1628bfcc2b2513a098894f46  cone2964_fold_bracket_results.txt
ffa9a046c1f83726acb7d2d98449b3e15bac06ee5baf243276e811e37af0885f  cone2965_shifted_schur.py
b6cb34f8df5b8f050dea324123e10806d8abf76de47aa72e0694accce6de0773  cone2965_shifted_schur_results.txt
2ad48f2f0e459fab473a002088bfc19e00332ab8bf4925655c1d8ef7ca3f6340  cone2966_cyclic_exact_defects.py
0cccfff3ef261cfc6a52a71f782eafd204647841852a8b923f783c34c5b71171  cone2966_cyclic_exact_defects_results.txt
