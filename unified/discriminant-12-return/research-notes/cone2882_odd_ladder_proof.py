"""Prove all-order highest odd phase-moment identity algebraically."""
import sympy as s
from cone2881_phase_moments import segment_polys,D,l,x,y,z,e,k,E
from cone2854_inverse_map import high
def coef(p,j):return s.Poly(p.as_expr(),D).coeff_monomial(D**j)
if __name__=='__main__':
    n=s.symbols('n',integer=True,nonnegative=True);c=(1+x)/2
    seg=segment_polys()
    out=[]
    for i,(A,B,U) in enumerate(seg):
        assert A.degree(D)<=6 and B.degree(D)<=8 and U.degree(D)<=2
        v=[coef(p,j) for p,j in [(A,6),(A,5),(B,8),(B,7),(U,2),(U,1)]]
        if i:v=[x.subs(l,1-l) for x in v]
        out.append(v)
    a0,a1,b0,b1,u0,u1=out[0];a02,a12,b02,b12,u02,u12=out[1]
    assert s.expand(a0+a02)==0 and s.expand(b0+b02)==0
    assert s.expand(u0-c*l)==0 and s.expand(u02-c*l)==0
    # coefficient of D^(2n+5), factor out c^(n-2) l^(n-2).
    p=s.Poly(c*c*l*l*(a1+a12)+n*c*l*(a0*(u1-u12)+b1+b12)+n*(n-1)*b0*(u1-u12),l)
    q=sum(v/(n-1+j[0]) for j,v in p.terms())
    _,H5=high(k,E)
    assert s.cancel(q-c*c*H5/(2*(n+1)*(n+2)*(n+3)))==0
    print('leading even D^(2n+6) cancels for every n')
    print('for n>=2, D^(2n+5) coefficient = (1+x)^n H5/[2^(n+1)(n+1)(n+2)(n+3)]')
    print('n=0,1 exact base checks G2879/G2881; identity extends at x=-1 by polynomial equality')
