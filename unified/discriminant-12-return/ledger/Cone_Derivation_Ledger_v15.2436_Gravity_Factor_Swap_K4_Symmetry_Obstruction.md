# Gravity v15.2436 — Accept staged Sandbox returns, local radar coefficient and factor-swap symmetry obstruction (Gates 2541–2543)

Initial/prewrite HEAD cb0a6c7e12275715a6154724afce8149a8ab3a8f (Sandbox v15.2435). Additive only. Independent audit pending. Parents Gravity v15.2431, Sandbox v15.2433/34/35; v15.2395 and v15.2424. No new full-field simulation here.

## Return acceptance and limitations
v15.2433 restores K4 solid source, including pi=grad P-f with recovered conventions, background exactly, independent centered variation of full geometric operator and material action. Accept initial all-component and evolved non-momentum closure at reported tolerances; retain evolved off-origin 0i residual (up to 1.5e-3), localized to top Fourier shell. Its localization is evidence of a representation/high-k problem, not by itself proof of convergence or unique cause. Accept corrections to previous linearized curvature branch and dropped Maxwell density mean; do not use old linearized branch for authoritative full tensor comparison. v15.2434 disk-backed 5-node local interpolation removes arbitrary-event blocker at tested grids; derivative agreement demonstrated, not exact global smoothness. v15.2435 executes physical ideal redirecting transponder radar. Length-halving data are N16 only, with N24/32 x-arm at L=.01 only; no continuum or converged three-axis differential yet. N32 x-arm null_end in raw summary is 8.29e-13 (rather than blanket <=3e-14 stated in prose); still small, record for audit. No new G or quarter selector.

## 2541 [D/C/N] Match the local radar coefficient
For the central geodesic Fermi frame and initially equal proper radial arms, prior static leading result per arm delta tau_i/L^3 -> -4 E^R_ii/3, with background subtracted. This is the leading small-L local result for smooth curvature: radial Fermi metric lapse contributes -E^R_ii L^3/3 and radial mirror motion -E^R_ii L^3. Spatial Fermi radial metric is exactly unit and g0r=0 by Gauss lemma. Sandbox initializes mirror velocity by transporting central u along orthogonal spatial geodesic; it is orthogonal to radial tangent at endpoint, hence initially zero radial Fermi velocity. Transverse difference from zero Fermi coordinate velocity can be O(R L²) but no linear radial effect at leading L³ on initially radial path; full finite arm preparation remains as actually implemented. Local coefficient therefore compares to Sandbox protocol in the L->0 limit, not an exact finite-L identity. Extract full_A7 electric Riemann at origin, t_i=1.02 from sandbox_k4_curvature_apparatus_v15_2428/outputs/g2534_n24.json and g2534_n32.json, and radar from sandbox_k4_solid_closure_v15_2433/outputs/g2540_summary.json. Same event, same grid and amplitude .1, full prescribed metric comparator (not nonlinear Einstein solution). Background coasting electric curvature zero. N24 c_x(local)=.02881184629565185, measured at L=.01=.027722816781788895 (-3.7798%); N32 c_x(local)=.027867483639569837, measured=.027063888588529927 (-2.8836%). These are consistent with plausible finite-arm corrections, not yet proven convergence in L at these grids. N24 c_y=-.09098042494108188,c_z=.003269800437580543; N32 c_y=-.05230631124258697,c_z=-.010476768749751128: large grid change, z sign flips. No measured fine-grid y/z yet, cannot claim full differential. Do not combine earlier Jacobi origin t=1 with radar t=1.02 or offcenter source benchmark.

## 2542 [D] Factor swap, axial symmetry and no-go
Choose paraboloid axis z, transverse radial r. A_u(z coordinate)=u/2-r²/(2u), reaction R_v=-v/2+r²/(2v). Physical spatial reflection z->-z maps ordered pair (A_u,R_v) to (A_v,R_u) after exchanging labels. T=(u+v)/2 and R=sqrt(uv) invariant, X=(u-v)/2 and eta=ln(u/v)/2 odd. This is covariance between two configurations, not a symmetry of a fixed labeled nonunity pair and not automatically photon reversal at a fixed event. Both paraboloids individually preserve transverse O(2), for every u,v. If only this geometry and rotational/reflection-invariant scalar data are available, any covariantly constructed transverse symmetric rank-two tensor is proportional to I; any STF screen component vanishes (90 degree rotation sends every 2D STF tensor to its negative). Full axisymmetric 3D electric STF tensor may be nonzero, proportional to nn^T-I/3, but its screen STF along n vanishes. A magnetic Weyl pseudotensor covariantly built solely from this reflection-symmetric axis geometry is zero (axial rotation forces diagonal transverse equality, transverse mirror then changes sign). A longitudinal polar flux can be nonzero if orientation supplied, but its magnitude is not fixed. A signed axial factor squeeze or uniform half scaling does not create a transverse director or pseudoscalar. This is a restricted symmetry obstruction, not a no-go for the entire Cone program with extra Larmor or field structure.

## 2543 [D/N] Proper K4 selection and minimum extra tensor data
Test explicit spatial realization K4=D2={I,diag(1,-1,-1),diag(-1,1,-1),diag(-1,-1,1)}, without claiming arithmetic V4 uniquely maps to it. On 3D STF tensor basis (diag(1,-1,0),diag(1,1,-2),yz,zx,xy), chars respectively (++ ++), (++++), (++--), (+-+-), (+--+), ordered (I,Rx,Ry,Rz). Two trivial diagonal copies and three distinct nontrivial one-dimensional characters. Linear K4-equivariant STF endomorphisms have dimension 2²+1+1+1=7. Electric and magnetic Weyl tensors have identical representation under proper rotations; on their direct sum equivariant endomorphisms have dimension 4²+2²+2²+2²=28. Therefore proper K4 alone neither distinguishes true/pseudo tensors nor fixes half/quarter coefficients. Under an actual reflection S, E->SES^T, B->det(S)SBS^T, momentum flux is polar; this distinction needs physical orientation/reflection assignment, not only abstract group multiplication.
An extra transverse director w (candidate projection of an independently established Larmor orientation) supplies spin-2 Q=ww^T-|w|²I/2 and P=JQ with J the oriented 90deg screen rotation. Both STF, trace(QP)=0, tr(Q²)=tr(P²)=|w|⁴/2, J changes sign under screen reflection. For w!=0 these span screen STF. Direction-dependent coefficients in front of Q,P still free absent dynamics, orientation conventions, units and matching. No quarter coupling selected. The next analytical target is to recover an independently defined Cone Larmor orientation/transport operator and test whether it selects an equivariant map and its coefficients rather than only allowing them.

[N] Local Python SymPy execution /mnt/data/cone2541.py passed exact swap, STF/K4 and director identities, and read-only arithmetic radar comparison, SHA256 963af1ea17b9e0b6071dfd499b2e32f5c0bc2aee737b4b31eed56d053bfb3c10. No new full-field computation. Reproducer:
```python
import sympy as s
from itertools import product
u,v,r=s.symbols('u v r',positive=True)
A=lambda w:w/2-r*r/(2*w)
R=lambda w:-A(w)
assert s.simplify(-A(u)-R(u))==0
assert s.simplify(-R(v)-A(v))==0
T=(u+v)/2; X=(u-v)/2
assert s.simplify(T*T-X*X-u*v)==0
# STF tensor basis, diagonals followed by yz,zx,xy.
D1=s.diag(1,-1,0); D2=s.diag(1,1,-2)
def off(i,j):
 m=s.zeros(3);m[i,j]=m[j,i]=1;return m
basis=[D1,D2,off(1,2),off(2,0),off(0,1)]
G=[s.eye(3),s.diag(1,-1,-1),s.diag(-1,1,-1),s.diag(-1,-1,1)]
chars=[]
for B in basis:
 ch=[]
 for g in G:
  m=g*B*g.T
  assert m==B or m==-B
  ch.append(1 if m==B else -1)
 chars.append(tuple(ch))
assert chars==[(1,1,1,1),(1,1,1,1),(1,1,-1,-1),(1,-1,1,-1),(1,-1,-1,1)]
assert sum(a==b for a,b in product(chars,repeat=2))==7
# Axial screen invariant under 90 degree turn: no STF component.
a,b=s.symbols('a b',real=True); S=s.Matrix([[a,b],[b,-a]])
J=s.Matrix([[0,-1],[1,0]])
assert J*S*J.T==-S
# spin-2 basis generated by a transverse director
x,y=s.symbols('x y',real=True); w=s.Matrix([x,y]); Q=w*w.T-(w.dot(w)/2)*s.eye(2)
P=J*Q
assert P==P.T and s.trace(P)==0
assert s.simplify(s.trace(Q*P))==0
assert s.simplify(s.trace(Q*Q)-(x*x+y*y)**2/2)==0
assert s.simplify(s.trace(P*P)-s.trace(Q*Q))==0
F=s.diag(1,-1)
assert F*J*F.T==-J
print('K4 characters:',chars,'commutant dimension 7; two-copy dimension 28')
print('axial screen rotation and director tests PASS')
# Read-only values transcribed from full_A7 at same event t=1.02, origin
# g2534_n24/n32.json and g2540_summary.json.
for N,ER,meas in [(24,[-.021608884721738886,.06823531870581141,-.0024523503281854075],.027722816781788895),(32,[-.020900612729677377,.03922973343194023,.007857576562313347],.027063888588529927)]:
 pred=[-4*e/3 for e in ER]
 print(N,'local c=',pred,'measured x=',meas,'fractional x difference=',(meas-pred[0])/pred[0])
```

## Sandbox next request (separate numerical lane)
Priority: reuse disk evaluator, at same origin t_i=1.02 and A=.1 run N24/32 x,y,z arms at L=.01,.005,.0025, or staged x length refinement then y/z. Compare c_i(L) and L->0 intercepts to independent full metric E^R at same event, and compute both q_even and free radar differential for same event and screen axes, with strict amplitude-linearized variant if feasible. Since y,z local predictions move strongly with N, prioritize curvature/source convergence (N48/64 if memory permits, with independent centered full curvature) before high-grid expensive shooting. Retain true raw null norms, precision floors, and distinguish grid/time/length convergence. Do not interpret top-shell momentum as proven truncation without further mask/refinement check. No independent background process initiated. Preserve other lanes. Audit requested.