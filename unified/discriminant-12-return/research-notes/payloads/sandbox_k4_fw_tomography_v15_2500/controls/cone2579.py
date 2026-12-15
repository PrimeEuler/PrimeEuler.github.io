import numpy as np
from scipy.integrate import solve_ivp,quad
from scipy.spatial.transform import Rotation
from itertools import product
from hashlib import sha256
from pathlib import Path
# R^a_bmn=partial_m Gamma^a_nb-partial_n Gamma^a_mb + ...
g0=np.diag([-1.,1,1,1]); I=np.eye(3); initial=np.eye(4)[:,1:]
eps=np.zeros((3,3,3))
for i,j,k in [(0,1,2),(1,2,0),(2,0,1)]: eps[i,j,k]=1;eps[i,k,j]=-1
# g00=-1-x.E.x; g0i=(2/3) x cross (M x); gij=delta_ij. tr M=0.
def metric(x,M,E):
    A=2/3*np.cross(x,M@x); g=g0.copy(); g[0,0]-=x@E@x;g[0,1:]=g[1:,0]=A
    dg=np.zeros((4,4,4)) # derivative index first
    for j in range(3):
        dg[j+1,0,0]=-2*(E@x)[j]
        a=2/3*(np.cross(I[j],M@x)+np.cross(x,M@I[j]))
        dg[j+1,0,1:]=dg[j+1,1:,0]=a
    return g,dg

def connection(g,dg):
    return .5*np.einsum('ad,bdc->abc',np.linalg.inv(g),dg+dg.transpose(2,1,0)-dg.transpose(1,0,2))
# direct linear curvature at origin (first derivatives vanish).
def curvature(M,E):
    d2=np.zeros((4,4,4,4))
    for k in range(3): d2[k+1]=metric(I[k],M,E)[1]
    R=np.zeros((4,4,4,4))
    for a,b,c,d in product(range(4),repeat=4):
        R[a,b,c,d]=(d2[c,b,a,d]-d2[c,a,d,b]-d2[d,b,a,c]+d2[d,a,c,b])/2
    Ric=np.einsum('ac,abcd->bd',g0,R); scalar=np.sum(g0*Ric)
    W=R.copy()
    for a,b,c,d in product(range(4),repeat=4):
        W[a,b,c,d]-=.5*(g0[a,c]*Ric[b,d]-g0[a,d]*Ric[b,c]-g0[b,c]*Ric[a,d]+g0[b,d]*Ric[a,c])-scalar/6*(g0[a,c]*g0[b,d]-g0[a,d]*g0[b,c])
    mixed=-.5*np.einsum('iab,abk->ik',eps,R[1:,1:,0,1:])
    B=.5*np.einsum('iab,kab->ki',eps,W[1:,0,1:,1:])
    assert np.max(abs(mixed-M))<1e-13
    assert np.max(abs(mixed-B.T-.5*np.einsum('ikj,j->ik',eps,Ric[0,1:])))<1e-13
    assert np.max(abs(R+R.transpose(1,0,2,3)))<1e-13
    return B,Ric

def path(s,b,D,sg):
    r=b*D/(3*np.pi); th=2*np.pi*(3*s*s-2*s**3); w=12*np.pi*s*(1-s); wd=12*np.pi*(1-2*s)
    x=r*np.array([np.sin(th),sg*(1-np.cos(th)),0.]); e=np.array([np.cos(th),sg*np.sin(th),0.]); ep=np.array([-np.sin(th),sg*np.cos(th),0.])
    return x,r*w/D*e,r/D**2*(wd*e+w*w*ep)

def frame(b,D,sg,M,E):
    def rhs(s,Y):
        x,v,acc=path(s,b,D,sg); g,dg=metric(x,M,E); G=connection(g,dg); V=np.r_[1.,v]; dV=np.r_[0.,acc]
        norm=-V@g@V; assert norm>0
        gam=norm**-.5; dgdt=np.einsum('k,kij->ij',V,dg)
        dgam=.5*gam**3*(2*dV@g@V+V@dgdt@V)
        U=gam*V; dU=dgam*V+gam*dV; C=np.einsum('abc,b->ac',G,V); A=dU+C@U
        F=np.outer(U,A@g)-np.outer(A,U@g)-C
        return (D*F@Y.reshape(4,3)).ravel()
    sol=solve_ivp(rhs,[0,1],initial.ravel(),method='DOP853',rtol=3e-12,atol=3e-14)
    assert sol.success
    W=sol.y[:,-1].reshape(4,3)
    assert np.max(abs(W[0]))<1e-9 and np.max(abs(W.T@g0@W-I))<1e-9
    return W[1:]

Z=np.zeros((3,3)); MB=np.array([[.04,.07,-.03],[.07,-.02,.05],[-.03,.05,-.02]])
MR=.5*np.einsum('ikj,j->ik',eps,np.array([.06,-.08,.1])); E=np.diag([.1,-.06,-.04])
for name,M,e in [('Weyl',MB,Z),('flux',MR,Z),('electric',Z,E)]:
    B,Ric=curvature(M,e); print(name,'B=',B.tolist(),'Ric0i=',Ric[0,1:].tolist())
C=quad(lambda s:1-np.cos(2*np.pi*(3*s*s-2*s**3)),0,1,epsabs=1e-13)[0]
print('time-area constant',C)
for D in [.12,.06]:
 for b in [.08,.04,.02]:
    F={sg:frame(b,D,sg,Z,Z) for sg in [-1,1]}; rel0=F[-1].T@F[1]
    for name,M,e in [('Weyl',MB,Z),('flux',MR,Z),('electric',Z,E)]:
        W={sg:frame(b,D,sg,M,e) for sg in [-1,1]}; rel=W[-1].T@W[1]
        # group residual, expressed in common initial frame convention; low speed difference O(beta²) from reference rotation
        rv=Rotation.from_matrix(rel0.T@rel).as_rotvec()
        area=2*b*D**2*C/(3*np.pi); target=M[:,1]*area
        print(f'{D:.2f} {b:.2f} {name:8s} response/area {rv/area} error {np.linalg.norm(rv/area-M[:,1]):.9g}')
print('sha256',sha256(Path(__file__).read_bytes()).hexdigest())
