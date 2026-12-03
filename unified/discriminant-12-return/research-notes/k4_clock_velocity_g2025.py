import sympy as s
import numpy as np
from scipy.integrate import quad
from fractions import Fraction as Q
n,k,r,p,E,a=s.symbols('n k r p E a',positive=True)
F=1-p/r; A=F**a
x=(n-k)/2; D=(n+k)/2
checks=[n/(n+k)-(1+x/D)/2,k/(n+k)-(1-x/D)/2,1-(k/(n+k))-n/(n+k),F.subs({r:D,p:k/2})-n/(n+k)]
v2=F*(E**2/A-1)
sliceB=1/F-A*((1-A)/(A*F))
checks += [sliceB-A/F, v2.subs({E:1,a:1})-p/r, (F*s.diff(s.log(A/F),r)/(2*r))-(a-1)*p/(2*r**3)]
beta=s.sqrt(p/r); gp=beta/F
checks += [1/F-F*gp**2-1, F*gp-beta, F+beta**2-1]
checks += [(1-x/D)/2-k/(n+k), (1+x/D)/2-n/(n+k)]
for i,c in enumerate(checks): assert s.simplify(c)==0,(i,c)
print('symbolic checks:',len(checks))
count=0
for i in range(1,65):
 for j in range(1,65):
  w=Q(i,i+j); v=Q(j,i+j); bh=Q(i-j,i+j)
  assert w+v==1 and w==(1+bh)/2 and v==(1-bh)/2
  count+=1
print('exact mesh cases:',count)
errs=[]
for aa in [.5,1,2]:
 for rr in np.geomspace(1.001,100,1000):
  f=1-1/rr; A0=f**aa; gp=np.sqrt((1-A0)/(A0*f)); b=1/f-A0*gp*gp
  errs.append(abs(b-A0/f))
print('3000 slice checks max abs residual:',max(errs))
for aa in [.5,1,2]:
 f=.5; A0=f**aa
 print('a',aa,'A',A0,'slice B',A0/f,'beta²',1-A0,'radial stiffness*p² at r=2',(aa-1)/16)
val=quad(lambda rr: np.sqrt(rr),2,8)[0]; target=2/3*(8**1.5-2**1.5)
print('PG fall time quadrature',val,'exact',target,'error',abs(val-target))
