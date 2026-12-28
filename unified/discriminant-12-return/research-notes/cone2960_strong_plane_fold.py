"""Exact weak-mode origin: strong y/z two-plane square block and its fold."""
import sympy as S
from cone2959_planar_weak_mode import raw,planar,r,t,e
x,y=S.symbols('x y',real=True)
k=S.Matrix([x,y,0]);p=S.Matrix([-y,x,0]);q=S.Matrix([0,0,1]);d=t*p+q
def red(a):return S.rem(S.expand(a),x*x+y*y-1,x)
Es=[p*p.T-q*q.T,p*q.T+q*p.T]
A=[];B=[]
for E in Es:
    Ed=-(k*(E*d).T+(E*d)*k.T)
    A.append(raw(k,E).applyfunc(red))
    B.append(raw(k+e*d,E+e*Ed).diff(e).subs(e,0).applyfunc(red))
C=S.Matrix.hstack(*A,*B)
J=C[2:6,:]
det=red(J.det(method='domain-ge'))
print('strong block det reduced modulo x²+y²=1:',S.factor(det),flush=True)
print('strong block quadratic coefficients', [S.factor(S.Poly(det,t).coeff_monomial(t**i)) for i in (0,1,2)],flush=True)
sub={x:(r*r-1)/(r*r+1),y:-2*r/(r*r+1)}
Cr=planar();assert S.cancel(det.subs(sub,simultaneous=True)-Cr[2:6,:].det(method='domain-ge'))==0
P=S.Poly(det,t);a,b,c=[P.coeff_monomial(t**i) for i in (2,1,0)]
disc=red(b*b-4*a*c);print('strong discriminant reduced',S.factor(disc),flush=True)
disc_r=S.factor(disc.subs(sub,simultaneous=True));print('strong discriminant rational',disc_r,flush=True)
num=S.fraction(disc_r)[0];g=S.Poly(num,r);iv=g.intervals(eps=S.Rational(1,10**12))
print('real isolated positive roots in r∈(0,1/4):',[q for q in iv if 0<q[0][0]<S.Rational(1,4)],flush=True)
for val in (S.Rational(8,100),S.Rational(9,100),S.Rational(1,10)):
 print('r',val,'disc sign',S.sign(disc_r.subs(r,val)),flush=True)
# Exact nonzero rank-three minor on a small rational rectangle around observed branch.
# derive 3-row null vector via cofactors for rows 2,3,5; fourth row 4 tests its determinant.
J3=Cr[[2,3,5],:]
v=S.Matrix([(-1)**i*S.factor(J3[:,[j for j in range(4) if j!=i]].det(method='domain-ge')) for i in range(4)])
print('strong three-row cofactor vector factored',list(map(S.factor,v)),flush=True)
assert all(S.cancel(z)==0 for z in J3*v)
print('remaining strong row residual equals signed determinant?',S.factor((Cr[4,:]*v)[0]/Cr[2:6,:].det(method='domain-ge')),flush=True)
print('x-axis original/rolled odd residual factored')
for i in (1,7):print(i,S.factor((Cr[i,:]*v)[0]),flush=True)
