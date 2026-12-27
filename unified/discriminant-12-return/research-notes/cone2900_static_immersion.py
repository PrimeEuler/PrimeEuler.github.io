"""Check exact static immersion on exceptional odd-Jacobian curves.
Rank of quadratic coefficient rows eliminates all nonzero real polarizations.
"""
import sympy as s
from itertools import combinations
from cone2899_static_quartic import u,v,D,a,b,static_reduced,check
def coeff_rows(M,case):
    J=check(M)[[0,2,3,4,5,6],:]
    if case=='line':
        sub={v:-1-u};gens=(u,)
    else:sub={};gens=(v,u)
    rows=[]
    # Clear denominators by D^3 always; odd rows require no multiplier.
    for i,r in enumerate(J.tolist()):
        fac=1 if i in (2,4) else D**3
        row=[s.cancel(fac*z).subs(sub) for z in r]
        rows.append([s.Poly(z,a,b,*gens,domain=s.QQ).as_expr() for z in row])
    pairs=list(combinations(range(6),2))
    pairs.sort(key=lambda ij:(not ((ij[0] in [2,4]) != (ij[1] in [2,4])),ij))
    eq=3*(u*u+v*v+u+v)**2-(u+v+1)**2
    G=s.groebner([eq],*gens,domain=s.QQ,order='grevlex') if case=='circle' else None
    def reduce(z):
        z=s.Poly(z,*gens,domain=s.QQ)
        return s.Poly(G.reduce(z.as_expr())[1],*gens,domain=s.QQ) if G else z
    coeff=[]
    for i,j in pairs:
        rr=s.Poly(rows[i][0]*rows[j][1]-rows[i][1]*rows[j][0],a,b)
        m=[reduce(rr.coeff_monomial(k)) for k in (a*a,a*b,b*b)]
        if any(m):coeff.append(m)
    return coeff,reduce,eq
def det3(q):
    a,b,c=q
    return a[0]*(b[1]*c[2]-b[2]*c[1])-a[1]*(b[0]*c[2]-b[2]*c[0])+a[2]*(b[0]*c[1]-b[1]*c[0])
def run(M,case):
    rows,red,eq=coeff_rows(M,case)
    dd=s.Poly(D.subs(v,-1-u),u,domain=s.QQ) if case=='line' else s.Poly(s.resultant(eq,D,v),u,domain=s.QQ)
    print('case',case,'coefficient rows',len(rows),'denominator resultant',s.factor(dd.as_expr()),flush=True)
    g=None
    for ix in combinations(range(len(rows)),3):
        det=red(det3([rows[i] for i in ix]).as_expr())
        if det.is_zero:continue
        pol=det if case=='line' else s.Poly(s.resultant(eq,det.as_expr(),v),u,domain=s.QQ)
        if pol.is_zero:continue
        g=pol.monic() if g is None else s.gcd(g,pol).monic()
        # On real branch: only remove factors with NO REAL roots (certified exact count).
        nr=g.count_roots(-s.oo,s.oo)
        print('minor',ix,'gcd degree',g.degree(),'real roots',nr,flush=True)
        if nr==0:
            print('PASS: no real common rank-drop u',case,'gcd',s.factor(g.as_expr()),flush=True);return True
    print('UNRESOLVED',case,'gcd',s.factor(g.as_expr()) if g else None,flush=True);return False
if __name__=='__main__':
    M=static_reduced()
    a0=run(M,'line');b0=run(M,'circle')
    print('rank3 line/circle',a0,b0,flush=True)
