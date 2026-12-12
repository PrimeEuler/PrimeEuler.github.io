# Gravity v15.2397 — Rest opening, boost subtraction and tidal ellipticity

Gates 2509–2512. Initial and prewrite latest commit 59d95b630bb60c500ac0360f4347dd624b707b4c (External Audit Round 766, verified v15.2391–2396). Parents v15.2393, v15.2395–2396. Additive only. Independent audit of this entry pending.

2509 [D] Owner observation: revolving the opposed confocal meridian parabolas about x gives a shared circle at x=X=(u-v)/2 with transverse radius R=sqrt(uv), on the sphere of radius T=(u+v)/2. This opening is congruent to the rest circle in the program's geometric identification, not necessarily the same embedded circle as any earlier tangent rest circle. Terminal u=n,v=1 gives R=sqrt(n), T=(n+1)/2; uniform half-scale gives both radii halved. At n=1 they coincide in radius. Physical mass interpretation remains correspondence, not a calibrated mass law.

2510 [D/C] Parametrize u=R exp(eta), v=R exp(-eta), T=R cosh(eta), X=R sinh(eta). Independent log scale sigma and squeeze epsilon give R->R exp(sigma), eta->eta+epsilon. C=R/T=sech(eta); delta ln C=-tanh(eta) epsilon - (1/2) sech^2(eta) epsilon^2 + O(epsilon^3). Exact boost-subtracted scalar ln(R/T)+ln cosh(eta)=0 within this family. Thus no independent scalar differential deformation at fixed rapidity without leaving the confocal identity. Terminal path varying n changes both scale and rapidity; fixed-rest boost is a different path. C is the special-relativistic clock factor only under physical velocity identification beta=tanh eta; geometric optical focusing is not a clock measurement.

2511 [D/C] Generalize circular opening to principal semi-axes R1,R2, and choose reference radius T with independently measured rapidity eta. Define p=(ln(R1/R)+ln(R2/R))/2 and q=(ln(R1/R)-ln(R2/R))/2, R=T sech eta. Then geometric mean radius sqrt(R1 R2)=R exp(p), aperture area pi R^2 exp(2p); boost-subtracted area-radius residual p=ln(sqrt(R1 R2)/T)+ln cosh eta; unsigned ellipticity |q|=(1/2)|ln(R1/R2)|. These quantities are invariant under common scaling; axes determined by screen singular values when deformed by a general linear map. No claim that the ellipse is an exact intersection of the original rotational paraboloids or that p is a proper-time perturbation.

2512 [D/C] Matched local optical tidal comparator: parallel initial Jacobi matrix D(0)=I,D'(0)=0, constant symmetric trace-free optical tidal matrix diag(k,-k), k>0 with units inverse affine length squared. D''=-K D. Before first caustic, principal widths cos(sqrt(k)L),cosh(sqrt(k)L). Write z=k L^2. Relative to unperturbed reference opening, p=(1/2) ln(cos(sqrt(z))*cosh(sqrt(z)))=-z^2/12+O(z^4), signed q=(1/2) ln(cos(sqrt(z))/cosh(sqrt(z)))=-z/2+O(z^3). Thus trace-free tidal shear appears at linear order, area contraction at quadratic order, p/q^2 -> -1/3. This is a standard optical Jacobi control, not a new prediction specific to Cone or K4. Constant K is a prescribed comparator, not derived source. The previously audited coasting FLRW comparator v15.2393 is isotropic, hence q=0 prior to caustic, with p=ln(exp(B)*(1-B)) for initially covariantly parallel bundle if reference is fixed initial width, not comoving coordinate-parallel data. Matched metric and initial conditions cannot distinguish uniformly rescaled mesh labels. Need independent K4 anisotropic source and operational photon/clock comparator; no new gravitational coupling or clock effect claimed.

[N] Executed local Python/SymPy/SciPy reproducer: 5 symbolic checks, 16 DOP853 ODE comparisons, max absolute error 8.992806499463768e-14. SHA256 1f6342dbb81825e0aa5b52d56c8028f49def1b75a9fa69b6c6b0cbbc34f49238. Code below copied from execution. No interval certification. Preserve other lanes.

```python
import sympy as s
import numpy as np
from scipy.integrate import solve_ivp
R,e,z,p,q=s.symbols('R e z p q',real=True)
T=R*s.cosh(e); X=R*s.sinh(e)
assert s.simplify(T*T-X*X-R*R)==0
assert s.simplify(s.diff(s.log(1/s.cosh(e)),e)+s.tanh(e))==0
assert s.simplify(s.diff(s.log(1/s.cosh(e)),e,2)+1/s.cosh(e)**2)==0
A=s.diag(s.exp(p+q),s.exp(p-q)); assert s.simplify(A.det()-s.exp(2*p))==0
# Constant trace-free optical tidal matrix diag(k,-k), parallel initial data.
# D1=cos(sqrt(k)*l), D2=cosh(sqrt(k)*l).
a=s.symbols('a'); assert s.series(s.cos(a)*s.cosh(a),a,0,6).removeO()==1-a**4/6
err=0.; count=0
for k in [.01,.1,1.,4.]:
 for L in [.01,.1,.25,.5]:
  def rhs(t,y): return [y[2],y[3],-k*y[0],k*y[1]]
  sol=solve_ivp(rhs,[0,L],[1,1,0,0],rtol=1e-12,atol=1e-14,method='DOP853').y[:2,-1]
  exact=np.array([np.cos(np.sqrt(k)*L),np.cosh(np.sqrt(k)*L)])
  err=max(err,np.max(np.abs(sol-exact))); count+=1
assert err<1e-10
print('5 symbolic checks;',count,'ODE comparisons; max error',err)
```
