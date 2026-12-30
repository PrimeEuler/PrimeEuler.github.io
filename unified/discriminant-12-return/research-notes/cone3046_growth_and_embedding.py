"""Exact collar accounting, canonical embedding, and quantitative eigenvalue growth.
Requires G3044 --final exact replay payloads. Positive Schur corner certified
directly over each full box; exact Gershgorin/Frobenius bounds suffice.
"""
from cone3042_residual_hessian import *
from cone2988_stationary_krawczyk import det
def fup(x):return F(x.absup(),S)
def znorm2(z):return fup(z.r)**2+fup(z.i)**2
def zabs1(z):return fup(z.r)+fup(z.i)
def swap(q):
    x,y,z,t=q;assert z.a*z.b>0
    return [-y/z,x/z,-I(1)/z,t]
def inc(a,r):return I.raw(a.a-r,a.b+r)
def inside(a,b):return b.a<=a.a<=a.b<=b.b
def check(face):
    name='aligned' if face else 'separated'
    payload=json.loads(Path('cone3044_'+name+'_certificate.json').read_text())
    P=[[I.raw(*z) for z in row] for row in payload['P']]
    H=[[I.raw(*z) for z in row] for row in payload['H_congruence']]
    e=rho([[I(int(i==j))-z for j,z in enumerate(row)] for i,row in enumerate(H)])
    assert e==F(*payload['residual'])<1
    d=det([r[:4] for r in P]);assert d.a*d.b>0
    pnorm=sum(fup(z)**2 for r in P for z in r[:4]);m=(1-e)/pnorm;assert m>0
    Q=[I.raw(*z) for z in payload['q']];lam=I.raw(*payload['lambda'])
    q0=qcenter(face);rad=boxes[name]['radii'];r=S>>payload['bits']
    assert all(inside(inc(z,h),b) for z,h,b in zip(q0[:3 if face else 4],rad[:-1],Q))
    if face:assert I.raw(*boxes[name]['normal']).b<0 and Q[3].b==S
    T,K=loadT(face)
    g=narrow(transfer(Q,T),transfer(q0,T),Q,q0)[0]
    G=zmul(zadj(g),g);M=[[G[i][j]-K[i][j]*Z(lam) for j in range(4)] for i in range(4)]
    B=[r[1:] for r in M[1:]];v=mvZ(invZ(B),[-M[i][0] for i in range(1,4)])
    b=min(F(B[i][i].r.a,S)-sum(zabs1(B[i][j]) for j in range(3) if j!=i) for i in range(3));assert b>0
    tn=sum(znorm2(z) for r in T for z in r);ell=4+sum(znorm2(z) for z in v)
    # distance between any pair of points within Q <= sqrt(4*(2r)^2).
    # Therefore entire collar m*d^2/2 < b, so the min(S,b) >= m*d^2/2.
    assert m*8*F(r,S)**2<b
    kappa=m/(2*tn*ell)
    # Store a conservative dyadic lower bound (rather than display rounding).
    kint=(kappa*S).__floor__();assert kint>0
    print(name,'homogeneous radius',float(F(r,S)),'Hessian eigenvalue lower',float(m),'corner lower',float(b),'T frobenius squared upper',float(tn),'L inverse frobenius squared upper',float(ell),flush=True)
    print(name,'lambda_min(q)-lambda_branch >= (',kint,'/2^160) * ||q-q_branch||_2^2; approximate coefficient',float(F(kint,S)),flush=True)
    if not face:
        canon=swap(q0[:4]);rc=r//2
        CQ=[inc(z,rc) for z in canon];back=swap(CQ)
        assert all(inside(x,y) for x,y in zip(back,Q))
        root=swap([inc(z,h) for z,h in zip(q0[:4],rad[:-1])])
        assert all(inside(x,y) for x,y in zip(root,CQ))
        assert all(-S<=x.a<=x.b<=S for x in CQ)
        print('canonical radius',float(F(rc,S)),'canonical center numerators / 2^160',[(z.a,z.b) for z in canon],flush=True)
        print('canonical enclosure mapped back to certified homogeneous collar; whole parametric root inside',flush=True)
    else:
        assert all(-S<=a.a<=a.b<=S for a in Q[:4])
    return kint
if __name__=='__main__':
    with ThreadPoolExecutor(2) as pool:list(pool.map(check,[True,False]))
