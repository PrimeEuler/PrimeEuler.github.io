# Gravity v15.2483 — Confocal cap holonomy and factor-meridian transport (Gates 2555–2558)

Initial/prewrite HEAD f9517e703ec1126020569f521614308a2f261a18 (External Audit Round 779, v15.2482, independently verified v15.2481). Additive only, independent audit pending. Parents v15.2397-Gravity (342d7e17ddb015772c4b1c84b8c57c293cae9455), v15.2395, v14.863, v15.1551, v15.2438, v15.2462, v15.2481. No new Sandbox numerical metric replay, no changes to Suzuki/far-tail. These are induced Euclidean/spherical connections, not derived spacetime spin connections or an absolute shtuka.

## 2555 [D/C] Factor-meridian connection
On a fixed rest shell R>0, u=R exp eta, v=R exp(-eta), T=R cosh eta, X=R sinh eta. Embed normalized seat direction in unit sphere n(eta,0)=(tanh eta,0,sech eta)=(sin gamma,0,cos gamma) with gamma=atan(sinh eta) in (-pi/2,pi/2). d gamma/d eta=sech eta=R/T. Along this great-circle meridian the Levi-Civita tangent transport is ambient rotation about y through gamma_2-gamma_1, with continuous spin-half lift U(eta2,eta1)=exp[-i sigma_y (gamma2-gamma1)/2]. The tangent frame (cos gamma,0,-sin gamma),(0,1,0) has zero intrinsic connection coefficient along the meridian; derivative of the first vector is normal. Thus meridian transport has no axial frame twist and is a natural mathematical realization of v15.2481's zero-twist seat comparison. It is not a derivation of physical time or Zeeman Hamiltonian. If eta is prescribed as a function of physical time and the spin is required to be horizontally transported, the generator is (1/2) sigma_y sech(eta) dot eta in hbar=1 units; neither requirement follows from the arithmetic lattice.

Prime-transfer edges M_p shift eta by ln p. Define U_p(eta)=U(eta+ln p,eta). Then U_q(eta+ln p)U_p(eta)=U_p(eta+ln q)U_q(eta), exactly by telescoping, and the inverse edge uses the inverse rotation. Every closed path in the fixed-shell factor graph has identity transport for this choice, since U depends only on endpoints. This is a flat connection on the real meridian pullback; it is not Frobenius descent over Z or over the bad-prime fibers. Restricting paths to the factor hyperbola supplies no independent closed-loop phase. Previous localized lifts also act on the positive ratio rapidity by eta->p eta (simultaneous sign discarded); any pullback of this endpoint transport remains flat. No arithmetic connection uniqueness claimed.

## 2556 [D] Induced metric and holonomy of each confocal paraboloid
Use exactly the original opposed confocal paraboloids z_A=u/2-r²/(2u), z_R=-v/2+r²/(2v). Common opening r=R=sqrt(uv), z=X=(u-v)/2. Take both caps from apex to rim, radial coordinate r>=0 and common increasing azimuth phi. Each induced metric, with w=u or v, is ds²=(1+r²/w²)dr²+r² dphi², independent of sign of z slope. Orthonormal tangent frame e_r=(ambient radial + z_r e_z)/sqrt(E), e_phi=ambient azimuthal unit vector, E=1+r²/w²; upward unit normal. Connection coefficient omega=<e_phi,nabla e_r>=E^-1/2 dphi (verify by differentiating embedded e_r); angle of a parallel vector in this frame obeys d alpha=-omega. Away from apex, d omega=-(r/w²)E^-3/2 dr wedge dphi. Gaussian curvature K=1/(w² E²), area element r sqrt(E) dr dphi, so -d omega=K dA. Rim transport is rotation by -2pi/sqrt(E(R)), equivalent modulo 2pi to cap curvature flux
H_w=2pi(1-1/sqrt(1+R²/w²)).
Regular cap includes apex; 2pi difference is polar-frame winding, not physical phase ambiguity for SO2. Spinor lift must choose a consistent frame/continuous lift; conditional cos²(delta/2) below is 2pi-periodic and does not depend on that sign. Meridional connection vanishes along constant phi. At rim K_u=K_v=1/(u+v)²=1/(4T²), despite different integrated fluxes. Uniform half scaling changes K by factor 4, area by factor 1/4, leaves holonomy invariant.

## 2557 [D/C] Exact relative holonomy at shared opening
At any fixed rim point, upward normals N_A=(R/u e_rad+e_z)/sqrt(E_u), N_R=(-R/v e_rad+e_z)/sqrt(E_v) are orthogonal. Outward meridian tangents m_A=(e_rad-R/u e_z)/sqrt(E_u), m_R=(e_rad+R/v e_z)/sqrt(E_v) satisfy m_R=N_A and m_A=-N_R. Both tangent planes share e_phi. The orientation-preserving hinge isometry sending (m_A,e_phi,N_A) to (m_R,e_phi,N_R) is a 90-degree ambient rotation about their common azimuthal tangent. Compare two closed rim transports in their own caps, both increasing phi, with this fixed basepoint hinge identification. Relative rotation angle delta_cap=H_v-H_u=2pi(c_u-c_v) modulo 2pi, where c_u=sqrt(u/(u+v)), c_v=sqrt(v/(u+v)). Thus
delta_cap=2pi (sqrt(u)-sqrt(v))/sqrt(u+v),
(delta_cap/2pi)^2=1-2sqrt(uv)/(u+v)=1-R/T.
The displayed representative changes sign under factor exchange and vanishes at unity. Holonomy is dimensionless and common-scale invariant. This is an intrinsic comparison of the two cap connections, not a single smooth connection across the crease, and the cap normals are not the reflected seat vectors n_A,n_B of v15.2481 (the former are perpendicular for all u,v). To identify delta_cap with a physical Larmor relative twist requires an independently established tangent/normal-frame to physical spin-frame transport map and a physical closed traversal. Neither has been derived. As a deliberately conditional discriminator, plugging delta_cap into the existing spin-twist control gives Q_cap=(1-(R/T)^2) cos²(pi sqrt(1-R/T)); unlike zero twist it has a nontrivial null at R/T=3/4. Terminal u=n,v=1 gives n*=((4+sqrt(7))/3)^2=4.90733449872408 (continuous, NOT exact integer shell); Q_cap at n=5=.00009372740644672543, zero-twist magnitude 4/9. This is an illustrative hypothesis to falsify, not a prediction of actual gravity or integer-shell selectivity.

## 2558 [D/C] Different legitimate paths on action sphere: transport obstruction remains
Extend normalized meridian to unit sphere chart n(eta,phi)=(tanh eta cos phi,tanh eta sin phi,sech eta), eta>=0 for polar radius (signed eta on the meridian is fine). Induced round metric ds²=sech² eta d eta²+tanh² eta dphi². Smooth sphere connection curvature is area form (orientation convention as above); area of wedge from balanced pole to eta over angle Delta phi is Delta phi*(1-sech eta), by integrating sech eta tanh eta. Parallel-transport holonomy around such a loop equals that area modulo 2pi; full latitude H_sphere=2pi(1-R/T). This is the ordinary round-sphere LC connection; prior v15.1551/v15.974 already considered coherent-state Berry/QGT, do not claim novelty of sphere holonomy. A horizontal spin-half lift rotates by half the frame angle in SU2; the physical geometric phase of an eigenstate needs state/connection convention and should not be confused with the SO2 angle. The same endpoints admit meridian zero twist or insertion of a sphere loop with nonzero twist; cap-comparison representative has a different function 2pi sign(X) sqrt(1-R/T). Near eta=0 the sphere full-loop angle is pi eta²+O(eta^4); cap relative angle is sqrt(2) pi eta+O(eta³). These are different geometries/path protocols, not contradictory predictions. Cone now supplies explicit mathematically natural connections once an induced metric and path are chosen. It does not yet force which path or which connection the physical Larmor spin follows. A unique Levi-Civita connection for each chosen metric is not a unique physical transport law.

[N] Actual local execution OPENBLAS_NUM_THREADS=1 python /mnt/data/cone2555.py. SHA256 5c0df155f87cf433788047c0816823a36437dd6cdb99bce726e5b1fafa31140d. Symbolic connection/hinge identities passed; 425 prime-transfer square compositions max discrepancy 4.440892098500626e-16; 72 cap flux quadratures and incremental rotation products max errors 4.440892098500626e-15 and 1.2878587085651816e-14 respectively. These checks verify the induced surface formulas, not physical spin/metric dynamics. Reproducer (executed bytes):
```python
import sympy as s
import numpy as np
from scipy.integrate import quad
from scipy.linalg import expm
r,u,v,e=s.symbols('r u v eta',positive=True)
E=1+r*r/u**2
c=1/s.sqrt(E)
K=1/(u*u*E**2)
assert s.simplify(s.diff(c,r)+K*r*s.sqrt(E))==0
R=s.sqrt(u*v)
cu=s.simplify(c.subs(r,R)); cv=s.simplify(cu.subs({u:v,v:u},simultaneous=True))
assert s.simplify(cu-s.sqrt(u)/s.sqrt(u+v))==0
assert s.simplify((cu-cv)**2-(1-2*s.sqrt(u*v)/(u+v)))==0
# oriented cap normals and meridional tangent vectors at their intersection
NA=s.Matrix([R/u,0,1])/s.sqrt(1+(R/u)**2)
NR=s.Matrix([-R/v,0,1])/s.sqrt(1+(R/v)**2)
MA=s.Matrix([1,0,-R/u])/s.sqrt(1+(R/u)**2)
MR=s.Matrix([1,0,R/v])/s.sqrt(1+(R/v)**2)
assert s.simplify(NA.dot(NR))==0
assert s.simplify(MR-NA)==s.zeros(3,1)
assert s.simplify(MA+NR)==s.zeros(3,1)
assert s.simplify(s.diff(s.atan(s.sinh(e)),e)-1/s.cosh(e))==0
# sphere area coefficient from rapidity chart
assert s.simplify(s.diff(1-1/s.cosh(e),e)-s.tanh(e)/s.cosh(e))==0
sy=np.array([[0,-1j],[1j,0]])
gamma=lambda x:np.arctan(np.sinh(x))
U=lambda x,y:expm(-.5j*sy*(gamma(x)-gamma(y)))
err=0.; count=0
for eta in np.linspace(-4,4,17):
 for p in [2,3,5,7,11]:
  for q in [2,3,5,7,11]:
   a,b=np.log(p),np.log(q)
   err=max(err,np.max(abs(U(eta+a+b,eta+a)@U(eta+a,eta)-U(eta+a+b,eta+b)@U(eta+b,eta))))
   count+=1
print('prime-transfer squares',count,'max error',err)
assert err<1e-12
# independent curvature flux quadrature and product of incremental 2D rotations around rim
err_flux=0.; err_hol=0.; count=0
for a in [.25,.5,1.,2.,5.,10.]:
 for b in [.25,.5,1.,2.,5.,10.]:
  rho=np.sqrt(a*b)
  for w in [a,b]:
   flux=2*np.pi*quad(lambda x:x/(w*w*(1+x*x/w**2)**1.5),0,rho,epsabs=1e-13)[0]
   C=1/np.sqrt(1+(rho/w)**2)
   err_flux=max(err_flux,abs(flux-2*np.pi*(1-C)))
   # transport a tangent vector around rim, compare to oriented curvature flux rotation
   step=-2*np.pi*C/256; rot=np.array([[np.cos(step),-np.sin(step)],[np.sin(step),np.cos(step)]])
   z=np.linalg.matrix_power(rot,256)@np.array([1.,0.])
   err_hol=max(err_hol,np.max(abs(z-np.array([np.cos(flux),np.sin(flux)]))))
   count+=1
print('cap tests',count,'max flux error',err_flux,'max holonomy error',err_hol)
assert max(err_flux,err_hol)<1e-12
nstar=((4+np.sqrt(7))/3)**2
print('conditional cap-twist null shell',nstar)
for n in [1,2,3,4,5,8,12,25,100]:
 ratio=2*np.sqrt(n)/(n+1); asym=1-ratio**2
 delta=2*np.pi*np.sqrt(max(0,1-ratio)); sphere=2*np.pi*(1-ratio)
 print(n,ratio,delta,sphere,asym*np.cos(delta/2)**2)
```

Next: recover actual archived Larmor orbital transport/phase evolution (v14.680 etc.) and derive or reject a map between cap tangent frames and physical spin frames, with a physically specified closed path. Compare forward/reverse branches, actual time/clock and frame transport to matched conventional spin dynamics. Arithmetic side: the flat prime graph representation is too small for nontrivial holonomy; investigate whether a genuinely integral modification/descent construction retains bad primes without imposing the real azimuth by hand. No new gravitational G, no absolute shtuka, no phase lock claimed. Sandbox request from v15.2462 unchanged.