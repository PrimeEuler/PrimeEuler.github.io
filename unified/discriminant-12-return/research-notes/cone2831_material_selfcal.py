"""Constructive material self-calibration with nonzero cross curvature.
This excludes the independently free mirror sag modes. Exact sample geometry.
"""
import sympy as S
from itertools import combinations
from cone2828_elastic_spatial import h,D,L,Rd,N0,K0,Ed,Et,Eg
from cone2827_elastic_timing import K
F=S.Rational
delta=S.symbols('d',real=True)
ds=[x for v in (F(3,2),F(2),F(5,2),F(3)) for x in (v,-v)]
sub={h:F(1,2),L:5,Rd:8}
def stack(M,chs):
    return S.Matrix.vstack(*[M.subs(sub).subs(D,v).extract(chs,range(M.cols)) for v in ds])
# Conservative independent optical and elastic gradient nuisances.
Nbase=N0.row_join(K0[:,3:]).row_join(Eg)
Nt=Nbase.row_join(Et[:,0])  # unknown b*(A+C)
for ch in ((1,2,3),(0,1,2,3)):
    n=stack(Nt,ch);k0=stack(K0[:,:3],ch);kd=stack(Ed,ch)
    left=S.Matrix.hstack(*n.T.nullspace()).T
    Q=left*(k0+delta*kd)
    gcd=S.Poly(0,delta)
    witness=[]
    for idx in combinations(range(Q.rows),3):
        p=S.Poly(S.factor(Q.extract(idx,[0,1,2]).det()),delta)
        if p.is_zero:continue
        gcd=S.gcd(gcd,p).monic();witness.append((idx,S.factor(p.as_expr())))
        if gcd.count_roots(0,S.oo)==0:break
    print('channels',ch,'nuisance rank',n.rank(),'quotient rows',Q.rows,'selected-minor gcd',gcd.as_expr(),'witness',witness[:4],flush=True)
    # no nonnegative roots of common minor gcd: rank 3 for physical d>=0.
    assert gcd.count_roots(0,S.oo)==0
    n0=stack(Nbase,ch)
    t=stack(Et[:,0],ch)
    assert n0.row_join(t).rank()-n0.rank()==1
# Synthetic exact inversion in the first-order optical model with arbitrary
# nuisance, known geometry, unknown material d,b, nonzero A+C and B.
HH=S.Matrix([F(1,7),-F(2,11),F(3,13)]);dtrue=F(5,8);btrue=F(5,24)
h0=F(1,2)
o2=K[2,1].subs({h:h0, next(z for z in K.free_symbols if z.name=='d'):dtrue})*HH[1]
o3=K[3,1].subs({h:h0, next(z for z in K.free_symbols if z.name=='d'):dtrue})*HH[1]
B=-3*(o2-3*o3)/(16*h0**3)
drec=(3*o3/(2*h0**3*B)-1)/6
assert B==HH[1] and drec==dtrue
ch=(1,2,3)
n=stack(Nbase,ch);t=stack(Et[:,0],ch)
kk=stack(K0[:,:3]+drec*Ed,ch)
nu=S.Matrix([F(i-5,101) for i in range(n.cols)])
Y=kk*HH+t*btrue*(HH[0]+HH[2])+n*nu
P=S.Matrix.hstack(*n.T.nullspace()).T
ans=(P*kk.row_join(t)).gauss_jordan_solve(P*Y)[0]
assert ans[:3,:]==HH
brec=ans[3]/(ans[0]+ans[2]);assert brec==btrue
print('exact unknown-material inverse external only: curvature',HH.T,'d,b',drec,brec)
# Orientation control: a 45 degree known rotation converts A-C to cross
# component. If both cross components vanish, in-plane H is isotropic.
A,B,C=S.symbols('A B C',real=True)
H=S.Matrix([[A,B],[B,C]]);Rot=S.Matrix([[1,-1],[1,1]])/S.sqrt(2)
assert S.simplify((Rot.T*H*Rot)[0,1]-(C-A)/2)==0
print('known 45-degree rotation: B_45=(C-A)/2, nonzero for distinct diagonal curvatures')
# Material ratios mapping local degeneracy: d determines n=4d(l+3), b
# is then rational in l. d=1/2 is a special ratio with b independent of l.
l=S.symbols('l',real=True)
bphys=(2*delta*(l+3)+(l-1)/3)/(8*(l+2))
assert S.simplify(S.diff(bphys,l)-(1-2*delta)/(8*(l+2)**2))==0
print('d,b response coefficients distinct from absolute material moduli; ratio map singular at d=1/2')

# If B=B45=0, H is in-plane isotropic. Ed vanishes on this direction.
# Unknown d in gradient response treated conservatively, unknown b trace
# product already in Nt. Recover the single isotropic curvature amplitude.
for ch in ((3,),(1,2,3),(0,1,2,3)):
    n=stack(Nt,ch)
    kiso=stack(K0[:,0]+K0[:,2],ch)
    inc=n.row_join(kiso).rank()-n.rank()
    print('known in-plane isotropic curvature increment',ch,inc)
    if ch==(1,2,3):assert inc==1
# Known material timing can have a mathematical singularity even with d>0;
# this example lies outside usual slow-sound elastic-material limit.
n=S.symbols('n',real=True);d_sym=next(z for z in K.free_symbols if z.name=='d');b_sym=next(z for z in K.free_symbols if z.name=='b')
det=S.factor(K.extract([0,1],[0,2]).det().subs({d_sym:n/16,b_sym:n/48,L:10*h})/h**6)
root=-2+2*S.sqrt(3297)/21
assert S.simplify(det.subs(n,root))==0
print('timing-only material singular example lam/mu=1,L/h=10,m/mu=',root)
