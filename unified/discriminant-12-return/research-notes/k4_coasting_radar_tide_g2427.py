import sympy as s
from fractions import Fraction
import numpy as np
t,x=s.symbols('tau chi',positive=True)
T=t*s.cosh(x); R=t*s.sinh(x)
J=s.Matrix([T,R]).jacobian([t,x]); assert s.simplify(J.T*s.diag(-1,1)*J-s.diag(-1,t*t))==s.zeros(2)
assert s.simplify((t*s.exp(x)+t*s.exp(-x))/2-T).rewrite(s.exp).simplify()==0
assert s.simplify((t*s.exp(x)-t*s.exp(-x))/2-R).rewrite(s.exp).simplify()==0
assert s.simplify(R/T-s.tanh(x))==0
assert s.simplify(t/T-1/s.cosh(x))==0
# tetrad Riemann of flat FLRW a=tau: temporal components zero, spatial constant sectional H².
b=s.symbols('beta',real=True); g=1/s.sqrt(1-b*b)
from itertools import product
eta=s.diag(-1,1,1,1)
K=s.zeros(4); K[1,1]=K[2,2]=K[3,3]=1/t**2
L=s.eye(4); L[0,0]=L[1,1]=g; L[0,1]=L[1,0]=g*b
# R_abcd=(spatial projector_ac projector_bd - ad bc)/tau²
P=s.diag(0,1,1,1); Q=L.T*P*L
E=s.Matrix(3,3,lambda i,j:s.simplify((Q[0,0]*Q[i+1,j+1]-Q[0,j+1]*Q[i+1,0])/t**2))
assert s.simplify(E-s.diag(0,b*b/(1-b*b)/t**2,b*b/(1-b*b)/t**2))==s.zeros(3)
for B in [s.Rational(1,4),s.Rational(1,2)]:
 print('beta',B,'N',s.sqrt(1-B*B),'tau² Etrans',s.simplify(t*t*E[1,1].subs(b,B)),'T² Etrans',s.simplify(t*t*E[1,1].subs(b,B)/(1-B*B)))
# Null travel times and radar/areal distance checks.
for chi in [.01,.2,.5,1.,2.]:
 for tau in [1.,3.,10.]:
  em=tau*np.exp(-chi); rec=tau*np.exp(chi); radar=(rec-em)/2
  assert abs(np.log(tau/em)-chi)<1e-12 and abs(np.log(rec/tau)-chi)<1e-12
  assert abs(radar-tau*np.sinh(chi))<1e-12
  assert abs(tau/((rec+em)/2)-1/np.cosh(chi))<1e-12
print('PASS')
