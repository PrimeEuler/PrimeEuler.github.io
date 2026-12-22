"""Proper roundtrip timing on elastic disk; known/unknown material response."""
import sympy as S
from cone2826_elastic_disk import A,B,C,U,V,X,Y,x,wfree,dd,bb,jj,d,b,j,lam,mu,m,Rd
from cone2821_proper_radial_support import proper,h,D,L,p,y,r,T0
from cone2822_proper_clock_stencil import coef,KP
P=S.Matrix([p,y]);Q=-P;S0=S.Matrix([L,y]);E=-S0
u=S.Matrix([-1,0]);v=-P/r
def at(w,x0):return w.subs(dict(zip(x,x0)),simultaneous=True)
elastic=S.factor(u.dot(at(wfree,E)-at(wfree,S0))+(u-v).dot(at(wfree,P)-at(wfree,Q)))
assert S.simplify(elastic.subs({A:0,B:0,C:0}))==0
T=S.factor(proper+elastic)
K=coef(T).jacobian([A,B,C]).applyfunc(S.factor)
print('elastic correction high coefficients',(K-KP).applyfunc(S.factor))
print('total high coeff matrix',K)
even=S.factor(K.extract([0,1],[0,2]).det())
print('even determinant',even)
print('odd coefficients',K[2,1],K[3,1])
print('odd two-coefficient ratio identity o2+5o3:',S.factor(K[2,1]+5*K[3,1]))
# uniform gradient, disk radius independence of high timing response
assert coef(T).jacobian([U,V])==S.zeros(4,2)
assert K.diff(Rd)==S.zeros(4,3)
# dimensionless physical material ratios l=lam/mu, n=m/mu, ell=L/h.
l,n,ell=S.symbols('l n ell',real=True)
phys={dd:n/(4*(l+3)),bb:(n/2+(l-1)/3)/(8*(l+2))}
de=S.factor(even.subs(phys).subs(L,ell*h)/h**6)
ob=S.factor(K[3,1].subs(phys)/h**3)
print('physical even determinant / h^6',de)
print('physical odd cubic / h^3',ob)
# exact parameter examples: known material; do not assert universal rank.
for lv,nv,lvh in [(1,10,10),(1,1000,10),(0,10,10),(-S.Rational(1,2),10,10),(1,1,10),(1,10,5)]:
    E=K.subs(phys).subs({l:lv,n:nv,L:lvh*h,h:S.Rational(1,2)})
    print('known material ratios lam/mu,m/mu,L/h',lv,nv,lvh,'rank',E.rank())
# Conservative unknown support: dHdev and b trH treated as independent products
T_d=coef(S.diff(elastic,dd));T_b=coef(S.diff(elastic,bb))
N=S.Matrix.hstack(T_d.diff(A),T_d.diff(B),T_b.diff(A))
assert T_d.diff(C)==-T_d.diff(A) and T_b.diff(B)==S.zeros(4,1) and T_b.diff(C)==T_b.diff(A)
sample={L:5,h:S.Rational(1,2)}
Nn=N.subs(sample);Kn=KP.subs(sample)
print('independent elastic-product nuisance rank',Nn.rank(),'curvature quotient timing rank',Nn.row_join(Kn).rank()-Nn.rank())
