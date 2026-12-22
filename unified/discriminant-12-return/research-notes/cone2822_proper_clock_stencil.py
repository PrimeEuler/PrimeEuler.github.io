"""Same-clock roundtrip curvature stencil; exact sample quotient and calibration."""
import sympy as S
from cone2821_proper_radial_support import proper,normal,iso,h,L,D,A,B,C,U,V,T0
from cone2812_mirror_response import M,f,g
q=S.symbols('q',positive=True)
def coef(expr):
    E=S.Poly(S.cancel((1+D**2)*(expr+expr.subs(D,-D))/2).subs(D,S.sqrt(q)),q)
    O=S.Poly(S.cancel((1+D**2)*(expr-expr.subs(D,-D))/(2*D)).subs(D,S.sqrt(q)),q)
    return S.Matrix([E.nth(2),E.nth(3),O.nth(2),O.nth(3)])
K0=coef(iso).jacobian([A,B,C])
KN=coef(normal).jacobian([A,B,C])
KP=coef(proper).jacobian([A,B,C])
for label,K in [('isotropic',K0),('normal coordinate',KN),('proper half-trip',KP)]:
    ev=K[:2,:].extract([0,1],[0,2])
    print(label,'high coefficient matrix',K.applyfunc(S.factor),'even determinant',S.factor(ev.det()))
    assert S.simplify(K[2,1]+5*K[3,1])==0
assert S.factor(KN[:2,:].extract([0,1],[0,2]).det()-8*h**5*(5*h-2*L)/9)==0
assert S.factor(KP[:2,:].extract([0,1],[0,2]).det()+8*h**5*(h+5*L)/9)==0
assert coef(proper).jacobian([U,V])==S.zeros(4,2)
K=KP.extract([0,1,3],[0,1,2])
I=(h*h*K.inv()).applyfunc(S.factor)
print('proper-half-trip dimensionless inverse on e2,e3,o3',I)
print('old estimator applied to new proper data (dimensionless cross-talk)',(K0.extract([0,1,3],[0,1,2]).inv()*K).applyfunc(S.factor))
# Exact rank and recovery on q=2,3,4,5 (same stencil as G2820).
w3=S.Matrix([[-1,3,-3,1]])/6;w2=S.Matrix([[2,-S.Rational(11,2),5,-S.Rational(3,2)]])
p=S.Matrix([S.Rational(1,7),-S.Rational(2,11),S.Rational(3,13),S.Rational(2,17),-S.Rational(3,19)])
n=S.Matrix([S.Rational(i-5,101) for i in range(10)])
expr=(proper.subs({h:S.Rational(1,2),L:5})).subs(dict(zip([A,B,C,U,V],p)))
expr+=(M[3,:].subs({f:S.Rational(1,2),g:S.Rational(1,2)})*n)[0]+S.Rational(7,23)
EE=[];OO=[]
for qi in (2,3,4,5):
    d=S.sqrt(qi);a=expr.subs(D,d);b=expr.subs(D,-d)
    EE.append(S.simplify((qi+1)*(a+b)/2));OO.append(S.simplify((qi+1)*(a-b)/(2*d)))
c=S.Matrix([(w2*S.Matrix(EE))[0],(w3*S.Matrix(EE))[0],(w3*S.Matrix(OO))[0]])
got=(I.subs({h:S.Rational(1,2),L:5})*c).applyfunc(S.simplify)
assert got==p[:3,:]/4
assert S.simplify((w2*S.Matrix(OO))[0]+5*c[2])==0
print('exact dimensionless injection/recovery incl 10 flat nuisances, 2 gradients and clock bias:',got.T)
