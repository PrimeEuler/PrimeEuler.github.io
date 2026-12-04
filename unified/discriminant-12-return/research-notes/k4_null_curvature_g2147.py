import sympy as s
import numpy as np
r,p,g=s.symbols('r p g', positive=True)
F=1-p/r
# exterior r>p; A=F**g, logarithmic lapse derivative
h=g*s.diff(F,r)/F/2
Ktr=s.simplify(F*(s.diff(h,r)+h*h)+s.diff(F,r)*h/2)
Ktt=s.simplify(F*h/r)
Krt=-s.diff(F,r)/(2*r)
Kaa=(1-F)/r**2
null=s.simplify(2*(Ktt+Krt))
assert s.simplify(null-(g-1)*p/r**3)==0
assert s.simplify(Ktr.subs(g,1)+p/r**3)==0
assert s.simplify(Ktt.subs(g,1)-p/(2*r**3))==0
assert s.simplify(Krt+p/(2*r**3))==0
assert s.simplify(Kaa-p/r**3)==0
assert s.simplify(Ktr.subs(g,1)+2*Ktt.subs(g,1))==0
assert s.simplify(Ktr-Ktr.subs(g,1)-(g-1)*(-p/r**3+g*p*p/(4*r**4*F)))==0
print('7 exact curvature identities passed')
fn=s.lambdify((r,p,g),[Ktr,Ktt,Krt,Kaa,null],'numpy')
err=0.; count=0
for R in [1.01,1.1,2,4,8,32,128]:
 for gamma in [0,.5,1,1.5,2]:
  a,b,d,e,n=fn(R,1,gamma)
  err=max(err,abs(n*R**3-(gamma-1)))
  assert abs(n*R**3-(gamma-1))<1e-12
  if gamma==1: assert abs((a+2*b)*R**3)<1e-12
  count+=1
print(count,'curvature controls; maximum normalized residual',err)
