"""Exact fixed-point interval residual-factor Schur Hessian (G3042).
C++ encloses actual projected operator and its derivatives, not just Gram.
All candidate transformations are frozen dyadics; congruence is exact.
"""
from cone3037_wide_parametric import *
from cone3030_parametric_branches import rho,tr
from cone3025_quad_crossing import Z, dot, mvZ, invZ
from cone3036_conditioned_schur import gram,flattened,replay
from pathlib import Path
import json
boxes=json.loads(Path('cone3037_wide_parametric_boxes.json').read_text())
def transfer(q,T):
    inp=''.join(ipt(x)+'\n' for x in q)+''.join(ipt(v.r)+' '+ipt(v.i)+'\n' for row in T for v in row)
    p=subprocess.run(['./cone3042_transfer_jet'],input=inp,text=True,capture_output=True,check=True)
    g=[[[Z() for _ in range(4)] for __ in range(32)] for ___ in range(21)]
    seen=set()
    for row in p.stdout.splitlines():
        i,j,k,*a=row.split();i,j,k=map(int,(i,j,k));assert (i,j,k) not in seen;seen.add((i,j,k))
        v=Z(ri(*a[:2]),ri(*a[2:]))
        if k:v=v*(256 if k<=5 else (65536*(2 if pairs[k-6][0]==pairs[k-6][1] else 1)))
        g[k][i][j]=v
    assert len(seen)==32*4*21
    return g
def lincomb(A,p):
    return [[sum((z[i][j]*v for z,v in zip(A,p)),Z()) for j in range(4)] for i in range(32)]
def inter_i(a,b):
    return I.raw(max(a.a,b.a),min(a.b,b.b))
def inter_z(a,b):
    return Z(inter_i(a.r,b.r),inter_i(a.i,b.i))
def subvec(a,b):return [x-y for x,y in zip(a,b)]
def addvec(a,b):return [x+y for x,y in zip(a,b)]
def narrow(g,c,Q,q0):
    # Mean-value enclosures in actual {x,y,z,t,omega}. Intersection optional.
    d=[Z(a-b) for a,b in zip(Q,q0)]
    for k in range(6):
        gs=g[1:6] if k==0 else [g[6+pairs.index((min(k-1,j),max(k-1,j)))] for j in range(5)]
        for i in range(32):
            for j in range(4):
                enc=c[k][i][j]+sum((m[i][j]*z for m,z in zip(gs,d)),Z())
                g[k][i][j]=inter_z(g[k][i][j],enc)
    return g
def schur(g,K,lam,dirs):
    C=g[0];Ct=[r[1:] for r in C];Ca=zadj(Ct)
    H0=zmul(zadj(C),C)
    H=[[H0[i][j]-K[i][j]*Z(lam) for j in range(4)] for i in range(4)]
    B=[r[1:] for r in H[1:]];Ai=invZ(B)
    v=[Z(1)]+mvZ(Ai,[-H[i][0] for i in range(1,4)])
    Kv=mvZ(K,v);n=dot(v,Kv).r;assert n.a>0
    a=mvZ(C,v)
    # S = v*H v, write as small residual norm minus lambda metric.
    sval=dot(a,a).r-lam*n
    D=[lincomb(g[1:6],[Z(x) for x in p]) for p in dirs]
    bi=[mvZ(m,v) for m in D]
    Ci=[ [r[1:] for r in m] for m in D ]
    di=[addvec(mvZ(Ca,b),mvZ(zadj(M),a)) for b,M in zip(bi,Ci)]
    ui=[mvZ(Ai,d) for d in di]
    rr=[subvec(b,mvZ(Ct,u)) for b,u in zip(bi,ui)]
    Kbb=[r[1:] for r in K[1:]]
    grad=[2*dot(a,b).r for b in bi]
    m=len(dirs)
    HH=[[I() for _ in range(m)] for _ in range(m)]
    for i in range(m):
        for j in range(i,m):
            p,q=dirs[i],dirs[j]
            weights=[Z(p[k]*q[l] if k==l else p[k]*q[l]+p[l]*q[k]) for k,l in pairs]
            DD=lincomb(g[6:],weights)
            # S_ij/2 = r_i^*r_j + a^*(A_ij v-C_i u_j-C_j u_i)
            #            - lambda u_i^* Kbb u_j (real part).
            z=subvec(subvec(mvZ(DD,v),mvZ(Ci[i],ui[j])),mvZ(Ci[j],ui[i]))
            HH[i][j]=HH[j][i]=2*(dot(rr[i],rr[j]).r+dot(a,z).r-lam*dot(ui[i],mvZ(Kbb,ui[j])).r)
    return HH,grad,n,sval
def identity(n):return [[I(int(i==j)) for i in range(5)] for j in range(n)]
def propose(g,K,lam,n):
    H,_,_,_=schur(g,K,lam,identity(n))
    eig,Q=mp.eigsy(midpoint(H));assert min(eig)>0
    P=[[point(Q[i,j]/mp.sqrt(eig[j])) for i in range(n)]+[I() for i in range(5-n)] for j in range(n)]
    # exact rank check (square leading n x n)
    from cone2988_stationary_krawczyk import det
    determinant=det([p[:n] for p in P]);assert determinant.a*determinant.b>0
    return P,eig,H
def run(face):
    T,K=loadT(face);name='aligned' if face else 'separated';rad=boxes[name]['radii'];W=I.raw(*boxes['common'])
    q0=qcenter(face);dims=3 if face else 4
    lam=I.raw(cen[7]-rad[-1],cen[7]+rad[-1])
    c=transfer(q0,T);P,eig,H=propose(c,K,I.raw(cen[7]),dims)
    _,_,H0,*_=branch(q0,I.raw(cen[7]),T,K,list(range(dims)))
    for r,s in zip(H,H0):
        for a,b in zip(r,s):assert a.a<=b.b and b.a<=a.b
    print(name,'center eigenvalues',*[float(x) for x in eig], 'point formula cross-check PASS',flush=True)
    for bits in (15,18,21,24,27,30):
        r=S>>bits
        if max(rad[:dims])>=r:continue
        Q=[I.raw(a.a-r,a.a+r) for a in q0[:4]]
        if face:Q[3]=I.raw(S-r,S)
        Q+=[W]
        try:
            g=narrow(transfer(Q,T),c,Q,q0)
            dirs=P+([identity(4)[3]] if face else [])
            HH,gr,n,sval=schur(g,K,lam,dirs)
            HH=[r[:dims] for r in HH[:dims]]
            e=rho([[I(int(i==j))-x for j,x in enumerate(row)] for i,row in enumerate(HH)])
            norm=gr[-1]/n if face else I()
            ok=e<1 and (not face or norm.b<0)
            print(name,'bits',bits,'radius',float(F(r,S)),'residual',float(e),'normal',norm.show(),'PASS',ok,flush=True)
            if ok:return bits
        except AssertionError as exc:print(name,'bits',bits,'failed interval assertion',str(exc),flush=True)
    return None
if __name__=='__main__':
    with ThreadPoolExecutor(2) as pool:results=list(pool.map(run,[True,False]))
    print('certified radius bits',results,flush=True)
