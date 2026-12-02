import sympy as s
import numpy as np
from scipy.integrate import quad
x,R,b=s.symbols('x R b', real=True, positive=True)
N=1/s.cosh(x)
L=R*N**b
K=-2*(s.diff(N,x,2)-s.diff(N,x)*s.diff(L,x)/L)/(N*L**2)
assert s.simplify(K-2*(1+(b-2)*s.tanh(x)**2)/L**2)==0
assert s.simplify(K.subs(b,1)-2/R**2)==0
assert s.simplify(s.diff(R*s.sinh(x),x)-R/N)==0
assert s.simplify(s.diff(R*x,x)-(L/N).subs(b,1))==0
E,m,a=s.symbols('E m a', positive=True)
z=s.symbols('z', nonnegative=True)
J=2*s.integrate(s.sqrt(2*m*(E-m*a*z)),(z,0,E/(m*a)))
assert s.simplify(J-4*s.sqrt(2)*E**s.Rational(3,2)/(3*a*s.sqrt(m)))==0
errs=[]
for r in [.25,.5,1,2,4]:
 for beta in [.1,.25,.5,.75,.9]:
  chi=np.arctanh(beta)
  for b0 in [0,1]:
   radar=quad(lambda t:r/np.cosh(t)**(b0-1),0,chi,epsabs=1e-12)[0]
   exact=r*(np.sinh(chi) if b0==0 else chi)
   errs.append(abs(radar-exact));assert abs(radar-exact)<1e-11
print('5 symbolic assertions; 50 radar quadratures; max abs error',max(errs))
for beta in [.25,.5,.75,.9]:
 chi=np.arctanh(beta); n=np.sqrt(1-beta**2)
 print(f'beta={beta:.2f} chi={chi:.12f} intrinsic radar/R={np.sinh(chi):.12f} dS radar/R={chi:.12f} ratio={np.sinh(chi)/chi:.12f} intrinsic R2={2*(1-2*beta**2):.12f} dS R2=2 intrinsic aR/c2={-beta:.12f} dS aR/c2={-beta/n:.12f}')
