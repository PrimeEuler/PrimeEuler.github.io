"""Rotated complex Gram jets; fixed-metric Schur certificate of local collars.
All proposals are frozen binary rational data. No orthogonality assumption."""
from cone3025_quad_crossing import Z, dot, mvZ,detZ,invZ,ri,dec,pairs
from cone2988_stationary_krawczyk import I,S,matmul,mv
from cone3030_parametric_branches import cen,joint_err,cong
import cone3025_quad_crossing as C
from fractions import Fraction as F
import numpy as np
import subprocess
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import sys
from cone3038_exact_decimal_replay import exact_dec
import ast,re
joint_err=ast.literal_eval(re.search(r"exact root error numerators / 2\^160 (\[.*\])",Path("cone3038_exact_decimal_replay_results.txt").read_text())[1])
dec=exact_dec
C.dec=exact_dec
def Fpt(x):
    f=F(float(x));assert f.denominator<=S;return I.raw(f.numerator*(S//f.denominator))
def complex_pt(v):return Z(Fpt(v.real),Fpt(v.imag))
def zmid(a):return complex(float(a.r.mid()),float(a.i.mid()))
def cmat(H):return np.array([[zmid(x) for x in r] for r in H])
def zmul(A,B):return [[sum((x*y for x,y in zip(r,c)),Z()) for c in zip(*B)] for r in A]
def zadj(A):return [[x.conj() for x in r] for r in zip(*A)]
def ident():return [[Z(int(i==j)) for j in range(4)] for i in range(4)]
def ipt(x):return dec(x.a)+' '+dec(x.b)
def qcenter(face):return [I.raw(a) for a in (cen[:3]+[S,cen[8]] if face else cen[3:7]+[cen[8]])]
def gram(q,T):
    inp=''.join(ipt(x)+'\n' for x in q)+''.join(ipt(v.r)+' '+ipt(v.i)+'\n' for row in T for v in row)
    p=subprocess.run(['./cone3035_projected_rotated_jet'],input=inp,text=True,capture_output=True,check=True)
    g=[[[Z() for _ in range(4)] for __ in range(4)] for ___ in range(21)]
    for row in p.stdout.splitlines():
        i,j,k,*a=row.split();i,j,k=map(int,(i,j,k));v=Z(ri(*a[:2]),ri(*a[2:]))
        if k:v=v*(256 if k<=5 else (65536*(2 if pairs[k-6][0]==pairs[k-6][1] else 1)))
        g[k][i][j]=v;g[k][j][i]=v.conj()
    assert len(p.stdout.splitlines())==210
    return g[0],g[1:6],dict(zip(pairs,g[6:])),p.stderr.strip()
def flattened(G):
    H,G,GG,*_=G;return [H,*G,*[GG[i] for i in pairs]]
def intersect(a,b):return a.a<=b.b and b.a<=a.b
def replay(q,T,old):
    new=gram(q,T);adj=zadj(T);width=0;discrep=0;oldw=0
    for H,J in zip(flattened(old),flattened(new)):
        K=zmul(adj,zmul(H,T))
        for a,b in zip(sum(K,[]),sum(J,[])):
            assert intersect(a.r,b.r) and intersect(a.i,b.i)
            width=max(width,float(F(max(b.r.b-b.r.a,b.i.b-b.i.a),S)))
            oldw=max(oldw,float(F(max(a.r.b-a.r.a,a.i.b-a.i.a),S)))
            discrep=max(discrep,abs(zmid(a)-zmid(b)))
    return width,oldw,discrep
def proposal(face):
    q=qcenter(face);C.EXEC='./cone3024_quad_interval';old=C.gram(q)
    e,U=np.linalg.eigh(cmat(old[0]));assert min(e)>0
    # Strong columns scaled to near-unit shifted Gram corner.
    U[:,1:]/=np.sqrt(e[1:]-float(F(cen[7],S)))[None,:]
    T=[[complex_pt(v) for v in row] for row in U]
    K=zmul(zadj(T),T)
    # Prove invertibility; metric never replaced by identity.
    for k in range(1,5):
        a=detZ([r[:k] for r in K[:k]]);assert a.r.a>0 and a.i.a<=0<=a.i.b
    # Independent interval overlap for all first/second jets, transformed old Gram.
    a,b,c=replay(q,T,old)
    print('face',face,'center shifted eigenvalues',*e,'rotated new width',a,'old transformed width',b,'max midpoint difference',c,flush=True)
    return T,K
def branch(q,lam,T,K,inds):
    H0,G,GG,tail=gram(q,T)
    H=[[H0[i][j]-K[i][j]*Z(lam) for j in range(4)] for i in range(4)]
    B=[r[1:] for r in H[1:]];A=invZ(B);v=[Z(1)]+mvZ(A,[-H[i][0] for i in range(1,4)])
    Kv=mvZ(K,v);n=dot(v,Kv).r;assert n.a>0
    schur=(H[0][0]+sum((H[0][j]*v[j] for j in range(1,4)),Z())).r
    pv=[mvZ(G[i],v) for i in range(5)]
    dr=[dot(v,z).r for z in pv]
    Av=[mvZ(A,z[1:]) for z in pv];vlam=mvZ(A,Kv[1:])
    hess=[[dot(v,mvZ(GG[min(i,j),max(i,j)],v)).r-2*dot(pv[i][1:],Av[j]).r for j in range(5)] for i in range(5)]
    mix=[2*dot(pv[i][1:],vlam).r for i in range(5)]
    F0=[dr[i] for i in inds]+[schur]
    J=[hess[i]+[mix[i]] for i in inds]+[dr+[-n]]
    Hess=[[hess[i][j] for j in inds] for i in inds]
    return F0,J,Hess,dr[3]/n,dr[4]/n,tail
def collar(face,T,K,radbits,slabbits=44):
    q0=qcenter(face);r=S>>radbits;w=S>>slabbits
    Q=[I.raw(a.a-r,a.a+r) for a in q0[:4]]
    if face:Q[3]=I.raw(S-r,S)
    Q+=[I.raw(cen[8]-w,cen[8]+w)]
    # Certified G3030 branch lambda slope abs <3e-5 on common slab.
    l=F(3,100000)*(F(w+joint_err[8],S))+F(joint_err[7],S)
    lr=(l*S).__ceil__();lam=I.raw(cen[7]-lr,cen[7]+lr)
    inds=list(range(3 if face else 4))
    try:
        _,__,H,norm,slope,tail=branch(Q,lam,T,K,inds)
        pd,pe=cong(H);ok=pd and (not face or norm.b<0)
        print('face',face,'collar bits',radbits,'freq bits',slabbits,'Hessian congruence residual',float(pe),'normal',norm.show(),'slope',slope.show(),'PASS',ok,flush=True)
        return ok
    except AssertionError:print('face',face,'collar bits',radbits,'inverse/positivity failed',flush=True);return False
def go(face):
    T,K=proposal(face)
    # Save exact numerator endpoints for later reproducibility/reuse.
    Path('cone3036_transform_'+('aligned' if face else 'separated')+'.txt').write_text(''.join(ipt(v.r)+' '+ipt(v.i)+'\n' for row in T for v in row))
    for bits in (18,21,24,27,30,33,36,39):
        if collar(face,T,K,bits):
            print('face',face,'certified collar halfwidth',2.**(-bits),flush=True);return
    print('NO COLLAR',face,flush=True)
if __name__=='__main__':
    # C.EXEC set to same binary128 reference by both threads.
    with ThreadPoolExecutor(2) as pool:list(pool.map(go,[True,False]))
