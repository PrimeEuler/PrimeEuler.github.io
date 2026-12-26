"""Centered higher phase moments and exact highest odd degree ladder."""
import sympy as s
from cone2873_first_moment import D,l,x,y,z,e,k,E,P,U,r,a,moments
from cone2854_inverse_map import high
from cone2866_direction_polynomial import reduce
G=(l,D,x,y,z,*e)
def segment_polys():
    K=r+k.dot(P);X=-l*P;u=6+r*l-k.dot(X)-12
    aa=(1-l)*(2*K*z*X.dot(E*P)-K*K*(E*X)[2])
    bb=(1-l)*K*K*z*(-X.dot(E*X))/2
    X=-P+a*l*U;u2=6+r+a*l-k.dot(X)-12;sig=1-k.dot(U)
    aa2=-a*a*l*(-2*sig*z*X.dot(E*U)-sig**2*(E*X)[2])
    bb2=-a*a*l*sig**2*z*(-X.dot(E*X))/2
    return [tuple(s.Poly(v,*G) for v in q) for q in ((aa,bb,u),(aa2,bb2,u2))]
def moment(n,segments=None):
    if segments is None:segments=segment_polys()
    ans=s.Poly(0,*G)
    for aa,bb,u in segments:
        ans+=aa*u**n
        if n:ans+=n*bb*u**(n-1)
    out={}
    for (j,*m),c in ans.terms():out[tuple(m)]=out.get(tuple(m),0)+c/s.Integer(j+1)
    return s.Poly.from_dict(out,G[1:])
if __name__=='__main__':
    seg=segment_polys();f0,f1=moments()
    assert (moment(0,seg)-f0).is_zero and (moment(1,seg)-(f1-12*f0)).is_zero
    _,H5=high(k,E)
    for n in range(5):
        p=moment(n,seg);j=5+2*n
        c=s.Poly(p.as_expr(),D).coeff_monomial(D**j)
        ratio=s.cancel(c/((1+x)**n*H5))
        print('moment',n,'degree',p.degree(D),'highest odd ratio',s.factor(ratio),flush=True)
        assert ratio.is_Rational
