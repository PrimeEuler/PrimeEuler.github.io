import sympy as S
from itertools import product
r,t,h,p,m,q,L=S.symbols('r t h p m q L', real=True)
x=[t,r,h,p]; f=1-2*m/r+q*q/r**2-L*r*r/3
g=S.diag(-f,1/f,r*r,r*r*S.sin(h)**2); gi=g.inv(); I=range(4)
G={(a,b,c):S.simplify(sum(gi[a,d]*(S.diff(g[d,b],x[c])+S.diff(g[d,c],x[b])-S.diff(g[b,c],x[d]))/2 for d in I)) for a,b,c in product(I,repeat=3)}
scale=[1/S.sqrt(f),S.sqrt(f),1/r,1/(r*S.sin(h))]
R={}
for a,b,c,d in product(I,repeat=4):
 v=S.diff(G[a,d,b],x[c])-S.diff(G[a,c,b],x[d])+sum(G[a,c,e]*G[e,d,b]-G[a,d,e]*G[e,c,b] for e in I)
 v=S.simplify(g[a,a]*v*scale[a]*scale[b]*scale[c]*scale[d])
 if v!=0:R[a,b,c,d]=v
u,v=S.symbols('u v',real=True); k=[1,u,0,v]; screen=[[0,v,0,-u],[0,0,1,0]]
def proj(a,b):
 return S.factor(sum(val*screen[a][i]*k[j]*screen[b][l]*k[n] for (i,j,l,n),val in R.items()))
A=q*q/r**4; W=3*(m/r**3-q*q/r**4)
for i,j in product(range(2),repeat=2):
 expected=v*v*([A-W,A+W][i] if i==j else 0)
 residual=S.Poly(S.together(proj(i,j)-expected).as_numer_denom()[0],u)
 assert S.simplify(S.rem(residual.as_expr(),u*u+v*v-1,u))==0
print('4/4 full coordinate Riemann screen projections passed; nonzero components',len(R))
ric=S.simplify(sum((-1 if i==0 else 1)*val*k[j]*k[n] for (i,j,l,n),val in R.items() if i==l))
assert S.simplify(S.rem(S.together(ric-2*A*v*v).as_numer_denom()[0],u*u+v*v-1,u))==0
print('Ricci contraction passed')
b,J=S.symbols('b J', real=True)
B=A/W
assert S.simplify(B-q*q/(3*(m*r-q*q)))==0
assert S.simplify(S.diff(B,r)+m*q*q/(3*(m*r-q*q)**2))==0
assert S.simplify((A-W).subs(r,4*q*q/(3*m)))==0
assert S.simplify((A+W).subs(r,2*q*q/(3*m)))==0
assert S.simplify((B/(1+3*B))-q*q/(3*m*r))==0
print('5/5 ratio, gradient, stiffness zeros and inversion checks passed')
