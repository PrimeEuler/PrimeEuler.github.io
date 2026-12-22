"""Low-frequency elastodynamic correction, cross-tidal channel B.
c=1, manufactured weak time-dependent scalar metric. Spatial chart x=X+xi+w.
Nonrelativistic sheet with prescribed clamped coordinate circle, no prestress.
"""
import sympy as S
from cone2826_elastic_disk import A,B,C,U,V,X,Y,x,lam,mu,m,Rd,d,xi2d,w,stress,div,symgrad
from cone2821_proper_radial_support import proper,h,D,L,p,y,r
from cone2822_proper_clock_stencil import coef
F=S.Rational
H=S.Matrix([[0,1],[1,0]]);r2=x.dot(x);qform=x.dot(H*x)
w0=w.subs({A:0,B:1,C:0,U:0,V:0})
xi=xi2d.subs({A:0,B:1,C:0,U:0,V:0})
# w= w0 + (omega²+i gamma omega) w2mass + omega² w2chart + ...
# (-Navier)w2mass=m*w0, (-Navier)w2chart=m*xi.
aa,bb,cc=S.symbols('aa bb cc')
shapes=[(Rd**2-r2)*H*x,(Rd**2-r2)*r2*H*x,(Rd**2-r2)*qform*x]
ans=sum((a*z for a,z in zip((aa,bb,cc),shapes)),S.zeros(2,1))
def solve(rhs):
    e=div(stress(symgrad(ans)))+m*rhs
    eq=[z for c in e for z in S.Poly(c,X,Y).coeffs()]
    sol=S.solve(eq,[aa,bb,cc],dict=True)[0]
    result=ans.subs(sol).applyfunc(S.factor)
    assert (div(stress(symgrad(result)))+m*rhs).applyfunc(S.factor)==S.zeros(2,1)
    return result,{k:S.factor(v) for k,v in sol.items()}
wm,sm=solve(w0);wc,sc=solve(xi)
print('exact clamped omega² Navier coefficients, inertial load:',sm)
print('exact clamped omega² Navier coefficients, chart acceleration:',sc)
# Snapshot first variation at supports. All quantities per unit B.
P=S.Matrix([p,y]);Q=-P;S0=S.Matrix([L,y]);E=-S0;u=S.Matrix([-1,0]);v=-P/r
def at(w,x0):return w.subs(dict(zip(x,x0)),simultaneous=True)
def dt(w):return S.factor(u.dot(at(w,E)-at(w,S0))+(u-v).dot(at(w,P)-at(w,Q)))
q=S.symbols('q',positive=True)
def opoly(w):
    t=dt(w)
    assert S.factor(t+t.subs(D,-D))==0
    return S.Poly(S.cancel((1+D**2)*t/D).subs(D,S.sqrt(q)),q)
O0=opoly(w0);OM=opoly(wm);OC=opoly(wc)
w3=S.Matrix([[-1,3,-3,1]])/6;w2=S.Matrix([[2,-F(11,2),5,-F(3,2)]])
def old(poly):
    obs=S.Matrix([poly.eval(k) for k in (2,3,4,5)])
    return S.factor(3*(3*(w3*obs)[0]-(w2*obs)[0])/(16*h**3))
assert old(O0)==0
am=old(OM);ac=old(OC)
print('old estimator static mechanical cancellation',old(O0))
print('old estimator omega² leakage, mass:',am)
print('old estimator omega² leakage, chart:',ac)
assert am!=0
print('polynomial degrees',O0.degree(),OM.degree(),OC.degree())
# At chosen geometry exact coefficients and scaling with m/mu.
sub={lam:1,mu:1,Rd:8,L:5,h:F(1,2)}
print('geometry leakage coefficient mass,chart',S.factor(am.subs(sub)),S.factor(ac.subs(sub)))
# Six q samples recover degree<=5. Remove constant/linear nuisance and all
# three possible quintic displacement shapes (including cubic static shape).
Oref=proper.subs({A:0,B:1,C:0,U:0,V:0})
Oref=S.Poly(S.cancel((1+D**2)*Oref/D).subs(D,S.sqrt(q)),q)
qvals=tuple(range(2,8))
NS=S.Matrix([[S.S.One,k,*[opoly(z).as_expr().subs(q,k) for z in shapes]] for k in qvals])
# exact rational left annihilator: geometry only.
Ns=NS.subs(sub);ts=S.Matrix([Oref.eval(k) for k in qvals]).subs(sub)
rank=Ns.rank();inc=Ns.row_join(ts).rank()-rank
print('six-height conservative quintic support nuisance rank',rank,'cross-curvature increment',inc)
if inc:
    proj=next(v for v in Ns.T.nullspace() if (v.T*ts)[0]!=0)
    weights=(proj/((proj.T*ts)[0])).applyfunc(S.factor)
    assert weights.T*Ns==S.zeros(1,Ns.cols) and (weights.T*ts)[0]==1
    print('extended material-independent B estimator weights, q=2..7:',weights.T)
    print('exact omega² mass/chart cancellation',(weights.T*S.Matrix([OM.eval(k) for k in qvals]).subs(sub))[0].simplify(),(weights.T*S.Matrix([OC.eval(k) for k in qvals]).subs(sub))[0].simplify())
else:
    print('direct curvature column absorbed by quintic nuisance')
