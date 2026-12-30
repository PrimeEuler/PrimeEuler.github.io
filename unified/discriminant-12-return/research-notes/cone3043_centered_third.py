"""Third-order transfer-jet mean-value enclosure: preserve second-order and
first-order coefficient cancellations before restricting the Hessian."""
from cone3042_residual_hessian import *
from itertools import combinations_with_replacement
from math import factorial,prod
from collections import Counter
multi=[()]+[(i,) for i in range(5)]+pairs+list(combinations_with_replacement(range(5),3))
def transfer3(q,T):
    inp=''.join(ipt(x)+'\n' for x in q)+''.join(ipt(v.r)+' '+ipt(v.i)+'\n' for row in T for v in row)
    p=subprocess.run(['./cone3043_transfer_jet3'],input=inp,text=True,capture_output=True,check=True)
    g=[[[Z() for _ in range(4)] for __ in range(32)] for ___ in range(56)]
    seen=set()
    for row in p.stdout.splitlines():
        i,j,k,*a=row.split();i,j,k=map(int,(i,j,k));assert (i,j,k) not in seen;seen.add((i,j,k))
        v=Z(ri(*a[:2]),ri(*a[2:]))
        m=multi[k];g[k][i][j]=v*(256**len(m)*prod(factorial(t) for t in Counter(m).values()))
    assert len(seen)==32*4*56
    return g
def narrow3(g,c,Q,q0):
    # First tighten second, then first, then value, by respective mean-value
    # enclosures on entire convex Q; all tightened derivatives remain valid.
    d=[Z(a-b) for a,b in zip(Q,q0)]
    for k in range(20,-1,-1):
        gs=[g[multi.index(tuple(sorted(multi[k]+(j,))))] for j in range(5)]
        for i in range(32):
            for j in range(4):
                enc=c[k][i][j]+sum((m[i][j]*z for m,z in zip(gs,d)),Z())
                g[k][i][j]=inter_z(g[k][i][j],enc)
    return g[:21]
def run3(face):
    T,K=loadT(face);name='aligned' if face else 'separated';rad=boxes[name]['radii'];W=I.raw(*boxes['common'])
    q0=qcenter(face);dims=3 if face else 4;lam=I.raw(cen[7]-rad[-1],cen[7]+rad[-1])
    c=transfer(q0,T);P,eig,H=propose(c,K,I.raw(cen[7]),dims)
    # Independent overlap of all lower jets between new three-jet evaluator and G3042.
    p=transfer3(q0,T)
    for A,B in zip(c,p[:21]):
        for r,s in zip(A,B):
            for a,b in zip(r,s):inter_z(a,b)
    print(name,'third jet lower order point cross-check PASS',flush=True)
    for bits in (10,12,14,16,18,20,22):
        r=S>>bits
        if max(rad[:dims])>=r:continue
        Q=[I.raw(a.a-r,a.a+r) for a in q0[:4]]
        if face:Q[3]=I.raw(S-r,S)
        Q+=[W]
        try:
            g=narrow3(transfer3(Q,T),c,Q,q0)
            HH,gr,n,sval=schur(g,K,lam,P+([identity(4)[3]] if face else []))
            HH=[r[:dims] for r in HH[:dims]]
            e=rho([[I(int(i==j))-x for j,x in enumerate(row)] for i,row in enumerate(HH)])
            norm=gr[-1]/n if face else I()
            ok=e<1 and (not face or norm.b<0)
            print(name,'bits',bits,'radius',float(F(r,S)),'residual',float(e),'normal',norm.show(),'PASS',ok,flush=True)
            if ok:return bits
        except (AssertionError,subprocess.CalledProcessError) as exc:print(name,'bits',bits,'failed',str(exc),flush=True)
    return None
if __name__=='__main__':
    with ThreadPoolExecutor(2) as pool:r=list(pool.map(run3,[True,False]))
    print('certified radius bits',r,flush=True)
