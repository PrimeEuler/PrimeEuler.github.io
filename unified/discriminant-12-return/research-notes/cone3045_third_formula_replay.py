"""Independent un-factored Gram derivative formula for third Schur derivatives.
Check all 50 directional third derivatives for each candidate at frozen center.
No finite-difference or approximate tolerance acceptance.
"""
from cone3044_centered_schur import *
def gram_deriv(g,*dirs):
    # Leibniz with labeled direction subsets, including repeated directions.
    out=[[Z() for _ in range(4)] for _ in range(4)]
    n=len(dirs)
    for mask in range(1<<n):
        lhs=[p for j,p in enumerate(dirs) if mask>>j&1]
        rhs=[p for j,p in enumerate(dirs) if not(mask>>j&1)]
        A=deriv(g,*lhs) if lhs else g[0]
        B=deriv(g,*rhs) if rhs else g[0]
        term=zmul(zadj(A),B)
        out=[[a+b for a,b in zip(r,s)] for r,s in zip(out,term)]
    return out
def replay3(face):
    T,K=loadT(face);q=qcenter(face);lam=I.raw(cen[7]);g=transfer3(q,T)
    P,_,_=propose(g[:21],K,lam,4)
    test=third_bounds(g,K,lam,P);dirs=P+identity(5);m=4
    G=gram_deriv(g)
    H=[[G[i][j]-K[i][j]*Z(lam) for j in range(4)] for i in range(4)]
    B=[r[1:] for r in H[1:]];A=invZ(B);v=[Z(1)]+mvZ(A,[-H[i][0] for i in range(1,4)])
    J=[gram_deriv(g,p) for p in dirs];d=[mvZ(M,v)[1:] for M in J];u=[mvZ(A,z) for z in d];z={}
    def second(i,j):
        key=(min(i,j),max(i,j))
        if key not in z:z[key]=gram_deriv(g,dirs[i],dirs[j])
        return z[key]
    maxdiff=0
    for i,j,k0 in test:
        k=k0+m;Hij=second(i,j);Hik=second(i,k);Hjk=second(j,k)
        Hijk=gram_deriv(g,dirs[i],dirs[j],dirs[k])
        dik=minus(mvZ(Hik,v)[1:],mvZ(tailmat(J[i][1:]),u[k]))
        djk=minus(mvZ(Hjk,v)[1:],mvZ(tailmat(J[j][1:]),u[k]))
        ujk=mvZ(A,minus(djk,mvZ(tailmat(J[k][1:]),u[j])))
        direct=dot(v,mvZ(Hijk,v)).r-2*dot(u[k],mvZ(Hij,v)[1:]).r-2*(dot(dik,u[j]).r+dot(d[i],ujk).r)
        factored=test[i,j,k0];inter_i(direct,factored)
        maxdiff=max(maxdiff,abs(float(direct.mid()-factored.mid())))
    print('face',face,'third derivative overlap checks',len(test),'max midpoint difference',maxdiff,'PASS',flush=True)
if __name__=='__main__':
    with ThreadPoolExecutor(2) as pool:list(pool.map(replay3,[True,False]))
