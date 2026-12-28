"""Exact classification of the two sextic factors in the planar cancellation.
One is a genuine cyclic-six compact null; the other can make the chosen cofactor vanish."""
import sympy as S
from cone2959_planar_weak_mode import planar,r,t
C=planar();J3=C[[2,3,5],:]
v=S.Matrix([(-1)**i*S.factor(J3[:,[j for j in range(4) if j!=i]].det(method='domain-ge')) for i in range(4)])
f1=r**6-6*r**5+r**4+12*r**3+r*r-6*r+1
f2=r**6-10*r**5+9*r**4+4*r**3+9*r*r-10*r+1
tt=-(r**6-8*r**5+r**4+8*r**3+r*r-8*r+1)/(2*r*(r-1)*(r+1)*(1+r*r))
D=1+r*r
y=-2*r/D
assert S.cancel(2*f2/D**3-(2+3*y*y+10*y-6*y**3))==0
for j,f in enumerate((f1,f2),1):
 p=S.Poly(f,r,domain=S.QQ)
 # exact polynomial modular evaluation over algebraic quotient, invert denominators
 def mod(expr):
    a,b=S.fraction(S.cancel(expr));a=S.Poly(a,r,domain=S.QQ);b=S.Poly(b,r,domain=S.QQ)
    return (a*S.invert(b,p)).rem(p)
 V=[mod(z.subs(t,tt)) for z in v]
 print('factor',j,'cofactor nonzero components',[i for i,z in enumerate(V) if not z.is_zero],flush=True)
 # Check all six cancellation and whether roll survives; calculate gcd of all components.
 CC=C.subs(t,tt)
 CV=[mod((CC[i,:]*v.subs(t,tt))[0]) for i in range(8)]
 assert all(x.is_zero for x in CV[:6])
 gg=S.gcd_list([p.as_expr()]+[z.as_expr() for z in V])
 print('cofactor gcd with sextic',S.factor(gg),'roll residual gcd',S.factor(S.gcd_list([p.as_expr(),CV[6].as_expr(),CV[7].as_expr()])),flush=True)
 its=p.intervals(eps=S.Rational(1,10**9))
 print('r roots (0,1)',[(float(x[0][0]),float(x[0][1])) for x in its if 0<x[0][0]<1],flush=True)
 if j==1:
    assert S.degree(gg,r)==0 and S.degree(S.gcd_list([p.as_expr(),CV[6].as_expr(),CV[7].as_expr()]),r)==0
    assert p.count_roots(0,1)==2
    print('genuine cyclic-six nulls, both lifted by fourth roll; unnormalized tangent t finite',flush=True)
 else:
    assert all(z.is_zero for z in V)
    print('spurious for cofactor reduction: v identically zero modulo factor, not a cyclic rank conclusion',flush=True)
print('These are planar coincident-direction real linearized rank defects of three cyclic planes, not finite-separation global collisions.')
