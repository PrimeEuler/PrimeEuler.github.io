"""Exact paired secant product and AM-GM controls; no fit."""
import sympy as S
from itertools import product
h,b,m,y,d=S.symbols('h b m y D', real=True)
f=y*y-4*h*(b+m*y+h)
g=y*y-4*h*(h-b-m*y)
pa,pr=[S.Poly(p,y).nth(0) for p in (f,g)]
assert S.expand(pa+pr)==-8*h*h
assert S.expand(pr-pa)==8*h*b
qa,qr=[S.cancel(-p/(4*h*h)) for p in (pa,pr)]
assert S.simplify(qa+qr)==2
assert S.simplify(1-qa*qr-(b/h)**2)==0
assert S.simplify(qa.subs(b,h*(d*d-1)))==d*d
assert S.simplify(qr.subs(b,h*(d*d-1)))==2-d*d
count=0
for H,u,M in product([S.Rational(1,2),S.Rational(1,4)], [S.Rational(x,8) for x in range(-7,8)], [S.Rational(x,3) for x in range(-6,7)]):
    for p,q in [(f,pa),(g,pr)]:
        P=p.subs({h:H,b:H*u,m:M})
        roots=S.solve(P,y)
        assert len(roots)==2
        assert S.simplify(roots[0]*roots[1]-q.subs({h:H,b:H*u}))==0
        assert roots[0]*roots[1]<0
        count+=1
print('paired product identities, AM-GM deficit and D overlay: symbolic PASS')
print(count,'exact root-pair controls with opposite signs: PASS')
for n in (1,2,3,4,9):
    print('n',n,'q_A',S.Rational(1,n),'q_R',2-S.Rational(1,n),'deficit',(1-S.Rational(1,n))**2)
