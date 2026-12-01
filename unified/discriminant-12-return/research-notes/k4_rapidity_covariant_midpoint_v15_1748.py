import sympy as s
from fractions import Fraction as F
T,X,h,c,b=s.symbols('T X h c b', real=True)
Y2=[T*T-(X+sign*h)**2 for sign in [-1,1]]
Tp=[c*T+b*(X+sign*h) for sign in [-1,1]]
Xp=[b*T+c*(X+sign*h) for sign in [-1,1]]
mean=lambda z:sum(z)/2
var=lambda z:s.expand(mean([(v-mean(z))**2 for v in z]))
red=lambda z:s.rem(s.expand(z),c*c-b*b-1,c).expand()
assert red(mean(Tp)**2-mean(Xp)**2-mean(Y2)-h*h)==0
assert red(var(Xp)-var(Tp)-h*h)==0
assert s.expand(mean([(t-mean(Tp))*(x-mean(Xp)) for t,x in zip(Tp,Xp)])-b*c*h*h)==0
for t,x,y in zip(Tp,Xp,Y2):assert red(t*t-x*x-y)==0
# Regrid at the boosted mean: same quadratic observable but distinct endpoints.
regrid=[mean(Tp)**2-(mean(Xp)+sign*h)**2 for sign in [-1,1]]
assert red(mean(regrid)-mean(Y2))==0
assert red((regrid[1]-regrid[0])+4*h*mean(Xp))==0
count=0; forbidden=0
for step in [F(1,2),F(1,4)]:
 for t in range(1,9):
  for k in range(-2*t+1,2*t):
   x=F(k,2)
   for r in [F(1,3),F(1,2),F(1),F(2),F(3)]:
    cc=(r+1/r)/2; bb=(r-1/r)/2
    yy=[t*t-(x+sign*step)**2 for sign in [-1,1]]
    tt=[cc*t+bb*(x+sign*step) for sign in [-1,1]]
    xx=[bb*t+cc*(x+sign*step) for sign in [-1,1]]
    assert all(a*a-d*d==e for a,d,e in zip(tt,xx,yy))
    mt,mx=mean(tt),mean(xx)
    assert mt*mt-mx*mx-mean(yy)==step*step
    assert var(xx)-var(tt)==step*step
    rr=[mt*mt-(mx+sign*step)**2 for sign in [-1,1]]
    assert mean(rr)==mean(yy)
    forbidden+=int(min(rr)<0)
    count+=1
print('PASS symbolic null incidence, covariance, invariant and regrid average')
print('PASS',count,'exact rational transported pairs;',forbidden,'fixed-time regrids have negative squared amplitude')
