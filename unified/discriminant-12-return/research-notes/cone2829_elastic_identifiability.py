"""All-height rational rank and local unknown-material calibration checks."""
import sympy as S
from cone2828_elastic_spatial import h,D,L,Rd,N0,K0,Ed,Et,Eg,En,sag
from cone2827_elastic_timing import K
F=S.Rational
sub={h:F(1,2),L:5,Rd:8}
def coeffstack(A,chs):
    """Coefficients of rational row functions after common denominator clearing."""
    rows=[]
    for i in chs:
        row=[S.cancel(z) for z in A[i,:]]
        denom=S.lcm([z.as_numer_denom()[1] for z in row])
        polys=[S.Poly(S.cancel(denom*z),D) for z in row]
        deg=max(p.degree() for p in polys)
        rows.extend([[p.nth(k) for p in polys] for k in range(deg+1)])
    return S.Matrix(rows)
def quotient(N,T,chs):
    mat=coeffstack(N.row_join(T).subs(sub),chs);n=mat[:,:N.cols];t=mat[:,N.cols:]
    rn=n.rank()
    return rn,mat.rank()-rn
for kind in ('elastic','sag','elastic+sag'):
    nn=N0.row_join(K0[:,3:])
    if 'elastic' in kind:nn=nn.row_join(En)
    if 'sag' in kind:nn=nn.row_join(sag)
    for ch in ((3,),(0,1,2,3)):
        print('all-height',kind,ch,quotient(nn,K0[:,:3],ch),flush=True)
# Physical local material parameters d,b are not independent products with H.
# j=2d exactly; derivative columns wrt actual elastic coefficients.
d0,b0=F(5,8),F(5,24)
KT=K0[:,:3]+d0*Ed+b0*Et
KG=K0[:,3:]+2*d0*Eg
nbase=N0.row_join(KG)
cases=[('generic',F(1,7),-F(2,11),F(3,13),F(2,17),-F(3,19)),
       ('generic no gradient',F(1,7),-F(2,11),F(3,13),0,0),
       ('diagonal',F(1,7),0,F(3,13),0,0),
       ('trace-free',F(1,7),-F(2,11),-F(1,7),0,0),
       ('pure cross',0,F(2,11),0,0,0)]
for label,a,b,c,u,v in cases:
    HV=S.Matrix([a,b,c]);FV=S.Matrix([u,v])
    dm=Ed*HV+2*Eg*FV;bm=Et*HV
    nn=nbase.row_join(dm).row_join(bm)
    for ch in ((3,),(0,),(1,2,3),(0,1,2,3)):
        nr,inc=quotient(nn,KT,ch)
        # Joint rank of material parameters modulo baseline nuisances and curvature.
        nr2,mi=quotient(nbase.row_join(KT),dm.row_join(bm),ch)
        print('local',label,ch,'tidal increment',inc,'material increment',mi,flush=True)
# Independent linearized invariant using odd coefficients, all material choices.
assert S.simplify(3*K[3,1]-K[2,1]-16*h**3/3)==0
print('universal off-diagonal timing identity independent of d,b PASS')
