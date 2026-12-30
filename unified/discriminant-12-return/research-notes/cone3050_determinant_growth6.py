"""Exact root-centered determinant growth proof; width proposed by dyadic tests.
Coefficient intervals from G3047 analytic Taylor model; cancellation of constant
and tangent linear terms is exact at the certified branch, not approximate.
"""
from cone3050_run_taylor6 import *
from cone3030_parametric_branches import point,midpoint,rho,tr
from cone2988_stationary_krawczyk import det,matmul
from collections import defaultdict
zero=(0,0,0,0)
def eunit(i):return tuple(int(i==j) for j in range(4))
def ab(x):return F(x.absup(),S)
def rat(x):
    x=F(x);return I.rat(x.numerator,x.denominator)
def read(face):
    name='aligned' if face else 'separated'
    H={};tails={};seen=set()
    for line in Path('cone3050_'+name+'_taylor.txt').read_text().splitlines():
        i,j,k,*z=line.split();i,j,k=map(int,(i,j,k));assert (i,j,k) not in seen;seen.add((i,j,k))
        key=i,j
        if k<0:tails[key]=tuple(ri('0x0p+0',a).b for a in z);assert all(t>=0 for t in tails[key]);continue
        H.setdefault(key,{})[multi[k]]=Z(ri(*z[:2]),ri(*z[2:]))
    assert len(H)==11 and len(tails)==11 and all(len(m)==210 for m in H.values())
    return H,tails
def crosscheck(face,H):
    T,K=loadT(face);q=qcenter(face);la=I.raw(cen[7]);g,gi,gij,_=gram(q,T)
    cnt=0
    for a in range(4):
        for b in range(a,4):
            M=H[a,b];v=g[a][b]-K[a][b]*Z(la)
            inter_z(v,M[zero]);cnt+=1
            for i in range(4):
                inter_z(gi[i][a][b]*Z(rat(scale)),M[eunit(i)]);cnt+=1
                for j in range(i,4):
                    e=tuple(a+b for a,b in zip(eunit(i),eunit(j)))
                    inter_z(gij[i,j][a][b]*Z(rat(scale**2/F(2 if i==j else 1))),M[e]);cnt+=1
    print('face',face,'shifted Gram coefficient overlaps',cnt,flush=True)
def qmat(p):
    mats=defaultdict(lambda:[[I() for _ in range(4)] for _ in range(4)])
    for e,c in p.items():
        d=sum(e)
        if d<2:continue
        for i in range(4):
            for j in range(4):
                k=e[i]*(e[j]-(i==j))
                if not k:continue
                f=list(e);f[i]-=1;f[j]-=1
                mats[tuple(f)][i][j]+=c*I.rat(k,d*(d-1))
    return dict(mats)
def corner_lower(H,tails,r):
    def entry(i,j):
        M=H[min(i,j),max(i,j)]
        rad=sum((ab(z.r)+ab(z.i))*r**sum(e) for e,z in M.items() if e!=zero)+F(sum(tails[min(i,j),max(i,j)]),S)*r**(D+1)
        z=M[zero];return z,rad
    return min(F(entry(i,i)[0].r.a,S)-entry(i,i)[1]-sum(ab(entry(i,j)[0].r)+ab(entry(i,j)[0].i)+entry(i,j)[1] for j in range(1,4) if j!=i) for i in range(1,4))
def prove(face):
    name='aligned' if face else 'separated';H,tails=read(face);crosscheck(face,H)
    p={e:z.r for e,z in H[4,4].items()};tail=F(tails[4,4][0],S)
    # Actual det exactly zero and tangential first derivatives vanish at branch.
    for e in [zero]+[eunit(i) for i in range(3 if face else 4)]:
        a=p.pop(e);assert a.a<=0<=a.b
    if face:assert p[eunit(3)].b<0
    print(name,'det tail',float(tail),'degree l1',*[float(sum(ab(z) for e,z in p.items() if sum(e)==i)) for i in range(D+1)],flush=True)
    Q=qmat(p);eig,U=mp.eigsy(midpoint(Q[zero]));print(name,'quadratic eigenvalue proposals',*[float(x) for x in eig],flush=True)
    if min(eig)<=0:print(name,'full quadratic not established; no certificate',flush=True);return
    P=[[point(U[i,j]/mp.sqrt(eig[j])) for j in range(4)] for i in range(4)]
    v=det(P);assert v.a*v.b>0
    # Congruence acts on quadratic directions only; monomial factors retain u coordinates.
    C={e:matmul(tr(P),matmul(A,P)) for e,A in Q.items()};pn=matmul(tr(P),P)
    # Tail can be -tail*r^(D-1)*||u||^2, so add induced row bound of P^T P.
    for r in [F(1),F(3,4),F(1,2),F(1,4),F(1,8),F(1,16),F(1,32),F(1,64),F(1,128)]:
        err=[F(0) for _ in range(4)]
        for e,A in C.items():
            for i in range(4):
                for j in range(4):
                    z=A[i][j]-int(e==zero and i==j)
                    err[i]+=ab(z)*r**sum(e)
        for i in range(4):err[i]+=tail*r**(D-1)*sum(ab(z) for z in pn[i])
        b=corner_lower(H,tails,r);errmax=max(err)
        ok=errmax<1 and b>0
        print(name,'rho',float(r),'q-root radius',float(r*scale),'quadratic residual',float(errmax),'B lower',float(b),'PASS',ok,flush=True)
        if ok:
            # Exact lower det coefficient in unscaled q: eigenvalue bound from congruence
            m=(1-errmax)/sum(ab(z)**2 for row in P for z in row)/scale**2
            print(name,'det >=',float(m),'*||q-q_branch||^2; exact residual',errmax.numerator,errmax.denominator,flush=True)
            Path('cone3050_euler_'+name+'_certificate.json').write_text(json.dumps({
                'rho':[r.numerator,r.denominator],'P':[[[z.a,z.b] for z in row] for row in P],
                'row_bounds':[[x.numerator,x.denominator] for x in err],'B_lower':[b.numerator,b.denominator],
                'det_growth':[m.numerator,m.denominator]},indent=2)+'\n')
            return r
    return None
if __name__=='__main__':
    with ThreadPoolExecutor(2) as pool:res=list(pool.map(prove,[True,False]))
    print('certified root-centered radii',res,flush=True)
