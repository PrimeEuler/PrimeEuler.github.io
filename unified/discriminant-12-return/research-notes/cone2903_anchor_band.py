"""Explicit exact (very conservative) four-plane single-source bandwidth.
Anchor is real linearly polarized at (u,v,a,b)=(2/7,-1/3,2,3).
Compare to ALL complex TT states; not uniform across anchors.
"""
import sympy as s
from math import factorial
from fractions import Fraction as F
from cone2899_static_quartic import u,v,D,static_reduced
def norm(poly):
    p=s.Poly(poly,u,v,domain=s.QQ)
    return sum(F(c)*0+abs(F(c))*4**sum(m) for m,c in p.terms())
def unorm(poly,var):
    p=s.Poly(poly,var,domain=s.QQ)
    return sum(abs(F(c))*4**m[0] for m,c in p.terms())
def syl_bound(p,q,cp,cq):
    p=s.Poly(p,v);q=s.Poly(q,v);m=p.degree();n=q.degree();N=m+n
    L=max(F(1),*(unorm(c,u) for c in p.all_coeffs()+q.all_coeffs()))
    # S times [V^(N-1),...,1]^T gives shifted p and q. Last row of adj(S).
    return factorial(N)*L**(N-1)*4**max(m-1,n-1)*max(cp,cq)
def main():
    M=static_reduced();u0=s.Rational(2,7);v0=-s.Rational(1,3)
    A0=s.Matrix([2,3]);Y=(M*A0).subs({u:u0,v:v0}).applyfunc(s.cancel)
    P=M[3,:];Q=M[5,:]-M[3,:];R=(D**2*M[0,:]).applyfunc(s.cancel)
    p=s.cancel((P*A0)[0]-Y[3]);q=s.cancel((Q*A0)[0]-Y[5]+Y[3]);r=s.cancel((R*A0)[0]-D**2*Y[0])
    cp=32*(1+sum(norm(z) for z in P));cq=32*(2+sum(norm(z) for z in Q));cr=32*(33**2+sum(norm(z) for z in R))
    RP=s.Poly(s.resultant(p,q,v),u,domain=s.QQ);RS=s.Poly(s.resultant(p,r,v),u,domain=s.QQ)
    j,k,g=s.gcdex(RP,RS)
    assert g.as_expr()==u-u0 and j*RP+k*RS==g
    CU=unorm(j.as_expr(),u)*syl_bound(p,q,cp,cq)+unorm(k.as_expr(),u)*syl_bound(p,r,cp,cr)
    pu=s.Poly(p.subs(u,u0),v,domain=s.QQ);qu=s.Poly(q.subs(u,u0),v,domain=s.QQ)
    j,k,g=s.gcdex(pu,qu)
    assert g.as_expr()==v-v0 and j*pu+k*qu==g
    CV=unorm(j.as_expr(),v)*(cp+norm(s.diff(p,u))*CU)+unorm(k.as_expr(),v)*(cq+norm(s.diff(q,u))*CU)
    # Norm/coordinate enclosure when eps<=1/64, original static bounds.
    d0=F(2)/F(D.subs({u:u0,v:v0}))
    assert F(26)/d0**4<4  # anchor Frobenius norm<2
    assert (F(9,25)*2+F(1,64))/F(3,125)<32
    assert 2-32*F(1,64)>32*F(4,17**2) # exclude D>=17 using real scaled a>=1.5
    assert 2*(F(9,25)*2*64+1)/F(3,125)<4000
    Kd=max(F(4000),64*(CU+CV));Ke=42+289*Kd
    A=2*(F(5059,250)*Ke+F(45109,1000)*Kd)
    B=2*(7776*Ke+24624*Kd)
    j=0
    while A*F(1,10**j)+B*F(1,10**(2*j))>=F(1,2):j+=1
    # exact outward power-of-ten bounds
    def pow10(z):
        n=0
        while F(10**n)<=z:n+=1
        return n
    print('anchor exact u,v',u0,v0,'scaled amplitudes 2,3')
    print('residual polynomial bound exponents cp,cq,cr',*(pow10(z) for z in (cp,cq,cr)))
    print('coordinate inverse bounds CU<10^',pow10(CU),'CV<10^',pow10(CV))
    print('md/eps<10^',pow10(Kd),'e/eps<10^',pow10(Ke))
    print('exact anchored single-frequency halfwidth 1e-'+str(j),'relative contraction',float(A*F(1,10**j)+B*F(1,10**(2*j))))
if __name__=='__main__':main()
