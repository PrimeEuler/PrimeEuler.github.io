# Cone Derivation Ledger v15.2957 — Gravity: extended determinant remainder, hat-interpolation PSD, and localized matrix-tail collars (G3059–3066)

2026-12-30. Continuation from v15.2953 (R835 independently replayed G3047–3053), with the technique suggested by Sandbox sweep v15.2955 and Gravity disposition v15.2956. Same exact G3037 full-frequency slab, G3038 serialization, frozen T, normalized full-retarded compact-secants, exact moving branch eigenvalues, and canonical chart convention. At start latest live HEAD v15.2956; no new R406/shear audit or G3041-SB broad-exterior result yet. No protected lane changed.

## G3059 — distinguish truncated entry polynomials from analytic remainders

G3050's original degree-six Gram/determinant models had determinant coefficient-l1 remainder caps (for degrees >=7) 6.07141313402121e-10 aligned, 2.968964520546587e-10 separated. Direct products with truncation at every step lose cancellations among the high degrees of the retained entry polynomials.

Write H=P+E, with known degree<=6 polynomials P and coefficient-norm tails ||E_ij||_1 <= tau_ij, E begins at degree 7. Keep those tails separate while expanding det(P) through degree ten. C++ uses the G3050 outward binary80 polynomial arithmetic on 1001 coefficients, reading exact binary80 hex endpoints of the already-certified P. Each entry has zero artificial remainder in this computation; the resulting determinant polynomial tail beyond degree 10 is bounded by the same nonnegative convolution-tail arithmetic. Diagonal imaginary strips are exact zero. True determinant is real. Low coefficients <=6 of det(P) and det(H) are identical, so intersect the two interval descriptions, preserving exact root cancellation of constant and tangent-linear terms as in G3052.

For normalized radius r<=1, define d_ij(r)=sum_e(|Re P_ij,e|_up+|Im P_ij,e|_up)r^|e|. Then E_ij has absolute l1 norm at radius r <= tau_ij r^7 (use real+imag tails). For each determinant permutation, telescope the four-factor product difference with one E factor at a time: after factoring r^7, the term with changed factor k is at most tau_k times product_{j<k}(d_j+tau_j r^7) times product_{j>k}d_j. Sum all permutations and all k. This rigorous bound does not require independence between exact coefficients; use exact dyadic/rational arithmetic. Add explicit absolute bounds for degrees 7..10 of det(P), weighted by r^(degree-7), plus the >10 tail weighted by r^4. Minimum with the old cap is valid. Output normalized coefficient bound tau(r) implies |remainder|<=tau(r)||u||_inf^7 for ||u||_inf<=r (same proof also works at any smaller local radius using the bound at r).

At r=1:
| Branch | Old | New | Tightening |
| aligned | 6.07141313402121e-10 | 6.120101301295748e-12 | 99.20445x |
| separated | 2.968964520546587e-10 | 3.329910758628161e-12 | 89.16048x |

New total comprises analytic H contribution 3.671648731164554e-12 and explicit high polynomial contribution 2.448452570131193e-12 aligned; corresponding separated 1.6553568601025375e-12 and 1.6745538985256233e-12. All intermediate radii use radius-dependent norms, not heuristic truncation.

## G3060 — original allocation with improved tail

Apply unchanged G3052 exact curvature allocation at scale R=1/128 with the improved tau(r). Aligned rho=7/8, normal budget fraction 1, residual row bound 0.9268407022343583, moving radius .0068359375 vs .00390625 (75% increase). Separated rho=3/4 still selected under imposed 0.95 threshold; row bound improves .9046852056846949 -> .881686996323718; rho=13/16 has row bound .9800879732579428, fails the chosen .95 buffer. This confirms tail alone does not remove the range/sign cancellation in the normalized matrix.

## G3061 — second scale

Re-execute G3050's degree-six full-retarded analytic model doubling the physical normalization scale R=1/64 instead of 1/128; exact same parametric inputs. This changes only the variable scale, not the physical operator or branch/frequency boxes. Expand retained determinant to degree ten as G3059. All 2310 shared complex low polynomial entries per branch (Gram+det, degrees 0..6) overlap after exact scale factor 2^degree. Integral omitted analytic-tail bounds 1.07186245496e-31 aligned, 6.71370478198e-32 separated. No extrapolation of coefficients beyond validated analytic model.

## G3062 — exact multidimensional hat interpolation for the curvature matrix

This adapts the method idea in v15.1624, not its specific kernel bounds. Same exact G3052 construction: choose dyadic V from numerical midpoint eigensystem of determinant quadratic part; invertibility and inverse-row caps proved by exact Neumann bound. In y=V^-1 u allocate each retained degree>=2 monomial to two available coordinate factors; allocation identity checked coefficient by coefficient. Define normalized symmetric 4x4 polynomial C(y)=Dp Q(y) Dp using positive dyadic diagonal Dp from the curvature scales, degree<=4. For aligned one-sided feasible u_t<=0, the certified negative normal linear coefficient pays for eta u_t² with eta r<=-p1_upper. No positive linear budget added for separated. Exact root constant/tangent cancellations come from G3037/38, not approximate root evaluations.

For a rectangular cell B in y with side lengths h_j, tensor multilinear interpolation L_B C is a convex combination of vertex matrices. The 1D linear interpolation remainder is bounded by h_j²/8 times sup |partial_jj C|, by the standard linear interpolation error formula. Telescoping tensor coordinate interpolation maps (each convex, contraction in sup norm) gives componentwise sum of those bounds. For each entry, differentiate the actual degree<=4 polynomial, range each term on B with exact dyadic-rational arithmetic, and sum absolute row bounds; implemented by collecting coefficient row bounds times the monomial second derivative cap. Thus ||C-L_B C||_2<=||C-L_B C||_inf<=e_B, using symmetry. Prove all sixteen vertex interval matrices C(v)-(e_B+tau(r)r^5 ||Dp V^T V Dp||_inf+mu) I positive definite by exact interval LDL elimination with every pivot strictly positive. Set mu=1/128. Indeed tail of det >= -tau(r) r^5 ||u||², so the stated normalized tail penalty suffices. Vertex convexity and interpolation error then prove a determinant growth lower bound mu/[R²||V Dp||_F²] times ||q-q_*(omega)||², after accounting for the normal-linear budget. Polynomial coefficient intervals simultaneously contain the true polynomial at every frequency; no sampling of omega or use of approximate minimizer values in the proof.

Start from dyadically outward bounds on all y coordinates (inverse row norms times r, rounded upward to 2^-20). Use deterministic binary splits of longest relative side; discard only if interval V y is disjoint from physical domain |u_i|<=r and aligned u_t<=0. Check each remaining cell via vertex interpolation. Accepted and disjoint leaves cover the initial box when stack empties; any depth/budget failure returns no certificate. A separate uniform lower bound on the 3x3 Hermitian corner B remains positive; determinant and Schur positivity are equivalent there. The initial R=1/128 box succeeds without subdivision for both branches, with interpolation margins .18056323992620574 aligned / .4032870505048776 separated and tail penalties .09032929718498203 / .00896224532929659. Sixteen vertices per branch. A finite-vertex check with no remainder bound would NOT qualify.

## G3063–3064 — wide-scale adaptive tests and exact canonical rebase

On R=1/64:
- aligned rho=5/8 passes (73 cells processed, 35 accepted, 2 disjoint leaves, depth 9, 191 unique vertices). rho=1,7/8,3/4 failed capped tests, not counterexamples.
- separated rho=7/8 passes (69 cells, 34 accepted, 1 disjoint leaf, depth 8, 159 vertices); rho=1 exhausted cap 500.
- G3064 exactly rebases collars using G3051 with wide scale, including parametric root offset and chart transform. Canonical halfwidths .009765618804359832 and .011030173515328723. No exterior volume counted from these collars.

## G3065 — localized tail as a matrix, not an isotropic row penalty

Upgrade the hat proof by preserving full PSD matrix Dp V^T V Dp in the tail term. For each y cell B, form interval U=V B (exact dyadic). Discard if outside physical domain; otherwise take r_B=max coordinate sup of U intersected with allowed u domain. This is an upper bound for ||u||_inf of every feasible y in B; r_B<=r. Use fixed global tau(r) from the valid coefficient tail, but remainder at this cell satisfies >= -tau(r) r_B^5 ||u||². Subtract the *matrix interval* T_B=tau(r) r_B^5 Dp V^T V Dp from each vertex, along with (e_B+mu)I. With fixed T_B across the entire cell, convex interpolation and unchanged error bound prove C(y)-T_B >= mu I. The norm of T_B is printed only as the previous global reference. This avoids spending a worst-direction tail penalty equally in all directions. It also avoids paying the outside radius for cells closer to the root.

Results:
- aligned rho=3/4 and 11/16 fail limited depth/cell search (negative controls), rho=5/8 passes in only 7 processed cells, 4 accepted, no disjoint leaves, 36 vertices, depth 2, interpolation cap .11077591879640415 (vs 73 cells G3063).
- separated rho=1 passes full widened box, 63 cells, 32 accepted, no disjoint leaves, 135 vertices, depth 5, interpolation cap .1217474953511871. This is the whole model domain in physical u, not the whole reserve box.

## G3066 — final canonical collar and eigenvalue growth

Repeat exact G3051 rebase for G3065. Freeze actual root boxes, subtract worst displacement from moving radius; aligned canonical same chart and one-sided t. Separated exact chart involution (-y/z,x/z,-1/z,t), dyadic inclusion bisection and containment of all root positions. Corner B lower and upper retained, Schur growth derived from determinant and B, then normalized Gram eigenvalue growth using exact frozen T as in G3051.

| Branch | Previous G3052/3053 canonical | New moving | New fixed canonical | Gain vs previous | Growth lower (homogeneous) |
| aligned | .003906243804359832 | .009765625 | .009765618804359832 | ~2.5000x | 14909413151184612244899273481420362100 / 2^160 (~1.02014e-11) |
| separated | .0047597453985329 | .015625 | .012584412056007615 | ~2.6439x | 54229797997688572255228476869453605418 / 2^160 (~3.71055e-11) |

B lower .8315267627436551/.7872869812967308. Relative to G3046 canonical radii, gains 639.99959x/412.36601x. These conservative new growth constants are weaker than older ones; use stronger certificates where applicable. The 0.03 reserve boxes still have open annuli. No disjoint inclusion/exterior accounting performed: global accepted remains exactly 103575781954673/1125899906842624 = 9.199377433570621%, global open 90.80062256642938%, global crossing OPEN. No G/calibration/physical selector claim.

## Next and audit

This is the first use in the live crossing line of the recovered continuum interpolation strategy with exact PSD and actual determinant tail, with concrete gains. Continue to residual annuli: raise analytic H order (not just determinant order), local domain-centered Gram embeddings, use the localized matrix tail for each annulus; test broad-exterior Sandbox return separately when available. Audit requested on the polynomial/entry-error separation, variable-scale replay, tensor interpolation h²/8 telescoping, symmetry/LDL and local-radius matrix subtraction, exact dyadic chart embedding, and stated limits. No promotion to global uniqueness until broad exterior closure.

## Replay and manifest

Generate original G3050 arrays per v15.2953, retain all dependencies. New big generated tables need not be committed. Reproduce with:
```sh
export OPENBLAS_NUM_THREADS=1
python cone3059_build_det_extension.py
g++ -O3 -std=c++17 -ffp-contract=off -fno-fast-math cone3059_det_extension.cpp -o cone3059_det_extension
for b in aligned separated; do ./cone3059_det_extension < cone3050_${b}_taylor.txt > cone3059_${b}_det.txt; done
python cone3059_det_remainder.py
python cone3060_reduced_tail_allocation.py
sed 's/scale=0x1p-7L/scale=0x1p-6L/' cone3050_full_taylor6.cpp > cone3061_full_taylor6_wide.cpp
g++ -O3 -std=c++17 -ffp-contract=off -fno-fast-math cone3061_full_taylor6_wide.cpp -o cone3061_full_taylor6_wide
for b in aligned separated; do
 ./cone3061_full_taylor6_wide < cone3050_${b}_input.txt > cone3061_${b}_taylor.txt
 ./cone3059_det_extension < cone3061_${b}_taylor.txt > cone3061_${b}_det.txt
done
python cone3062_hat_psd.py
python cone3063_wide_hat_psd.py
python cone3064_growth_rebase.py
python cone3065_localized_hat_psd.py
python cone3066_growth_rebase.py
```
Heuristic frames/concurrent output ordering may vary, all pass tests use outward exact arithmetic. No failed trial promoted.

Generated tables SHA256:
ffaa898314b5cee24f7031a6615741ae7baaed231bdb98800912ad7555c99d50  cone3059_aligned_det.txt
93d401d09ffe0896b224f2ecfb31ffe122deaa0301ae1366de62a2d2c3181fe2  cone3059_separated_det.txt
0b8de23a4499abbdce321f66d12242493b12377cba13e6ee81133675ac1fd23d  cone3061_aligned_taylor.txt
2eb91e5b98836ff60ccb7365b1cf5c91126a3dc72e097af71b95fec995edb83a  cone3061_separated_taylor.txt
3a04ccec12ba086beebe4bb92dd55da395d05192c521e54fae6de43de25cb9d8  cone3061_aligned_det.txt
360766ebcfa1bb3cc6651da6fea8f1b1d7338610344ed176ffed6bc8b52adf12  cone3061_separated_det.txt

Source/output files SHA256:
29192b8ffb2fe791e2791f458ebc57793141b5ee9940349f30bee9f81ab5ff81  cone3059_build_det_extension.py
8e2918890b4d0a23f1687f4ce68d7ff2a3ac846754ee22a4d0867a198dfae039  cone3059_det_extension.cpp
1dc7a704801f008ca4c66752dbe9c37d15abd7e22976a5f6da562437b13b1b3f  cone3059_det_remainder.py
7917458ab05ad58377cf0fe98fa94446135a54ba2c7855802fd5d3eabf19e92b  cone3059_det_remainder_results.txt
2431744e563a0f3a6ebc3ce5e6139365d5256a813e519ca4dba66a929e29ffd4  cone3060_aligned_certificate.json
54da3a47e22decb898d387ae814c13ac14b00b1db6f76799ac297d24a22c0959  cone3060_reduced_tail_allocation.py
bcf9e512e7e1ac1c73d73f20abd52eea689b161afa85322ff136558a9cfa8345  cone3060_reduced_tail_allocation_results.txt
79bf9d4a8c3a23254ab29b3568879924ebfc1f17453ac2adba83f0ab6e61ac23  cone3060_separated_certificate.json
108dcedb9193e0da7c66ae87c9b10f5288b83f4af999bce8f6852761e75b83a8  cone3061_full_taylor6_wide.cpp
c53d2c052eb0797aa736f060e0815bbe421e72d25daab2c30452d714eb27993a  cone3062_aligned_certificate.json
ed1c083d6e33147210f12bf8c0673af7fa70ee10822d990921914b7d1264dbc6  cone3062_hat_psd.py
b69b51e1a7d3206efb920df27daa97c543dff93e86420a3c9eba4d430d7be479  cone3062_hat_psd_results.txt
49da81e96f49c15b4d8113ac55d0c2df29baa813eb244cbd4628b0f3a54760cd  cone3062_separated_certificate.json
0b5f021bf3afe297cd1db9dc500353834651e02bb053e68e9ea03e0134edce8e  cone3063_aligned_certificate.json
2bbd4fcc4d41aa9d6b354379696ef36a5a731ba651f8f1b606b3d31c4c0877b1  cone3063_separated_certificate.json
56c8b6e10a28a201cbbce0b8edd0297ad18a1488d9954828416c5be8d6f0bada  cone3063_wide_hat_psd.py
84db5339b5c03e8f64b45174d7a2d37379792f390424afaf89e7d896e0af9fb1  cone3063_wide_hat_psd_results.txt
54b161f3f386d3513980912488b2eeae7c36dbea84ba53155a712dfdd72d3c06  cone3064_aligned_certificate.json
4cad5bbef58bd798f2dfa99fd00ebf0be11c5e5d72120c4459e4c787c92d30f7  cone3064_growth_rebase.py
9b80676d191c0e4f400382152ea5406dea6536983127bc468320af5b2c7654ef  cone3064_growth_rebase_results.txt
302dd82fb0e3ce485aa72bb85564e89332ee57bfc510d1f76360269d76668ac8  cone3064_separated_certificate.json
b904e48054d99d6dbb91f2efbc1bc78691d037d2ec68857c2a82764b37f96434  cone3065_aligned_certificate.json
86f1e4f2accd4c22c057fb8b1a61da6e8f6df8288fb70ca0d11c11efd0a7e280  cone3065_localized_hat_psd.py
a5c79a4a44aa6224818dade871ca90903b5566b5df18189097c46cac91e6f08e  cone3065_localized_hat_psd_results.txt
e9d0794eb09ea3e8b828ad2066b28c26e1e1671f925a4ad85518dd38f080c25c  cone3065_separated_certificate.json
d959fa75af637481367279a100b74564b4147f7b69529a91cba8698e85e50fda  cone3066_aligned_certificate.json
b4292d3c65f5ead148436ec19dba2e70686ce414dcec83cf0ef8e42056d5a23b  cone3066_growth_rebase.py
80b6a06f75c9d1dc79240444024bd2129e4224285326316dbce185519618a0e7  cone3066_growth_rebase_results.txt
6264d973d93b54d35942d82a91a7dec3b96e362b50ccbb07d7723a941e89b9e6  cone3066_manifest_files.txt
b0e96fafb13921b4b83a34ff725b54fe5ec50917aca606feac0c0acdb38c56a3  cone3066_separated_certificate.json
