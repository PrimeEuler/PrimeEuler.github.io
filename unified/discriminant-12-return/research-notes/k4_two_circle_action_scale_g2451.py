import sympy as s
from fractions import Fraction as F
n,h,c,L,G,eps=s.symbols('n h c L G eps',positive=True)
chi,ell=s.symbols('chi ell',real=True)
R=s.sqrt(n); T=R*s.cosh(chi); X=R*s.sinh(chi)
M=eps*R/c**2; E=eps*T; P=eps*X/c
assert s.simplify(E**2-c**2*P**2-M**2*c**4)==0
assert s.simplify(E-M*c**2-eps*R*(s.cosh(chi)-1))==0
assert s.simplify(s.diff(E, P) if False else s.diff(E,chi)/s.diff(P,chi)-c*s.tanh(chi))==0
V=eps*R*(s.cosh(ell/(L*R))-1)
assert s.simplify(s.diff(V,ell,2).subs(ell,0)-eps/(L**2*R))==0
r=L*R; rq=h/(M*c); rg=G*M/c**2
assert s.simplify((M*c*r).subs(eps,h*c/L)-n*h)==0
assert s.simplify((r/rq).subs(eps,h*c/L)-n)==0
assert s.simplify((rg/r).subs(eps,h*c/L)-G*h/(c**3*L**2))==0
assert s.simplify(rg.subs({eps:h*c/L,G:c**3*L**2/h})-r)==0
assert s.simplify(rq.subs(eps,h*c/L)-L/R)==0
assert s.simplify((R*s.cosh(s.log(n)/2)).rewrite(s.exp)-(n+1)/2)==0
for i in range(1,101):
    # exact squared radii and terminal velocity
    b=F(i-1,i+1); N2=F(4*i,(i+1)**2)
    assert b*b+N2==1
    assert F(i,1)/F(i+1,2)**2==N2
    assert F((i-1)**2,4*i)==b*b/N2
print('PASS: 10 symbolic assertions; 300 rational terminal controls')
