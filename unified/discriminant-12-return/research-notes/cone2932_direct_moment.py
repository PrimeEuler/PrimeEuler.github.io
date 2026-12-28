"""Exact projected first moment and uniform TT angular derivative bounds."""
import sympy as S
from cone2873_first_moment import moments,gram,D,x,y,z,e,ceil_sqrt
from fractions import Fraction
from math import isqrt
ks=(x,y,z);k=S.Matrix(ks)
pairs=[(0,0),(0,1),(1,1),(0,2),(1,2)]
E=S.Matrix([[e[0],e[1],e[3]],[e[1],e[2],e[4]],[e[3],e[4],-e[0]-e[2]]])
P=S.eye(3)-k*k.T
G=S.Matrix(5,5,lambda a,b: P[pairs[a][0],pairs[b][0]]*P[pairs[a][1],pairs[b][1]]+P[pairs[a][0],pairs[b][1]]*P[pairs[a][1],pairs[b][0]]-P[pairs[a][0],pairs[a][1]]*P[pairs[b][0],pairs[b][1]])
def row(p):return S.Matrix([[S.expand(p).coeff(v) for v in e]])
def reduce(p):
    return S.Poly(S.rem(S.expand(p),z*z+x*x+y*y-1,z),*ks)
def contract(r):
    return reduce((r*G*r.T)[0])
def angular(r,j):
    a=S.eye(3)[:,j];J=S.Matrix([[0,-a[2],a[1]],[a[2],0,-a[0]],[-a[1],a[0],0]])
    dk=J*k;dE=J*E-E*J
    u=(r*S.Matrix(e))[0]
    return row(sum(S.diff(u,v)*dv for v,dv in zip(ks,dk))+sum(S.diff(u,v)*dE[i,l] for v,(i,l) in zip(e,pairs)))
def monom_upper(p):
    # On unit sphere product bound squared = prod (a_i/n)^a_i.
    # ceil_sqrt at 10^-10 yields rigorous rational upper.
    ans=0
    for a,b in p.terms():
        n=sum(a);r=S.prod(S.Rational(i,n)**i for i in a if i) if n else S.Integer(1)
        ans+=abs(b)*ceil_sqrt(r,10**10)
    return ans
def main():
    f0,f1=moments();f=f1-12*f0;n=f.degree(D);W=gram(n)
    rows=[]
    for i in (4,5):
        def project(poly):
            return S.expand(12*sum(W[i,j]*S.Poly(poly.as_expr(),D).coeff_monomial(D**j) for j in range(n+1))/W[i,i])
        h=project(f);assert S.expand(project(f0)-12*S.Poly(f0.as_expr(),D).coeff_monomial(D**i))==0
        rows.append(row(h))
    for i,r in zip((4,5),rows):
        pp=contract(r);dd=sum((contract(angular(r,j)).as_expr() for j in range(3)),S.Integer(0));dd=reduce(dd)
        print('row',i,'terms',len(pp.terms()),len(dd.terms()),flush=True)
        print('square bounds',float(monom_upper(pp)),float(monom_upper(dd)),flush=True)
        print('norm bounds',ceil_sqrt(monom_upper(pp)),ceil_sqrt(monom_upper(dd)),flush=True)
    return rows
if __name__=='__main__':main()
