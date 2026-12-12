# Gravity v15.2398 — Frozen K4 elastic shear and axial vertex-screen opening

Gates 2513–2515. Initial/prewrite latest commit 342d7e17ddb015772c4b1c84b8c57c293cae9455 (v15.2397). Parents v15.833, v15.1264 (Audit Round 620), v15.2393, v15.2397. Additive only; independent Audit pending. 

[D/C] Frozen K4 material energy F=C(det M)^(1/3)[1+eta_s(tr M²/(tr M)²−1/3)] with material strain M^IJ. Reuse audited homogeneous constitutive law delta p_i^STF=−8 eta_s C beta_i/(9a²), a=tau/sqrt(3), kappa C=1, eta_s=3/4. In the no-Maxwell-drive homogeneous linear Bianchi-I mode, beta_i,tt+3 beta_i,t/t+2 beta_i/t²=0. Set B=ln(t/t_i), so beta_i,BB+2 beta_i,B+2 beta_i=0. Initial traceless strain (b,−b,0), zero shear rate, material fields phi^I=x^I, selects beta=(b,−b,0) f(B), f=e^(−B)(cos B+sin B). Nonzero material strain is physical relative to these fields; a constant anisotropic coordinate relabeling of metric AND fields would not be physical strain. Amplitude, orientation, preparation and choice of homogeneous free mode are imposed; Hamiltonian backreaction begins at second order. No new mesh coefficient or independent G.

[D/C] Axial photon along z, Bianchi-I ds²=−dt²+sum a_i² dx_i². At infinitesimal observer/emitter vertex angle theta_i, conserved spatial momenta give p_i/p_z=(a_i(t_i)/a_z(t_i))*theta_i, dx_i/dt=(p_i/p_z)*a_z/a_i² at first order in angle. Orthonormal vertex screen distance D_i=a_i(t_f)a_i(t_i)/a_z(t_i) * integral_{t_i}^{t_f} a_z/a_i² dt. For a_x=a exp(b f), a_y=a exp(−b f), a_z=a proportional to t, D_±/(t_f B)=exp[±b(f(B)+1)]*(1/B)*integral_0^B exp(∓2b f(s)) ds. This is exact for the prescribed exponential metric ansatz at infinitesimal angle, not a nonlinear Einstein-solid solution. The source-derived linear signed ellipticity q=1/2 ln(D_x/D_y)=b Q(B)+O(b³) for that ansatz, where Q=f+1−2(1−e^(−B)cos B)/B. Physical perturbation result only through O(b); higher-order metric corrections not included. Mean log screen radius relative to isotropic vertex solution has no O(b) shift. No proper-time inference from screen radius. Q=−B²/3+B³/3−B⁴/10+O(B⁶), sign change between B=1.5 and 2 for prescribed initial data. Vertex condition D(t_i)=0, affine derivative 1 is DIFFERENT from v15.2397 constant tracefree parallel-beam comparator. Match initial and endpoint data before comparing. Mapping the normalized vertex screen to the geometric rest opening is a proposed screen correspondence, not a dynamical derivation of the physical paraboloid surface.

[D/N] Independent equation route: in units t_i=1 for axial ray E=1/t, K_i/E²=−dot H_i−H_i²+H_i H_z. Substitution into D''_affine=−K_i D gives D_BB−2 D_B+[1−beta_i,BB−(beta_i,B)²]D=0. Local container run of below reproducer: 4 symbolic checks, 36 DOP853 comparisons against conserved momentum quadrature, max absolute distance discrepancy 1.4210854715202004e−12, max error of q/b vs Q at b=1e−4 3.415934896056072e−11. Script SHA256 b228016ab92f401034378b24b27c13c4d9c421f0e70f566604a5645988d8b5cc. No interval bounds. No physical apparatus or nonlinear source solution. Same metric, strain and endpoint conditions give same result in ordinary Einstein gravity plus identical elastic solid; no independent quarter-grid dynamics selected. Next: derive source-driven vertex-screen kernel for arbitrary beta history, compare Maxwell-driven audited v15.1264 homogeneous mode and distinguish physical strain from gauge, then test actual quarter-grid selector. Preserve other lanes.

```python
import numpy as np
import sympy as s
from scipy.integrate import quad, solve_ivp
B=s.symbols('B',real=True)
f=s.exp(-B)*(s.cos(B)+s.sin(B))
I=1-s.exp(-B)*s.cos(B)
Q=f+1-2*I/B
assert s.simplify(s.diff(f,B,2)+2*s.diff(f,B)+2*f)==0
assert f.subs(B,0)==1 and s.diff(f,B).subs(B,0)==0
assert s.simplify(s.diff(I,B)-f)==0
assert s.series(Q,B,0,4).removeO()==-B**2/3+B**3/3
print('series',s.series(Q,B,0,6))
ff=s.lambdify(B,f,'numpy'); fp=s.lambdify(B,s.diff(f,B),'numpy'); fpp=s.lambdify(B,s.diff(f,B,2),'numpy'); QQ=s.lambdify(B,Q,'numpy')
err=0; slopeerr=0; count=0
for b in [.01,.001,.0001]:
 for end in [.1,.25,.5,1.,1.5,2.]:
  vals=[]
  for sign in [-1,1]:
   # t_i=1, a_i=t exp(sign*b*f(log t)), a_z=t. Prescribed metric for nonlinear replay only.
   def rhs(x,y):
    # log-time Jacobi equation D_BB-2D_B+(1-beta_BB-beta_B**2)D=0
    K=1-sign*b*fpp(x)-(b*fp(x))**2
    return [y[1],2*y[1]-K*y[0]]
   direct=np.exp(end+sign*b*(ff(end)+1))*quad(lambda x:np.exp(-2*sign*b*ff(x)),0,end,epsabs=1e-13,epsrel=1e-13)[0]
   ode=solve_ivp(rhs,[0,end],[0,1],method='DOP853',rtol=1e-12,atol=1e-14).y[0,-1]
   err=max(err,abs(direct-ode)); vals.append(direct); count+=1
  q=.5*np.log(vals[1]/vals[0]); slopeerr=max(slopeerr,abs(q/b-QQ(end))) if b==.0001 else slopeerr
assert err<1e-9 and slopeerr<1e-8
print('symbolic checks 4; ODE comparisons',count,'max absolute error',err,'small strain slope error',slopeerr)
for end in [.1,.25,.5,1.,1.5,2.]: print(end,QQ(end))
```

[Muse external comparator only] Remmen–Strominger arXiv:2612.00152 (2026-11-30) reports unique open-string tree amplitudes within specified bootstrap assumptions. Das–Sinha arXiv:2612.06779 (2026-12-04) reports approximate factor-two absorption-band hierarchy in numerical maximally supersymmetric graviton S-matrix bootstrap in D=9,10,11 and similar collapse scaling. The latter explicitly inputs Newton coupling and graviton exchange; neither result validates Cone mesh, predicts G without input or selects our elastic action. No external paper claims imported as derivation.
