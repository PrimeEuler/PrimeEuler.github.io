# Cone Derivation Ledger v15.2951 — Gravity: residual-factored third derivatives and quantitative full-slab growth (G3042–3046)

2026-12-30. Additive continuation from v15.2949 and Sandbox follow-up G3041-SB (v15.2950, 764b29d). No new substantive external audit beyond R833 at start. Same full retarded compact secant, corrected root G3038, unchanged frequency slab (center 0.00688403902631572, halfwidth 1e-10), exact G3037 branch-value intervals and fixed right metrics. **Scope: local growth/annular exclusion, not a global crossing or physical gravity calibration.** Global exterior accepted fraction remains 103575781954673/1125899906842624 (9.199377433570621%) from G3033/R833, not increased by an unaccounted local proof. G3041-SB explicitly asks Sandbox to address the broad complement using cancellation-preserving subdivision.

## G3042 — factor the Schur Hessian before interval bounding

G3035 encloses the projected operator after applying fixed complex right matrix T, then forms the Gram jet. Export the same 32 x 4 operator jets directly instead. Let A here denote the transformed full projected operator, C its last three columns, K=T* T, H=A* A-lambda K, B=C* C-lambda Kbb. Let v=(1,-B^-1 H_b0), a=A v, b_i=A_i v, C_i=(A_i)_tail, d_i=C* b_i+C_i* a, u_i=B^-1 d_i, r_i=b_i-C u_i. All derivatives at fixed lambda. In particular v_i=(0,-u_i), a_i=r_i. Since C*C=B+lambda Kbb and B u_i=d_i,

    b_i* b_j-d_i* u_j
      = r_i* r_j-a* C_i u_j-u_i* C_j* a-lambda u_i* Kbb u_j.

Taking the real part in the Schur Hessian yields

    S_i = 2 Re(a* b_i)
    z_ij = A_ij v-C_i u_j-C_j u_i
    S_ij/2 = Re(r_i* r_j+a* z_ij-lambda u_i* Kbb u_j).

This groups the large cancellation into residual vectors before taking inner products. Preserve K exactly; no orthogonality approximation. For each fixed lambda interval check B PD by exact leading minors and n=v*K v>0. Build exact point-dyadic geometry directions P from the positive center Hessian (proposal only, full rank verified by exact determinant). Apply their linear combinations to the operator derivative arrays before evaluating the formula, rather than enclosing separately computed Gram Hessian entries and then congruencing. Cross-check the raw coordinate Hessian at each frozen center against independent G3036 Gram Schur formula by entrywise interval overlap.

Tighten A and A_i by intersection with the mean-value enclosures using full-box A_i and A_ij and point-center coefficients. G3042 succeeds for aligned radius 2^-21, separated 2^-18 (64x and 128x G3039 respectively). Earlier larger tests fail, reported in log. Same tail, exact decimal serialization (G3038), and full frequency slab. This is not a broad .03 reserve proof.

## G3043 — third-order operator jets

Extend the scaled (2^-8) multivariate jet to all 56 monomials of degree <=3 in x,y,z,t,omega. Product by exact index convolution; inverse coefficient recurrence from a*inv(a)=1. The coefficient L1 norm remains submultiplicative under truncated multiplication, and the a+b s parity norm has this property with the asserted ||1-c^2||<=1. Existing exponential n>=17 remainder bound therefore encloses third scaled coefficients too. Gauss rule exactness for the integrated segment polynomial unchanged (differentiating in geometry/frequency does not increase degree in segment coordinate).

Export 56 coefficients with factorial rescaling to actual derivatives, compare all 21 lower jets at the frozen centers against G3042 by interval overlap. Intersect second, then first, then zeroth derivatives with center-plus-full-box-derivative mean-value enclosures (each already narrowed derivative remains valid over the full box). Applying only this to the G3042 Hessian gives aligned 2^-20 and separated 2^-18. Third-order transfer centering alone has modest effect; larger tested boxes fail.

## G3044 — center the fully reduced Hessian, not just the transfer

Differentiate the residual factors before range enclosure. With k another coordinate/direction,

    B_j = C_j* C+C* C_j
    u_{i,k} = B^-1(C_k* r_i + C* z_ik + C_ik* a + C_i* r_k)
    r_{i,k} = z_ik-C u_{i,k}
    z_{ij,k} = A_ijk v-C_ij u_k-C_ik u_j-C_jk u_i-C_i u_{j,k}-C_j u_{i,k}.

Consequently

    S_ijk/2 = Re(r_{i,k}* r_j+r_i* r_{j,k}+r_k* z_ij+a* z_{ij,k}
                -lambda (u_{i,k}* Kbb u_j+u_i* Kbb u_{j,k})).

All terms evaluated with rigorous interval arithmetic and actual derivative coefficients. Four fixed congruence directions (including t for aligned) for i,j and five original coordinate directions for k. At each fixed lambda in its full branch-value interval, mean value in the five original coordinates:

    (P H_S(q) P^T)_ij in (P H_S(q0) P^T)_ij + sum_k (P H_{S,k}(Q) P^T)_ij (Q_k-q0_k).

Here P stores basis directions as rows; do not assume orthogonality. Intersect with independent direct factor Hessian enclosure of G3042, using tightened G3043 derivatives. Exact infinity row sum of I-P H_S P^T <1 proves PD over the full convex geometry collar for every frequency and lambda in their intervals. Check both branch boxes lie inside tested collars. Larger tests negative: aligned 2^-12 residual 40.409, 2^-14 residual 4.141; separated 2^-12 residual 7.296.

**Aligned:** full 4x4 Hessian (not just tangent) passes at r=2^-16=1.52587890625e-5; exact row-sum bound 1131923721674805594923201606404634472765749029429/1461501637330902918203684832716283019655932542976 (~0.774494). No need for uniform normal sign across the collar now. At the exact local branch the tangent gradient is zero and S_t<0 by G3037; t<=1 implies its linear Taylor contribution is nonnegative. Full strict convexity implies S>0 at any other feasible geometry in the collar.

**Separated:** full 4x4 Hessian passes at r=2^-14=6.103515625e-5; exact row-sum bound 323645648670590971018637822954506109989095468541/365375409332725729550921208179070754913983135744 (~0.885789). Interior stationary zero and strict convexity imply S>0 at all other geometry points. In both cases H PD by Schur complement and then actual Gram-lambda I PD by invertible congruence. Whole parametric root box enclosed. Exact P, interval congruenced Hessian, boxes, lambda and bound are stored in the two JSON certificates produced by --final replay. No rounding-based eigenvalue acceptance.

Both homogeneous radii are 2048x G3039. This closes the local intermediate annuli up to these radii, but does not reach .03.

## G3045 — independent derivative formula replay

Differentiate the unfactored Gram Schur formula instead, generating H_i, H_ij, H_ijk directly from A by Leibniz subsets. At fixed lambda,

    d_{i,k} = (H_ik v)_tail-(H_i)_bb u_k
    u_{j,k} = B^-1(d_{j,k}-(H_k)_bb u_j)
    S_ijk = v* H_ijk v-2 Re[u_k* (H_ij v)_tail
                            +d_{i,k}* u_j+d_i* u_{j,k}].

At each center check interval overlap against G3044 for all 50 directional third derivatives, 100 comparisons total; all pass. Max midpoint differences ~1.90e-24 aligned, 1.43e-25 separated. This is a formula implementation cross-check, not an independent external audit of whole-box proof.

## G3046 — quantitative eigenvalue growth and canonical embedding

From the exact congruence certificate e<1, set m=(1-e)/||P||_F^2, giving H_S >= m I. Integrate at fixed exact branch lambda(w) and w from branch q_* along the feasible segment in the collar. S(q_*)=0 and the linear term is nonnegative (zero interior, aligned as above), so S(q)>=m||q-q_*||^2/2.

Certify an independent uniform lower b>0 for B by Gershgorin, using its interval real diagonal and complex entry absolute bounds. Write H=L* diag(S,B)L with L=[[1,0],[B^-1 H_b0,I]], so ||L^-1||_F^2=4+||v_tail||^2. Actual Gram-shift min eigenvalue is at least min(S,b)/(||T||_F^2 ||L^-1||_F^2). Since ||q-q_*||^2<=16 r^2, exact check 8 m r^2 < b suffices. Therefore uniformly throughout each full-slab collar,

    lambda_min(q,w)-lambda_branch(w) >= kappa ||q-q_*(w)||_2^2
    kappa = m/(2 ||T||_F^2 ||L^-1||_F^2), rounded DOWN to a positive 2^-160 dyadic.

Certified lower kappa numerators / 2^160:
- aligned 673602409804608208119684522234498907806 (~4.60897e-10); m>=4.87133e-7, b>=0.999429 (display approximations; exact rational operations in replay).
- separated 1414018881519340894738677885717353351845 (~9.67511e-10); m>=1.23560e-6, b>=0.997653 (display approximations).

Separated right-i canonical chart mapping F(x,y,z,t)=(-y/z,x/z,-1/z,t) (same audited G3019/G3040 involution). Exact interval check of inverse image for canonical chart2 halfwidth 2^-15=3.0517578125e-5, centered at same exact mapped center from G3040; entire parametric root box maps inside, and chart box inside [-1,1]^4. Aligned chart2 halfwidth 2^-16 one-sided t. Both canonical radii grew **2048x** over G3040. Quantitative separated growth is in the homogeneous coordinates, not an unqualified canonical Euclidean coefficient.

## Disposition / next gates

New local certificates are strict eigenvalue-growth inequalities (stronger than merely excluding another stationary point) at branch-specific lambda across entire common frequency slab. They prove that no other point within the enlarged collars can compete with its respective branch. They neither certify that the branches are globally smallest nor increase global cover accounting without a disjoint partition replay. The remaining interior annuli from these larger collars out to .03 plus broad exterior are OPEN. Next try coefficient-centered higher-order polynomial/Schur growth in larger pieces and rigorous stationary/threshold exclusion; await Sandbox matched benchmark G3041-SB, independently audit G3038 correction and G3042–3046.

## Replay

Use previous G3034–3040 exact inputs and build steps (v15.2949). Commands from research-notes, including generated moment tables; both C++ builds must preserve no fast math/FMA and binary80 outward interval arithmetic. All proposals use exact dyadics in proofs. Parallel line ordering can vary. Run the final-only replay to generate the two JSON certificates before G3046.

```sh
g++ -O3 -std=c++17 -ffp-contract=off -fno-fast-math cone3042_transfer_jet.cpp -o cone3042_transfer_jet
g++ -O3 -std=c++17 -ffp-contract=off -fno-fast-math cone3043_transfer_jet3.cpp -o cone3043_transfer_jet3
python cone3042_residual_hessian.py
python cone3043_centered_third.py
python cone3044_centered_schur.py
python cone3044_centered_schur.py --final
python cone3045_third_formula_replay.py
python cone3046_growth_and_embedding.py
```

SHA256 of additive payloads:
```
5310d6b1c88a643af1f3b771fca4acbaa4be4dac3fae7a5d94b481a7d9a5ad45  cone3042_residual_hessian.py
102bfb602abe4e9ac165f63bafefc523eb6e8f146144ec89a0f685b4404bc84d  cone3042_residual_hessian_results.txt
5e0e3ee943264d23120b8cf833d2e5272ffee5c5c40980e1204ff59a8bbe43a3  cone3042_transfer_jet.cpp
e21b96aaed8bab71bc2adb5c2b0906c3b4c8591ed3f9a33da372ecc64be22f53  cone3043_centered_third.py
fe8c2222e3475ce57ec8659752200bc73d35b69a25ba0b29a890c6c3b426fcad  cone3043_centered_third_results.txt
e0c6cff5d3baf73df1d733d75b72cbc9cf5a5c418575ddb2878e6f1635dd17bc  cone3043_transfer_jet3.cpp
069487a06b2cbe866ef16dd42bd77712eeff24cc3030470b15745a399914da74  cone3044_aligned_certificate.json
84c5d9b13f3b10c795cb8144688615d9f95af6fb9395fbd1313f51aa7904dd54  cone3044_centered_schur.py
067f83767e17ad467a07dc09cfa6f762ba9d98768bc8a7e16cc79f6c59fc26dd  cone3044_centered_schur_results.txt
f8c91755a581539f360ed617eec3f7bad5715ab4f26006e51148d9a56b705719  cone3044_final_replay_results.txt
357bc444b7e0c109a2ee479d7ca1bf08625ee6bc299638801dc41a4cda10edac  cone3044_separated_certificate.json
5331b47e727a2a8389f64c3e3721aedc57c63b02e64936b466369015ca8b3443  cone3045_third_formula_replay.py
813aaf1d8bac4485f336fd5c4978f9381a851369ed3d1f01b40b7e4906bff80a  cone3045_third_formula_replay_results.txt
4d90cf61ce7f608ba386683b815c6df886baa2ac44eb0e91c77859063e1adbe9  cone3046_growth_and_embedding.py
7b664512a111166f40782b8cdcde24616fd76bb90a88c8a9665a83be82cb700f  cone3046_growth_and_embedding_results.txt
```
