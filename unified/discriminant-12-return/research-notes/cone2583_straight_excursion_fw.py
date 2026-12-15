"""Gates 2583-2585: straight mirrored excursions in synthetic local metrics."""
import numpy as np
from scipy.integrate import solve_ivp, quad
from scipy.spatial.transform import Rotation
from itertools import product
from hashlib import sha256
from pathlib import Path

g0=np.diag([-1.,1.,1.,1.]); I=np.eye(3); initial=np.eye(4)[:,1:]
eps=np.zeros((3,3,3))
for i,j,k in [(0,1,2),(1,2,0),(2,0,1)]:
    eps[i,j,k]=1; eps[i,k,j]=-1
Z=np.zeros((3,3))
MB=np.array([[.04,.07,-.03],[.07,-.02,.05],[-.03,.05,-.02]])
f=np.array([.06,-.08,.1]); MR=.5*np.einsum('ikj,j->ik',eps,f)
E=np.array([[.1,.03,-.02],[.03,-.06,.04],[-.02,.04,-.04]])

def metric(x,M,E):
    A=2/3*np.cross(x,M@x); g=g0.copy(); g[0,0]-=x@E@x; g[0,1:]=g[1:,0]=A
    dg=np.zeros((4,4,4))
    for j in range(3):
        dg[j+1,0,0]=-2*(E@x)[j]
        a=2/3*(np.cross(I[j],M@x)+np.cross(x,M@I[j]))
        dg[j+1,0,1:]=dg[j+1,1:,0]=a
    return g,dg

def connection(g,dg):
    return .5*np.einsum('ad,bdc->abc',np.linalg.inv(g),dg+dg.transpose(2,1,0)-dg.transpose(1,0,2))

def frame(b,D,sg,k,M,E):
    e=sg*I[k]
    def rhs(s,Y):
        x=b*D/np.pi*np.sin(np.pi*s)**2*e
        v=b*np.sin(2*np.pi*s)*e; acc=2*np.pi*b/D*np.cos(2*np.pi*s)*e
        g,dg=metric(x,M,E); G=connection(g,dg); V=np.r_[1.,v]; dV=np.r_[0.,acc]
        norm=-V@g@V; assert norm>0
        gam=norm**-.5; dgdt=np.einsum('k,kij->ij',V,dg)
        dgam=.5*gam**3*(2*dV@g@V+V@dgdt@V)
        U=gam*V; dU=dgam*V+gam*dV; C=np.einsum('abc,b->ac',G,V); A=dU+C@U
        F=np.outer(U,A@g)-np.outer(A,U@g)-C
        return (D*F@Y.reshape(4,3)).ravel()
    sol=solve_ivp(rhs,[0,1],initial.ravel(),method='DOP853',rtol=2e-12,atol=2e-14)
    assert sol.success
    W=sol.y[:,-1].reshape(4,3)
    assert np.max(abs(W[0]))<1e-9 and np.max(abs(W.T@g0@W-I))<1e-9
    return W[1:]

def response(b,D,M,E):
    cols=[]; parity=0.
    for k in range(3):
        plus=frame(b,D,1,k,M,E); minus=frame(b,D,-1,k,M,E)
        rel=minus.T@plus
        cols.append(Rotation.from_matrix(rel).as_rotvec()/(b*D**2/np.pi))
        # Inversion maps + at -M to - at M, spatial endpoint transformation -I.
        inv=frame(b,D,1,k,-M,E)
        parity=max(parity,np.max(abs(inv-minus)))
    return np.column_stack(cols),parity

count=0; maxpar=0.; null=0.; maxflat=0.; records={}
for b in [.08,.04,.02]:
    flat,err=response(b,.12,Z,Z); maxflat=max(maxflat,np.max(abs(flat))); count+=9
    for D in [.12,.06]:
        for label,M,e in [('Weyl',MB,Z),('flux',MR,Z),('electric',Z,E),('combined',MB+MR,E)]:
            T,err=response(b,D,M,e); maxpar=max(maxpar,err); count+=9
            records[b,D,label]=T
            if label=='electric': null=max(null,np.max(abs(T)))
            B=(T+T.T)/2; flux=np.einsum('ikj,ik->j',eps,T)
            print(f'beta={b:.2f} D={D:.2f} {label:8s} matrix_err={np.linalg.norm(T-M):.9g} B_err={np.linalg.norm(B-(M+M.T)/2):.9g} flux_err={np.linalg.norm(flux-np.einsum("ikj,ik->j",eps,M)):.9g}')
            if label=='combined' and b==.02 and D==.06: print('combined recovered M=',T.tolist(),'B=',B.tolist(),'flux=',flux.tolist())
assert maxpar<1e-10 and null<1e-7 and maxflat<1e-7
print('runs',count,'parity error',maxpar,'electric null normalized',null,'flat null normalized',maxflat)
for D in [.12,.06]:
    for label,M in [('Weyl',MB),('flux',MR),('combined',MB+MR)]:
        for b in [.08,.04]:
            rich=(4*records[b/2,D,label]-records[b,D,label])/3
            print('Richardson',D,label,b,'error',np.linalg.norm(rich-M))
mu2=quad(lambda s:2*np.sin(np.pi*s)**2*(s-.5)**2,0,1,epsabs=1e-14)[0]
assert abs(mu2-(1/12-1/(2*np.pi**2)))<1e-14
print('time window second central moment',mu2)
print('sha256',sha256(Path(__file__).read_bytes()).hexdigest())
