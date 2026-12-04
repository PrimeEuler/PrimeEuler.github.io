import sympy as s
from fractions import Fraction as Q
import numpy as np
r,p,d=s.symbols('r p d',positive=True)
F=1-p/r; A=1-p/(r-d)
N=s.factor(F/r*(s.diff(A,r)/A-s.diff(F,r)/F))
B=s.factor(N/(p/r**3))
assert s.simplify(B-d*(2*r-p-d)/((r-d)*(r-p-d)))==0
assert s.simplify(s.diff(B,d).subs(d,0)-(2*r-p)/(r*(r-p)))==0
assert s.simplify(N.subs(d,0))==0
# exact shifted parabola slope and induced radial factor
Y2=4*p*(r-p-d)
assert s.simplify(1/(1+s.diff(Y2,r)**2/(4*Y2))-A)==0
count=0
for k in range(1,129):
 K=Q(2*k+1,2); P=K/2; D=1/(8*K)
 assert 4*P*D==Q(1,4)
 for R in [Q(3,2),Q(2),Q(4),Q(8),Q(32)]:
  x=P*R
  v=x*(x-P)/((x-D)*(x-P-D))-1
  assert v==D*(2*x-P-D)/((x-D)*(x-P-D)) and v>0
  count+=1
print('4 symbolic checks;',count,'exact positive residual controls')
for k in [1,2,4,8,16]:
 P=(k+.5)/2; D=1/(16*P); R=4; x=P*R
 print(k,'delta/p',D/P,'normalized residual',float(B.subs({r:x,p:P,d:D})))
