# Cone Derivation Ledger v15.2816 — Gravity: two-quadrature direction-plane inverse, global immersion and generic global uniqueness (G2860–2865)

2026-12-25. Additive continuation from v15.2813 (ecb5bd6). External Audit Round 819 v15.2814 (3bf85c9) independently replayed/checked G2847–2859 with zero discrepancies; latest live HEAD at drafting v15.2815 (4ddd29a0, liveness only). New gates require independent audit. All earlier files unchanged.

**Scope:** real unit propagation direction k, static six-coefficient curvature transfer in the three cyclic planes derived and certified in v15.2812/2813; fixed ideal nuisance quotient. Two independent real quadrature vectors may be represented as one complex amplitude for the static transfer. This is not an arbitrary finite-frequency wave transfer, not a literal complex-valued static metric, not a fixed-strain limit, and not a physical detector/noise model. No inferred fundamental coupling. G2865 is a mathematical consequence of the exact certificate and single-fiber proof, not a numerical extrapolation.

## G2860 — Projective invariant of two independent polarization quadratures

For real 6x2 rank-two M(k) (G2858), complex amplitude a=(A,B)^T and response y=M(k)a, let C=[Re a, Im a] and Y=[Re y, Im y]. Then Y=M C. det C=Im(conj(A)B). If det C != 0, Ran Y=Ran M. In particular every 2x2 row minor of Y equals the corresponding minor of M times det C. Define the 15-vector of Plucker coordinates p_ij=M_i1 M_j2-M_j1 M_i2 for i<j. Its projective point [p] specifies the unoriented column plane; p!=0 by G2858. The amplitude determinant cancels in ratios, and a change of polarization basis only multiplies p by a nonzero determinant. This eliminates both amplitudes (four real DOF), leaving a two-real-dimensional direction surface in Gr(2,6). Alternatively use the globally well-defined Euclidean orthoprojector F(k)=M(M^T M)^(-1)M^T. Row weighting by a fixed positive diagonal matrix is an invertible transformation of column planes, so it does not affect exact identifiability or differential rank.

Stereographic rational T=d^4 M from G2858, d=1+u²+v². Its minors are integer polynomials of total degree<=16 and represent d^8 p; common factor d exactly (attempted cancellation of d² fails). Divide by d for subsequent interval analysis, yielding P=d^7 p of total degree<=14. d>0 on real chart. Verify at two rational chart points; all 15 axis-pair comparisons have distinct projective vectors. The independent quadrature requirement is essential: single-line polarization degeneracies from G2856 are not removed by relabeling response as complex.

## G2861 — Exact complete direction fibers at six target points

For target M0, take four independent exact left-annihilator rows L of M0. For real candidate M(k) of rank two, its column space equals that of M0 iff L M(k)=0. In chart choose T=d^4 M, solve eight polynomial equations from L T plus t d-1 (saturation by d, removes nonphysical complex chart poles). Rational exact groebner in grevlex then FGLM lex; every solved ideal is zero-dimensional and the reduced basis is exactly [t-1/d0,u-u0,v-v0]. Thus no other complex solution in chart d!=0, not just no other real solution. Omitted real pole checked separately by rank([M0,Mpole])>2. Targets and exact unique chart coordinates:

| hemisphere chart | u,v | k |
|---|---|---|
| north | 0,0 | (0,0,1) |
| north | 1/3,1/4 | (96,72,119)/169 |
| north | -2/3,1/2 | (-48,36,11)/61 |
| north | 2,-1/2 | (16,-4,-13)/21 |
| north | 1,1 | (2,2,-1)/3 |
| south (proper rotation diag(1,-1,-1)) | 0,0 | (0,0,-1) |

Cyclic symmetry of plane stack maps +/-z complete fibers to +/-x and +/-y; under common cyclic rotation M column spaces are permuted in row pairs (and polarization basis changes invertibly). Consequently every axis and four listed oblique directions are unique among *all* real directions. This alone proves neither generic nor universal uniqueness, but supplies the unique-fiber input for G2865. Complex candidate coordinates are auxiliary, not physically complex directions.

## G2862 — Numerical distance survey, not certification

Use F(k), Euclidean or weighted according to G2859, and distance ||F(k)-F(l)||_F / ||k-l||_2. Sample 12000 deterministic directions with z in [-.98,.98]; query 39 nearest distinct neighbors by projector distance, then refine up to 20 distinct near-neighbor starts and 40 random paired starts by Nelder-Mead (500 max iterations). Numerical minimum observed ratios unweighted .5816202583 (chord 1.68881455), weighted .5693222670 (chord 1.56485567). Nearest-neighbor sample ratios 1.0040463792 and .6483599738, respectively. Centered tangent finite-difference singular gain sample (3000 directions) minima 1.0071301736 and .6502961147. These are diagnostic observations and NOT lower bounds, exhaustive search or proof of no global collisions. In particular the distant-direction optimizers beat the local near-neighbor estimates.

## G2863 — Exact full-sphere immersion certificate

An analytic projective direction map [P] is an immersion iff [P,P_u,P_v] has rank 3 (P nonzero); equality to the Grassmann plane/or projector follows by the standard local Plucker chart (pivot minor nonzero, graph coordinates rational in minors). Unlike G2854 real single-polarization local rank only generically, here certify everywhere for independent quadratures. On two real stereographic disks from G2858 define P=d^7 p as above. Form 45 integer polynomials consisting of 15 P and respective two partial derivatives; degrees <=14 in each variable. Exact tensor Bernstein degree (14,14) on [-1,1]^2: convert u=2t-1,v=2w-1, then coefficients b_ij=sum_{a<=i,b<=j} c_ab binom(i,a)/binom(14,a) binom(j,b)/binom(14,b). Multiply all by common positive L² where L=lcm_{0<=a<=14} binom(14,a). On any box the scaled polynomial values lie between min/max of exact Bernstein coefficients by the convex-combination property. Split with exact de Casteljau midpoint at longest side (as G2858); scaled child coefficients gain common factor 2^14, same for all 45 entries on the child. Interval products/additions/subtractions enclose each 3x3 row minor of [P,P_u,P_v]. Try 16 minors ranked by floating midpoint determinants (heuristic choice only); accept ONLY if exact integer interval excludes zero. Otherwise subdivide. Exclude boxes whose exact min u²+min v²>1. Exact accounting leaves=splits+1.

| chart | accepted | disk-excluded | splits | max depth |
|---|---:|---:|---:|---:|
| north | 1336 | 111 | 1446 | 14 |
| south | 2348 | 180 | 2527 | 15 |

Hence the two-quadrature direction map F:S² -> Gr(2,6) is a real-analytic immersion everywhere (no angular differential null channel). By constant rank/local embedding theorem every direction has a neighborhood on which the direction is uniquely recoverable. Including a full-rank amplitude C, the static direction plus four real amplitude parameters are locally identifiable at every such input (a local direction inverse from the plane, then left inverse of M in a local basis). No numerical uniform tangent singular margin asserted here, although existence of positive uniform minimum for smooth projector derivative follows from compactness of the unit tangent bundle.

## G2864 — Polarization phase conditioning, exact discrete-axis separation and low-frequency leakage

C has singular values squared (tau +/- sqrt(tau²-4 Delta²))/2, where tau=|A|²+|B|² and Delta=Im(conj(A)B). For fixed tau, equal magnitudes and +/-pi/2 phase offset maximize sigma_min(C) at sqrt(tau/2); with aligned/anti-aligned phases sigma_min=0. For real compact weighted static M, G2859 gives sigma_min(Y)>b=(17/500) sigma_min(C) for invertible C. Perturb Y by N, ||N||op<=eps<b. Then sigma_min(Y+N)>b-eps, and for orthonormal range basis Qhat=(Y+N)((Y+N)^T(Y+N))^(-1/2), ||(I-F)Qhat||op<=eps/(b-eps). Equal-rank projector operator distance equals largest principal-angle sine, so ||Fhat-F||op<=eps/(b-eps). Thus phase degeneracy amplifies even small perturbations; no arbitrary polarization-free noise threshold without an amplitude/phase margin.

Exact axis distances via rational W² from G2859: W²-metric projector G=M(M^T W² M)^(-1)M^T W², orthogonal-projector equivalent by similarity W G W^(-1); trace((Gi-Gj)^2)=weighted Euclidean Frobenius distance squared. For all 15 distinct coordinate-axis pairs, smallest squared distance occurs for opposite axes and equals 64/33 (unweighted) and 1896872625615831745414441306232016/964616919391926953902681330033489 (weighted), both >1 (distances 1.39262125,1.40230230). Projector differences rank<=4, so each operator distance >1/2; eps<b/5 ensures true axis unique nearest among six axis candidates by operator distance since perturbation <1/4. This is a discrete-axis guarantee, not a continuous global localization bound.

Actual finite-frequency retarded weighted M_omega in the full projected readout space, compressed by fixed static orthonormal column embedding, differs from M_0 in complex operator norm by <=7020 |omega| (G2859; compression a contraction). Splitting real/imag response difference yields real two-column error with Frobenius norm equal to complex vector norm and hence <=7020 |omega| sqrt(tau). Treat this as additional eps alongside readout errors for approximate static plane inversion. The true complex retarded transfer need not factor as Y=M_0 C exactly for omega!=0. No all-frequency inverse result and no improved bandwidth claim.

## G2865 — Analytic immersion plus singleton fiber implies generic GLOBAL uniqueness

The following argument is independent of any optimizer.

Lemma: let X be connected compact real-analytic manifold without boundary and F:X->R^N a real-analytic immersion. If there is a point x0 with F^{-1}(F(x0))={x0}, then the ambiguous set B={x: some y!=x, F(x)=F(y)} is compact, has measure zero in smooth local coordinates, and is nowhere dense. In particular F is globally one-to-one on the open dense full-measure set X\B, with each point there unique also against candidates in B. This does not require B empty.

Proof:
1. Immersion gives local embedded patches. By compactness, a finite open cover of local injectivity and its Lebesgue number give delta>0 such that coincident distinct x,y are at distance >=delta (any fixed compatible metric). Thus collision pair set K={(x,y): dist(x,y)>=delta, F(x)=F(y)} is compact, as is its first projection B.
2. Let S consist of x possessing a distinct y with F(x)=F(y) and coincident embedded image germs at those points. S is open because the common embedded germ has a neighborhood of matched points with distinct domain preimages. To see closedness, if x_j->x with such y_j, pass to convergent subsequence y_j->y. Separation gives x!=y. Their tangent image spaces agree at each matched pair and hence at the limit. Choose a linear projection onto the common tangent plane at the limit. On small neighborhoods of x and y, the analytic inverse function theorem expresses both images as analytic graphs over the same connected open ball in this projection, centered at F(x)'s projected coordinate. For large j the two graphs agree on a nonempty open neighborhood of projected F(x_j) in this ball, by equality of germs. Real-analytic identity theorem implies they agree on the whole ball. Thus limit pair has equal germs, x in S. S is open and closed in connected X; x0 not in S, so S empty.
3. At each collision pair choose a linear projection to R^dim X invertible on both tangent images: the bad choices for each tangent are proper algebraic determinant-zero sets, so a simultaneous good projection exists. By inverse function theorem both embedded image patches are analytic graphs over the same connected small ball. Since S empty, some component of their graph difference is a nonidentically-zero real-analytic scalar function. Its zero set has measure zero and no interior; e.g. on each local patch decompose by first nonzero derivative order, then apply implicit function theorem to a lower derivative and a countable cover. Hence projected points of the collision pairs in these two sufficiently small patches occupy measure zero in the first patch's coordinates. The compact set K has a finite cover of these patch products; B, its first projection, is contained in a finite union of such null sets. Since B closed and null, it is nowhere dense. QED.

Apply X=S², F(k)=M(k)(M^TM)^(-1)M^T interpreted as 36 real entries. Analytic on all real directions: local real-analytic transverse frames exist, and on overlaps F is invariant under change of basis; denominators positive by G2858. G2863 supplies immersion everywhere. G2861 supplies singleton north fiber. All hypotheses exactly met. Therefore for independent static quadratures, **generic global uniqueness** of propagation direction (open dense set of full spherical measure, unique among ALL real directions) is proved. All directions locally identifiable; known singleton axes and oblique samples lie in the open globally unique set. Exceptional self-intersections may still exist; G2862 cannot exclude them. Full amplitude recovery in a specified local transverse frame follows after direction recovery. Real single-quadrature case retains exact antipodal ambiguities.

## Decision / next gates

This progresses from generic local single-polarization identifiability to everywhere local AND generic global direction recovery using independent quadratures, without a fourth plane in the ideal static model. Need independent audit of exact interval/ideal certificates and the analytic lemma. Next: exclude or classify any residual self-intersection set B with rigorous pairwise/near-diagonal certificates, quantify global and local angle conditioning, then test the genuinely complex finite-frequency inverse rather than equating quadratures with static transfer. Flexure and real physical readout/calibration remain open. No G extraction.

## Reproduction artifacts

Python, NumPy, SciPy, SymPy, OPENBLAS_NUM_THREADS=1. Earlier dependencies G2858, G2854, G2855, G2848, G2843 and their declared dependencies. G2865 proof is given in full above. All five new scripts executed. SHA-256:
34c60eedd2d68c8d4c2c1cd02d34b2cac8abbbdef23f35c3be2c6c90430f471d  cone2860_plucker.py
c76dfcac590a8291e65ae14d524c234aac375e995fedef3e5588ed4e13011623  cone2861_exact_fibers.py
60930047efe9f0c6fd9499c11cd43a91981bf930d1fbb103b64becea554128c6  cone2862_plane_numerics.py
350e98b738d9dace9e010ce5f80ce0ac0d73b6e0b40fb9409c92c644df6bfa13  cone2863_immersion_certificate.py
b77b2515b7a9447bd633f887c19cba65184327d1f329fc3bbeba0c683aebfb63  cone2864_quadrature_condition.py
04078599cdebed36fcf7bddab984c173352d7d959d3def8d2672ee762bf781b5  cone2860_plucker_results.txt
125954d9f2e9f7d5fde2737304216376ef07e87d9c50f07d777cf20487d8a99d  cone2861_exact_fibers_results.txt
d2c00329ed7c6c54f7b56cf372e6c60404933bc3b4d2b9df686da5531b086c07  cone2862_plane_numerics_results.txt
ce2f7425e095982d975290ad268b5d5c134da9af439cc2197e059a991445d986  cone2863_immersion_certificate_results.txt
2d82c905cc4d82430da9842a8dbca0bd9434a665f897c2c6b479e88e28284b5c  cone2864_quadrature_condition_results.txt
