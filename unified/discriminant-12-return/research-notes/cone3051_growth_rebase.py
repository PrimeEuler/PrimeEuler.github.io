"""Convert determinant positivity at moving branch into fixed chart collars and
actual Gram eigenvalue growth; choose the larger successful degree 5/6 proof.
All interval/rational checks exact. No additional global volume accounting.
"""
from cone3042_residual_hessian import *
from fractions import Fraction as F
import cone3048_determinant_growth as d5
import cone3050_determinant_growth6 as d6
from pathlib import Path
import json
def ab(z):return F(z.absup(),S)
def swap(q):
    x,y,z,t=q;assert z.a*z.b>0
    return [-y/z,x/z,-I(1)/z,t]
def inc(a,r):return I.raw(a.a-r,a.b+r)
def inside(a,b):return b.a<=a.a<=a.b<=b.b
def chosen(face):
    name='aligned' if face else 'separated';opts=[]
    for gate,mod in [(3049,d5),(3050,d6),(3052,d6)]:
        f=Path(f'cone{gate}_{name}_certificate.json')
        if f.exists():
            C=json.loads(f.read_text());r=F(*C['rho'])*mod.scale
            opts.append((r,gate,mod,C))
    assert opts
    return max(opts,key=lambda z:z[0])
def test(face):
    name='aligned' if face else 'separated';r,gate,mod,C=chosen(face);rho0=F(*C['rho'])
    H,tails=mod.read(face);D=mod.D;zero=mod.zero
    def entry(i,j):
        key=min(i,j),max(i,j);M=H[key];z=M[zero]
        delta=sum((ab(v.r)+ab(v.i))*rho0**sum(e) for e,v in M.items() if e!=zero)+F(sum(tails[key]),S)*rho0**(D+1)
        return z,delta
    def mag(i,j):
        z,d=entry(i,j);return ab(z.r)+ab(z.i)+d
    b=mod.corner_lower(H,tails,rho0)
    bmax=max(sum(mag(i,j) for j in range(1,4)) for i in range(1,4))
    assert b>0 and b==F(*C['B_lower'])
    # det = det(B) * S, B corner positive, det B <= bmax^3
    m=F(*C['det_growth'])/bmax**3
    assert m>0 and m*4*r*r < b
    vnorm2=sum(mag(i,0)**2 for i in range(1,4))/b**2
    T,_=loadT(face);tn=sum(ab(z.r)**2+ab(z.i)**2 for row in T for z in row)
    ell=4+vnorm2
    k=m/(tn*ell);ki=(k*S).__floor__();assert ki>0
    # Moving center q_*(omega) sits in parametric root box from G3037.
    q0=qcenter(face)[:4];dr=boxes[name]['radii'][:-1]+([0] if face else [])
    roots=[inc(z,h) for z,h in zip(q0,dr)]
    ir=(r*S).__floor__();fix=ir-max(dr);assert fix>0
    Q=[inc(z,fix) for z in q0]
    if face:Q[3]=I.raw(S-fix,S)
    # Every combination geometry and root in these intervals lies within moving radius.
    assert all((a-b).absup()<=ir for a,b in zip(Q,roots))
    canonical=q0 if face else swap(q0)
    if face:
        cfix=fix;CQ=Q
    else:
        # Maximal dyadic radius (2^-160 grid) with exact interval inclusion.
        lo,hi=0,fix+1
        def cbits(j):
            B=[inc(z,j) for z in canonical]
            return all(-S<=a.a<=a.b<=S for a in B) and all(inside(a,b) for a,b in zip(swap(B),Q))
        while hi-lo>1:
            mid=(hi+lo)//2
            if cbits(mid):lo=mid
            else:hi=mid
        cfix=lo;CQ=[inc(z,cfix) for z in canonical]
        assert cbits(cfix) and all(inside(a,b) for a,b in zip(swap(roots),CQ))
    assert all(-S<=a.a<=a.b<=S for a in CQ)
    assert all(inside(a,b) for a,b in zip(roots,Q))
    old=S>>(16 if face else 15)
    assert cfix>old
    print(name,'source gate',gate,'moving radius',float(r),'fixed homogeneous radius',float(F(fix,S)),'fixed canonical radius',float(F(cfix,S)),'canonical improvement',float(F(cfix,old)),flush=True)
    print(name,'B lower',float(b),'B upper',float(bmax),'Schur growth',float(m),'eigenvalue growth exact lower numerator / 2^160',ki,'approx',float(F(ki,S)),flush=True)
    Path('cone3051_'+name+'_certificate.json').write_text(json.dumps({
        'source':gate,'moving_radius':[r.numerator,r.denominator],
        'homogeneous_halfwidth':fix,'canonical_halfwidth':cfix,
        'homogeneous_box':[[z.a,z.b] for z in Q],'canonical_box':[[z.a,z.b] for z in CQ],
        'lambda_growth_numerator':ki,'B_lower':[b.numerator,b.denominator],
        'B_upper':[bmax.numerator,bmax.denominator]},indent=2)+'\n')
    return name,cfix
if __name__=='__main__':
    for face in (True,False):test(face)
