"""Exact rational static fiber checks: test singleton directions beyond generic witness.
No finite sweep proves uniform global injectivity.
"""
import sympy as s
from cone2899_static_quartic import u,v,D,static_reduced
def check(M,u0,v0,a,b):
    F=M*s.Matrix([a,b]);Y=F.subs({u:u0,v:v0}).applyfunc(s.cancel)
    if b==0 and Y[3]==0 and Y[5]==0:return 'exceptional theorem',None,None
    ps=[s.Poly(s.cancel(F[3]-Y[3]),u,v,domain=s.QQ),
        s.Poly(s.cancel(F[5]-Y[5]-F[3]+Y[3]),u,v,domain=s.QQ)]
    ps.extend(s.Poly(s.cancel(D**2*(F[i]-Y[i])),u,v,domain=s.QQ) for i in (0,2,4,6))
    rr=s.Poly(s.resultant(*(x.as_expr() for x in ps[:2]),v),u,domain=s.QQ)
    assert not rr.is_zero
    g=rr.monic()
    for j in range(2,len(ps)):
        r=s.Poly(s.resultant(ps[0].as_expr(),ps[j].as_expr(),v),u,domain=s.QQ)
        g=s.gcd(g,r).monic()
        if g.degree()==1:break
    assert g.eval(u0)==0
    if g.count_roots(-s.oo,s.oo)!=1:
        roots=[z for z in s.polys.polytools.ground_roots(g) if z.is_Rational]
        if len(roots)!=g.count_roots(-s.oo,s.oo):return 'unresolved U',g.degree(),g.count_roots(-s.oo,s.oo)
        print('multiple resultant candidates',s.factor(g.as_expr()),flush=True)
        for z in roots:
            if z==u0:continue
            zz=s.Poly(0,v,domain=s.QQ)
            for p in ps:zz=s.gcd(zz,s.Poly(p.as_expr().subs(u,z),v,domain=s.QQ))
            print('  extra U',z,'common V gcd',s.factor(zz.as_expr()),flush=True)
            if zz.is_zero or zz.count_roots(-s.oo,s.oo)>0:return 'unresolved U,V',g.degree(),zz.degree()
    gg=s.Poly(0,v,domain=s.QQ)
    for p in ps:
        gg=s.gcd(gg,s.Poly(p.as_expr().subs(u,u0),v,domain=s.QQ))
        if gg.degree()==1:break
    assert not gg.is_zero and gg.eval(v0)==0
    if gg.count_roots(-s.oo,s.oo)!=1:return 'unresolved V',g.degree(),gg.degree()
    return 'singleton',g.degree(),gg.degree()
if __name__=='__main__':
    M=static_reduced();Q=s.Rational
    dirs=[(0,0),(1,0),(0,1),(-1,0),(0,-1),(-1,-1),(-2,-1),(-1,-2),
          (-Q(1,2),-Q(1,2)),(Q(2,7),-Q(1,3)),(Q(3,5),Q(4,5)),
          (-11,0),(-11,Q(1,32)),(-10,-Q(1,32)),(Q(1,16),-Q(1,64))]
    tally={}
    for uv in dirs:
        for ab in [(1,0),(0,1),(1,1),(2,-3)]:
            r=check(M,*uv,*ab);tally[r[0]]=tally.get(r[0],0)+1
            print('direction chart',uv,'scaled amplitudes',ab,'result',r,flush=True)
    print('tally',tally,'finite exact tests; not continuum certificate',flush=True)
