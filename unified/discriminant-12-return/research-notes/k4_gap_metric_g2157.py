import sympy as s
import numpy as np
from scipy.integrate import quad
h,d,x=s.symbols('h d x',positive=True)
r=(h*h/d-d)/2; t=(h*h/d+d)/2
assert s.simplify(t*t-r*r-h*h)==0
assert s.simplify(s.diff(r,d)**2-s.diff(t,d)**2-h*h/d**2)==0
F=1+r*r/h**2
assert s.simplify(s.diff(r,d)**2/F-h*h/d**2)==0
z=s.symbols('z',positive=True)
assert s.simplify(-s.diff(1+z*z/h**2,z)/(2*z)+1/h**2)==0
# Fixed longitudinal slice: T^2 = X^2 + Y^2, R^2 = Y^2-h^2.
y=s.symbols('y',positive=True)
coef=y*y/(y*y-h*h)-y*y/(x*x+y*y)
assert s.simplify(coef-y*y*(x*x+h*h)/((y*y-h*h)*(x*x+y*y)))==0
err=0.; count=0; sliceerr=0.
for n in range(1,129):
 T=(n+1)/2; H=.5; C=np.sqrt(T*T-H*H); D=H*H/(T+C)
 for k in range(n+1):
  X=n/2-k; Y=np.sqrt(T*T-X*X); R=np.sqrt(Y*Y-H*H); delta=H*H/(Y+R)
  assert delta>=D-1e-15
  eta=np.arccosh(Y/H); xi=np.arccosh(T/H)
  err=max(err,abs(delta-H*np.exp(-eta)),abs(D-H*np.exp(-xi)))
  # actual line element along X constant, using eta parameter
  lhs=H**2*np.cosh(eta)**2-(H**2*np.cosh(eta)*np.sinh(eta)/T)**2
  rhs=H**2*np.cosh(eta)**2*(X*X+H*H)/T**2
  sliceerr=max(sliceerr,abs(lhs-rhs)/rhs)
  count+=1
assert err<1e-12 and sliceerr<1e-10
for a,b in [(0.,.5),(.5,2.),(2.,8.),(8.,64.)]:
 L=quad(lambda R:1/np.sqrt(1+R*R/.25),a,b)[0]
 D=lambda R:.25/(np.hypot(R,.5)+R)
 assert abs(L-.5*np.log(D(a)/D(b)))<1e-12
 print('radial stations',a,b,'length',L)
print('5 symbolic identities;',count,'states; offset residual',err,'slice relative residual',sliceerr,'4 integral controls')
