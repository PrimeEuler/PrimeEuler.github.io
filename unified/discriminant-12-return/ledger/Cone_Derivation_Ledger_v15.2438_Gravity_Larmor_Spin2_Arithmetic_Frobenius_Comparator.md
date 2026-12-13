# Gravity v15.2438 — Larmor spin-2 selector obstruction and arithmetic factor-lattice comparator

Gates 2544–2546. Initial/prewrite HEAD 6b24df4433e83f72be71df654e812bce7cb24973 (v15.2437, Audit Round 775). Audit independently verified the v15.2433–2436 return batch within its stated scope. Additive only; new audit pending. Sandbox radar refinement requested in v15.2436 remains separate; no returned commit visible here. No Suzuki/far-tail change. Arithmetic comparison is a scoped analytical/Muse note, not a claim of a new absolute shtuka.

## 2544 [D] Recover actual Larmor operators and test transverse spin-2
Parents v14.863 (114d69839a5d5000e67edb5c60d31cac6babfae3), v15.1126 (0149f1fa655035a5c06391dc838e623824110b09), v15.2436. Dimensionless spin-half generators J_A,J_B with L=J_A+J_B,D=J_A-J_B. Lxy²=Lx²+Ly² is not central SU(2) Casimir. Each individual Jxy²=I/2. Archived relative Zeeman state |psi(phi)>=cos(phi/2)|s>+i sin(phi/2)|t0> has Lz|psi>=0, <Lxy²>=1-cos(phi), <Dxy²>=1+cos(phi). Define spin-2 pair A=Lx²-Ly², B={Lx,Ly}. Since state is axially invariant, <A>=<B>=0 identically, verified by explicit matrices. Thus relative singlet-triplet exchange alone cannot supply transverse director for mean quadrupole. It can modify scalar second moments/correlations; fluctuations or other observables not ruled out. No direct map from optical q to quantum expectation assumed.
Countercontrol |chi(phi)>=(|up up>+exp(i phi)|down down>)/sqrt2 has <Lxy²>=<Dxy²>=1 for all phi, <A>=cos(phi), <B>=sin(phi), with individual spin means zero. Hence same transverse scalar quadratic budgets permit every spin-2 orientation alpha=phi/2; knowing the scalar alone is insufficient. Spin-2 complex operator A+iB=L_+², coherences delta m=2. For this two-spin Hilbert space [A,B]=2i Lz exactly. Under active axial rotation exp(-i theta Lz), spin-2 expectation transforms by exp(+2i theta). This supplies a concrete candidate state preparation target, not a derived gravitational stress or physical orientation lock. Pair Larmor quadrupole can be nonzero even with vanishing individual mean dipoles.

## 2545 [D/C] Arithmetic shell as a split rank-two lattice modification graph
For n positive integer write n=prod p^e. Ordered factor pairs uv=n biject with i_p in [0,e_p] via u=prod p^i, v=prod p^(e-i). Local lattice in fixed rational framing Lambda_p(i)=p^i Z_p e1 direct sum p^(e-i) Z_p e2. Equivalently global split sublattice u Z e1 direct sum v Z e2 of index n. Determinant ideal nZ fixed. Prime transfer (u,v)->(pu,v/p) when p|v acts as diag(p,p^-1), determinant one, is invertible over Z_l at l!=p. Neighbor lattice modifications at p, not a nested index-p inclusion (one coordinate gains and one loses an exponent). Factor exchange acts by exchanging basis vectors and reflects i->e-i; commuting distinct-prime transfers. Shell graph is product of paths of lengths e_p, cardinality d(n)=prod(e_p+1). This is an exact realization as split, framed, determinant-preserving local modifications, akin to a torus/diagonal slice of a lattice modification problem; not all GL2 lattices of index n, not a genuine shtuka. In particular no base Frobenius descent is supplied by transfers alone. Normalized action geometry T=(u+v)/2,X=(u-v)/2,R=sqrt(uv), eta=(ln u-ln v)/2; prime transfer keeps R and adds ln p to eta. At prime p|n, arithmetic scheme X_n=Spec Z[x,y]/(xy-n) has fiber xy=0, axes meeting at node; p not dividing n gives G_m over F_p. Interior valuations (both positive) reduce to node when e>=2, endpoint allocations to nonzero point on one axis; reduction forgets valuations. This is an integral arithmetic model, not proof that Euclidean action cone is a Weil space or absolute base.

## 2546 [D/C/O] Power maps, Frobenius lifts and limitations
Recover v14.767 normalized power map. On universal family A=Z[x,y,t]/(xy-t) define commuting ring endomorphisms psi_k: x->x^k,y->y^k,t->t^k, integers fixed; psi_k psi_m=psi_km. For prime p reduction of psi_p mod p is absolute Frobenius of this F_p algebra; thus genuine compatible Frobenius lifts on this polynomial/toric family (also restrict to torus where x,y invertible). NOT Frobenius of Spec Z, nor a self-map of a fixed fiber t=n except special situations; sends shell n to n^p on points, and only subset of factor pairs of n^p are powers of original factors. In particular power maps scale eta by k and R by R^k; transfer M_p and power satisfy P_k M_p=M_p^k P_k on appropriate domains; they are distinct operations. p-derivation delta_p(f)=(psi_p(f)-f^p)/p on torsion-free A; vanishes on monomial coordinate generators, not on general sums/constants. Does not establish a global arithmetic Kodaira-Spencer class or a space with the properties Scholze seeks. Rank-two framed lattice data and Frobenius lifts on this chosen toric model are concrete comparison structures, no canonical Frobenius-twisted bundle isomorphism/legs on absolute Weil-type geometry yet. Fixed-n graph can be built from divisibility alone; no automatic new Diophantine results. 
External context (as of 2026-12-12): Alpöge Dec 7 announced candidate absolute shtuki alongside Diophantine claims; initial statement-only release did not define/certify object. Scholze MathOverflow answer and Dec 12 update explicitly disclaims knowledge of candidate content and notes papers he inspected do not appear to use shtukas or his methods. Scholze identifies a hypothetical shtuka over Spec Z and a Weil-type base with meaningful differentials/arithmetic Kodaira-Spencer as central. Sources: https://mathoverflow.net/questions/518553/would-a-shtuka-over-operatornamespec-bbb-z-prove-effective-results-in-number-theory/519575 ; https://www.mpim-bonn.mpg.de/node/15996/index.html ; classical function-field shtuka definition Scholze-Weinstein Berkeley Lectures https://doi.org/10.23943/princeton/9780691202082.001.0001 . No equivalence of Cone and absolute shtukas asserted. Next arithmetic question (separate from Gravity): whether existing cone arithmetic operators lift to functorial integral lattices with nontrivial additive/differential data, and whether any such structure goes beyond ordinary split toric geometry. Do not launch or alter Suzuki. Gravity next: recover physical resonant drive or state-preparation selection for delta m=2, derive physical tensor coupling only if independent action/normalization exists.

[N] Actual local Python execution /mnt/data/cone2544.py passed spin operator/state checks; exhaustive shells n=1..500, 3190 ordered pairs, 4239 directed prime edges, k=2,3,5 power/transfer checks; six prime binomial Frobenius-lift controls. SHA256 ab882763b41200f01aa4aef1b45fa2d0477527171166d9441c141a958b1872e8. No numerical physics simulation or new absolute shtuka construction. Reproducer below (executed bytes, final newline included in source):
```python
import sympy as s
from math import prod
from itertools import product
I=s.I
sx=s.Matrix([[0,1],[1,0]])/2; sy=s.Matrix([[0,-I],[I,0]])/2; sz=s.diag(1,-1)/2
L=[s.kronecker_product(j,s.eye(2))+s.kronecker_product(s.eye(2),j) for j in (sx,sy,sz)]
D=[s.kronecker_product(j,s.eye(2))-s.kronecker_product(s.eye(2),j) for j in (sx,sy,sz)]
A=L[0]**2-L[1]**2; B=L[0]*L[1]+L[1]*L[0]; C=L[0]**2+L[1]**2
p=s.symbols('p',real=True)
sing=s.Matrix([0,1,-1,0])/s.sqrt(2); trip=s.Matrix([0,1,1,0])/s.sqrt(2)
a=s.cos(p/2)*sing+I*s.sin(p/2)*trip
b=s.Matrix([1,0,0,s.exp(I*p)])/s.sqrt(2)
def ev(v,O):return s.trigsimp(s.simplify(s.expand_complex((v.H*O*v)[0])))
assert L[2]*a==s.zeros(4,1)
assert ev(a,A)==ev(a,B)==0
assert s.trigsimp(ev(a,C)-(1-s.cos(p)))==0
assert ev(b,C)==1 and ev(b,A)==s.cos(p) and ev(b,B)==s.sin(p)
assert ev(b,D[0]**2+D[1]**2)==1
assert s.simplify(A*B-B*A-2*I*L[2])==s.zeros(4)
# lattice shell and directed prime transfers, plus power map compatibility
count=0; edges=0
for n in range(1,501):
 fac=s.factorint(n); ps=list(fac); es=[fac[p] for p in ps]
 pairs={(prod(p**i for p,i in zip(ps,iv)),prod(p**(e-i) for p,e,i in zip(ps,es,iv))) for iv in product(*(range(e+1) for e in es))}
 assert len(pairs)==s.divisor_count(n)
 for u,v in pairs:
  assert u*v==n and (v,u) in pairs; count+=1
  for p0 in ps:
   if v%p0==0:
    U,V=p0*u,v//p0; assert (U,V) in pairs; edges+=1
    for k in [2,3,5]: assert (U**k,V**k)==(p0**k*u**k,v**k//p0**k)
print('spin operator/state tests passed; shells=500; pairs=',count,'prime edges=',edges)
# ring endomorphism on universal family; mod p equals Frobenius (binomial test)
for p0 in [2,3,5,7,11,13]:
 assert all(s.binomial(p0,j)%p0==0 for j in range(1,p0))
print('prime-power polynomial Frobenius-lift controls passed')
```
