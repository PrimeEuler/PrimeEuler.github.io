"""Exact specialization proving generic singleton static fibers.
Only generic, not a global pair-separation certificate.
"""
import sympy as s
from cone2899_static_quartic import u,v,D,static_reduced
def main():
    M=static_reduced();u0=s.Rational(2,7);v0=-s.Rational(1,3);a0=s.Rational(2);b0=s.Rational(3)
    F=M*s.Matrix([a0,b0]);Y=F.subs({u:u0,v:v0}).applyfunc(s.cancel)
    p=s.Poly(s.cancel(F[3]-Y[3]),u,v,domain=s.QQ)
    q=s.Poly(s.cancel(F[5]-Y[5])-(F[3]-Y[3]),u,v,domain=s.QQ)
    assert p.total_degree()==4 and q.total_degree()==3
    R=s.Poly(s.resultant(p.as_expr(),q.as_expr(),v),u,domain=s.QQ)
    assert R.degree()==12 # general Bezout/resultant upper bound
    print('sample',u0,v0,a0,b0,'first resultant degree',R.degree(),flush=True)
    g=R.monic()
    for i in (0,2,4,6):
        r=s.Poly(s.fraction(s.cancel(F[i]-Y[i]))[0],u,v,domain=s.QQ)
        S=s.Poly(s.resultant(p.as_expr(),r.as_expr(),v),u,domain=s.QQ)
        g=s.gcd(g,S).monic()
        print('even row',i,'resultant degree',S.degree(),'accumulated gcd degree',g.degree(),flush=True)
        if g.degree()==1:break
    assert g.as_expr()==u-u0,g
    f=s.Poly(p.as_expr().subs(u,u0),v,domain=s.QQ)
    h=s.Poly(q.as_expr().subs(u,u0),v,domain=s.QQ)
    assert f.degree()==4
    gg=s.gcd(f,h).monic()
    print('fixed u odd gcd',s.factor(gg.as_expr()),flush=True)
    assert gg.as_expr()==v-v0
    print('PASS: generic singleton via quotient multiplication rank at specialization (see ledger)')
if __name__=='__main__':main()
