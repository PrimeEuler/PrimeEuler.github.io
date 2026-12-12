import sympy as s
import numpy as np
from scipy.special import lambertw
from scipy.integrate import solve_ivp
x,k,t,B=s.symbols('x k t B', positive=True)
# concave mirror x_axial=k*y^2/2, incoming -x, outgoing +x
v=s.Matrix([1,-k*x]); n=s.Matrix([-1,0]); out=n-2*v*(v.dot(n))/v.dot(v)
assert s.simplify(out[0]-(1-k*k*x*x)/(1+k*k*x*x))==0
assert s.simplify(s.diff(out[1],x).subs(x,0)+2*k)==0
# comoving collimated input, conformal mirror coordinate slope -2*t*k
z=s.exp(B)*(1-2*t*k*B)
assert s.simplify(z.subs(B,1/(2*t*k)))==0
chi=float(lambertw(.5).real)
assert abs(2*chi*np.exp(chi)-1)<1e-14
err=0.; count=0
for age in (.5,1.,3.):
 for h in (.1,.25,.5,1.,2.):
  for sign in (-1,1):
   kap=np.exp(sign*h)/age
   end=age*np.expm1(2*h)/2
   def rhs(l,y): return [y[1],-age**2/(age**2+2*age*l)**2*y[0]]
   out=solve_ivp(rhs,(0,end),[1,1/age-2*kap],method='DOP853',rtol=1e-12,atol=1e-14).y[0,-1]
   exact=np.exp(h)*(1-2*age*kap*h)
   err=max(err,abs(out-exact)); assert np.isclose(out,exact,rtol=1e-10,atol=1e-10); count+=1
print('PASS: 3 symbolic identities, Lambert root,',count,'ODE controls; max abs error',err)
print('chi, beta, redshift:',chi,np.tanh(chi),np.expm1(chi))
