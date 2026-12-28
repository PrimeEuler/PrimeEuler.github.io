"""Exclude distinct static pairs on named symmetry involutions by exact polynomial certificates."""
import sympy as s
import itertools as it
from cone2899_static_quartic import static_reduced,u,v,D
M=static_reduced(); rows=[0,2,3,4,5,6]
# For linear involutions we clear D1²D2²; for antipodal, rational denominators cancel separately.
cases=[
 ('central origin',-u,-v,1),
 ('reflect v=0',u,-v,v),
 ('reflect u=0',-u,v,u),
 ('reflect u=v',v,u,u-v),
 ('reflect u=-v',-v,-u,u+v),
 ('center of two shifted quartics',-1-u,-1-v,1),
 ('center at -1',-2-u,-v,1),
 ('center at -i',-u,-2-v,1),
 ('reflect common H=0 line',-1-v,-1-u,u+v+1),
 ('quarter-turn origin',-v,u,1),
 ('antipodal propagation',-u/(u*u+v*v),-v/(u*u+v*v),1)]
tag=s.symbols('z')
def run_case(name,U,V,diag):
    N=M.subs({u:U,v:V},simultaneous=True)
    # Rowwise common denominators, divide known fixed-line factor; only numerator rows needed.
    out=[]; denoms=[]
    for j in rows:
        vals=[s.cancel((M[j,i]-N[j,i])/diag) for i in range(2)]
        pols=[x.as_numer_denom() for x in vals]
        dd=s.lcm(*[x[1] for x in pols])
        denoms.append(dd)
        out.append([s.cancel(x[0]*dd/x[1]) for x in pols])
    # Include denominator saturation and exact squared chord in chart. All nonzero for distinct
    # real points of the chart; known fixed-line divisions already made.
    sep=s.cancel((u-U)**2+(v-V)**2).as_numer_denom()[0]
    den=s.factor(s.lcm(denoms))
    sat=s.factor(sep*den)
    fac=s.factor_list(sat)[1];sat=s.prod(x for x,n in fac)
    minors=[]
    for i,j in it.combinations(range(6),2):
        f=s.factor(out[i][0]*out[j][1]-out[i][1]*out[j][0])
        if f==0:continue
        # Remove factors in saturation (allowed at distinct real chart pairs).
        pp=s.Poly(f,u,v,domain=s.QQ)
        for sf,_ in fac:
            h=s.Poly(sf,u,v,domain=s.QQ)
            while pp.rem(h).is_zero:pp=pp.exquo(h)
        minors.append(pp.monic().as_expr())
    # Try Groebner using all minors; exact QQ. A unit ideal suffices (stronger than no real root).
    # Sort by total degree and term count for speed.
    minors=sorted(set(minors),key=lambda p:(s.Poly(p,u,v).total_degree(),len(s.Poly(p,u,v).terms())))
    print(name,'minor degrees',[s.Poly(p,u,v).total_degree() for p in minors],flush=True)
    # Elimination with divisibility by known saturation factors. If all remaining real
    # roots of gcd are rational, check each via fixed-u common gcd of v polynomials.
    def check_axis(var,other):
        g=s.Poly(0,var,domain=s.QQ)
        for q in minors[1:]:
            rr=s.resultant(minors[0],q,other)
            if rr==0:continue
            g=s.gcd(g,s.Poly(rr,var,domain=s.QQ))
            if g.degree()==0:break
        if g.is_zero:return False,'all resultants vanish'
        print('  resultant gcd',var,s.factor(g.as_expr()),flush=True)
        for h,n in s.factor_list(g.as_expr(),var)[1]:
            hp=s.Poly(h,var,domain=s.QQ)
            if hp.count_roots(-s.oo,s.oo)==0:continue
            if hp.degree()!=1:return False,'nonlinear real root factor'
            rt=s.solve(h,var)[0]
            j=s.Poly(0,other,domain=s.QQ)
            for p in minors:j=s.gcd(j,s.Poly(p.subs(var,rt),other,domain=s.QQ))
            if j.is_zero:return False,'vertical common component'
            sp=s.Poly(sat.subs(var,rt),other,domain=s.QQ)
            if sp.is_zero:continue
            for ff,ee in s.factor_list(sp.as_expr(),other)[1]:
                fp=s.Poly(ff,other,domain=s.QQ)
                while j.degree()>0 and j.rem(fp).is_zero:j=j.exquo(fp)
            if j.count_roots(-s.oo,s.oo)>0:return False,'real common candidate'
        return True,'no admissible real common root'
    passed,msg=check_axis(u,v)
    if not passed:passed,msg=check_axis(v,u)
    print('  PASS' if passed else '  OPEN',msg,flush=True)

if __name__=="__main__":
    for case in cases:run_case(*case)
