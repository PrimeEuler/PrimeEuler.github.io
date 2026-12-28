"""Exact compact first-moment norm identity and bandwidth corollaries."""
import sympy as S
from fractions import Fraction as F
from cone2859_frequency_certificate import gA,gB
# Parallelogram identity entrywise, with compact blocks U=(A+B)/2, V=(A-B)/(2s).
a,b,s,c=S.symbols('a b s c', real=True)
U=(a+b)/2;V=(a-b)/(2*s)
assert S.expand(U**2+s*s*V**2-(a*a+b*b)/2)==0
assert S.cancel((U**2+V**2-((a*a+b*b)/2+(1-s*s)*V**2)))==0
# Along midpoint arc, ||V||F <= D alpha/sin(alpha), alpha cot(alpha)<=1.
# Hence ||[U,V]||_F² <= M² + D², including diagonal and antipodal limits.
M=F(61,20);D=F(63,10);A=F(7)
assert M*M+D*D<A*A
B=129600
# exact static contrast row squares, rolled even divided by 2.
assert min(gA/2,gB)>S.Rational(1,31)**2
def test(gamma,w):
 g=gamma/31
 loss=(A*w+B*w*w)/g
 return loss,g-A*w-B*w*w
for gamma,w in [(F(1,40000),F(57,10**9)),(F(1,10000),F(228,10**9)),(F(1,10000),F(45,10**8))]:
 loss,g=test(gamma,w)
 print('gamma',gamma,'omega',float(w),'loss',float(loss),'retention',float(1-loss),'weighted pair gain',float(g))
 assert loss<1
 if w<F(3,10**7):assert loss<F(1,2)
print('first moment constant',A,'square slack',A*A-M*M-D*D)
print('target fourfold floor: half-band ratio relative G2936',float(F(228,10**9)/F(36,10**9)))
print('target result conditional on full chart closure; unconditional with audited gamma=1/40000')
