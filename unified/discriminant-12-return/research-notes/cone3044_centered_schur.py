"""A full-dimensional, centered Schur Hessian certificate.
Bound third derivatives of the residual-factored Schur complement on a box,
then integrate them from the fixed center; retain exact parameter lambda.
At the aligned branch, tangent gradient vanishes and normal gradient is
negative at boundary t=1. Full convexity suffices, without uniform normal sign.
"""
from cone3043_centered_third import *
from collections import defaultdict
def plus(*vs):return [sum(z,Z()) for z in zip(*vs)]
def minus(a,*vs):return plus(a,*[[-x for x in v] for v in vs])
def tailmat(A):return [r[1:] for r in A]
def coeffs(ds):
    w=defaultdict(I)
    from itertools import product
    for e in product(range(5),repeat=len(ds)):
        z=I(1)
        for p,j in zip(ds,e):z=z*p[j]
        if z.a or z.b:w[tuple(sorted(e))]+=z
    return w
def deriv(g,*ds):
    w=coeffs(ds)
    return lincomb([g[multi.index(e)] for e in w],[Z(w[e]) for e in w])
def factor(g,K,lam,dirs):
    C=g[0];Ct=tailmat(C);Ca=zadj(Ct);Ka=tailmat(K[1:])
    H0=zmul(zadj(C),C)
    H=[[H0[i][j]-K[i][j]*Z(lam) for j in range(4)] for i in range(4)]
    B=[r[1:] for r in H[1:]];A=invZ(B)
    v=[Z(1)]+mvZ(A,[-H[i][0] for i in range(1,4)])
    a=mvZ(C,v)
    d=[deriv(g,p) for p in dirs];Ci=[tailmat(m) for m in d]
    bi=[mvZ(M,v) for M in d]
    ui=[mvZ(A,plus(mvZ(Ca,b),mvZ(zadj(c),a))) for b,c in zip(bi,Ci)]
    ri=[minus(b,mvZ(Ct,u)) for b,u in zip(bi,ui)]
    return C,Ct,Ca,Ka,A,v,a,Ci,ui,ri
def third_bounds(g,K,lam,P):
    # 4 fixed congruence directions plus 5 coordinate directions (incl. omega).
    dirs=P+identity(5);m=len(P);n=len(dirs)
    C,Ct,Ca,Ka,A,v,a,Ci,ui,rr=factor(g,K,lam,dirs)
    D={};Zs={};U={};R={}
    def second(i,j):
        key=(min(i,j),max(i,j))
        if key not in D:
            ij=deriv(g,dirs[i],dirs[j]);D[key]=tailmat(ij)
            z=minus(mvZ(ij,v),mvZ(Ci[i],ui[j]),mvZ(Ci[j],ui[i]));Zs[key]=z
            u=mvZ(A,plus(mvZ(zadj(Ci[j]),rr[i]),mvZ(Ca,z),mvZ(zadj(D[key]),a),mvZ(zadj(Ci[i]),rr[j])));U[key]=u
            R[key]=minus(z,mvZ(Ct,u))
        return key
    out={}
    for i in range(m):
        for j in range(i,m):
            ij=second(i,j)
            for k in range(m,n):
                ik=second(i,k);jk=second(j,k)
                D3=deriv(g,dirs[i],dirs[j],dirs[k])
                z3=minus(mvZ(D3,v),mvZ(D[ij],ui[k]),mvZ(D[ik],ui[j]),mvZ(D[jk],ui[i]),mvZ(Ci[i],U[jk]),mvZ(Ci[j],U[ik]))
                out[i,j,k-m]=2*(dot(R[ik],rr[j]).r+dot(rr[i],R[jk]).r+dot(rr[k],Zs[ij]).r+dot(a,z3).r-lam*(dot(U[ik],mvZ(Ka,ui[j])).r+dot(ui[i],mvZ(Ka,U[jk])).r))
    return out
def run4(face):
    T,K=loadT(face);name='aligned' if face else 'separated';rad=boxes[name]['radii'];W=I.raw(*boxes['common'])
    q0=qcenter(face);lam=I.raw(cen[7]-rad[-1],cen[7]+rad[-1])
    c=transfer(q0,T);P,eig,_=propose(c,K,I.raw(cen[7]),4)
    Hc,_,_,_=schur(c,K,lam,P)
    print(name,'full curvature eigenvalue proposals',*[float(e) for e in eig],flush=True)
    if face:assert I.raw(*boxes[name]['normal']).b<0
    for bits in ([16 if face else 14] if "--final" in sys.argv else (12,14,16,18,20)):
        r=S>>bits;assert max(rad[:-1])<r
        Q=[I.raw(a.a-r,a.a+r) for a in q0[:4]]
        if face:Q[3]=I.raw(S-r,S)
        Q+=[W]
        try:
            raw=transfer3(Q,T);g=narrow3(raw,c,Q,q0)+raw[21:]
            third=third_bounds(g,K,lam,P)
            d=[a-b for a,b in zip(Q,q0)]
            H=[[Hc[i][j]+sum((third[min(i,j),max(i,j),k]*d[k] for k in range(5)),I()) for j in range(4)] for i in range(4)]
            # Intersect with independent direct residual Hessian enclosure.
            Hd,*_=schur(g[:21],K,lam,P)
            H=[[inter_i(a,b) for a,b in zip(x,y)] for x,y in zip(H,Hd)]
            e=rho([[I(int(i==j))-x for j,x in enumerate(row)] for i,row in enumerate(H)])
            ok=e<1
            print(name,'bits',bits,'radius',float(F(r,S)),'full Hessian residual',float(e),'PASS',ok,flush=True)
            if ok:
                print(name,'exact congruence row bound numerator/denominator',e.numerator,e.denominator,flush=True)
                Path('cone3044_'+name+'_certificate.json').write_text(json.dumps({
                    'bits':bits,'P':[[[z.a,z.b] for z in row] for row in P],
                    'H_congruence':[[[z.a,z.b] for z in row] for row in H],
                    'q':[[z.a,z.b] for z in Q],'lambda':[lam.a,lam.b],
                    'residual':[e.numerator,e.denominator]},indent=2)+'\n')
                return bits
        except (AssertionError,subprocess.CalledProcessError) as exc:print(name,'bits',bits,'failed',str(exc),flush=True)
    return None
if __name__=='__main__':
    with ThreadPoolExecutor(2) as pool:results=list(pool.map(run4,[True,False]))
    print('full convexity radius bits',results,flush=True)
