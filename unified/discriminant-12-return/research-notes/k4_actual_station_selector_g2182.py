import sympy as s
from fractions import Fraction as F
import numpy as np
T,m=s.symbols('T m',real=True)
a,b,c,d=T+m+s.Rational(1,2),T-m-s.Rational(1,2),T+m-s.Rational(1,2),T-m+s.Rational(1,2)
assert s.Matrix([a+b-c-d,a-b+c-d,a-b-c+d])==s.Matrix([0,4*m,2])
assert s.expand(a*b-c*d)==-2*m
assert s.expand((a*b+c*d)/2-(T*T-m*m-s.Rational(1,4)))==0
H=s.Matrix([[0,2,4*m],[2,0,0],[4*m,0,0]])/16
assert s.factor(H.charpoly().as_expr())==s.factor(s.Symbol('lambda')*(s.Symbol('lambda')**2-(4*m*m+1)/64))
assert s.simplify((T*T-m*m)-a*b)==m+s.Rational(1,4)
assert s.simplify((T*T-m*m)-c*d)==-m+s.Rational(1,4)
count=equal=zero=0; err=0.
for n in range(1,129):
 t=F(n+1,2)
 for k in range(n+1):
  v=F(n,2)-k
  factors=[t+v+F(1,2),t-v-F(1,2),t+v-F(1,2),t-v+F(1,2)]
  a,b,c,d=factors; assert min(factors)>=0
  wp=a*b; wm=c*d; wg=t*t-v*v
  assert (wp+wm)/2==wg-F(1,4)
  assert (wp==wm)==(v==0)
  assert wg!=wp and wg!=wm
  if wp==wm: equal+=1
  if min(factors)==0: zero+=1; continue
  M=np.array([[0,2,4*float(v)],[2,0,0],[4*float(v),0,0]])/16
  e=np.linalg.eigvalsh(M); target=np.sqrt(4*float(v)**2+1)/8
  err=max(err,max(abs(e-np.array([-target,0,target]))));count+=1
assert err<1e-12
print('6 symbolic checks; positive factor states',count,'boundary states',zero,'equal products',equal,'max eigen residual',err)
