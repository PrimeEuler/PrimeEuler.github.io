import numpy as np
from scipy.integrate import solve_ivp
from scipy.spatial.transform import Rotation
from numpy.polynomial.legendre import leggauss
from itertools import product
I=np.eye(3); eta=np.diag([-1.,1.,1.,1.]); init=np.eye(4)[:,1:]
eps=np.zeros((3,3,3))
for i,j,k in [(0,1,2),(1,2,0),(2,0,1)]: eps[i,j,k]=1; eps[i,k,j]=-1
a0=np.array([.12,-.08,.05]); jerk=np.array([-.03,.20,.15])
E=np.array([[.1,.03,-.02],[.03,-.06,.04],[-.02,.04,-.04]])
B=np.array([[.04,.07,-.03],[.07,-.02,.05],[-.03,.05,-.02]])
M=B+.5*np.einsum('ikj,j->ik',eps,[.06,-.08,.1]); Z=np.zeros((3,3))
def metric(t,x,E,M):
    a=a0+jerk*t; N=1+a@x+.5*x@E@x; Nx=a+E@x
    g=eta.copy(); g[0,0]=-N*N; g[0,1:]=g[1:,0]=2/3*np.cross(x,M@x)
    dg=np.zeros((4,4,4)); dg[0,0,0]=-2*N*(jerk@x); dg[1:,0,0]=-2*N*Nx
    for k in range(3): dg[k+1,0,1:]=dg[k+1,1:,0]=2/3*(np.cross(I[k],M@x)+np.cross(x,M@I[k]))
    return g,dg
def conn(g,dg):
    return .5*np.einsum('ad,bdc->abc',np.linalg.inv(g),dg+dg.transpose(2,1,0)-dg.transpose(1,0,2))
def kin(s,b,D,k,sign,E,M):
    e=sign*I[k]; t=D*s; x=b*D/np.pi*np.sin(np.pi*s)**2*e
    v=b*np.sin(2*np.pi*s)*e; dv=2*np.pi*b/D*np.cos(2*np.pi*s)*e
    g,dg=metric(t,x,E,M); G=conn(g,dg); V=np.r_[1.,v]; dV=np.r_[0.,dv]; norm=-V@g@V; assert norm>0
    p=norm**-.5; dp=.5*p**3*(2*dV@g@V+np.einsum('i,kij,j,k',V,dg,V,V))
    U=p*V; C=np.einsum('abc,b->ac',G,V); A=dp*V+p*dV+C@U
    F=np.outer(U,A@g)-np.outer(A,U@g)-C
    # Proper accelerometer in canonical rest frame of slice-normal tetrad.
    inv=np.linalg.inv(g); N=1/np.sqrt(-inv[0,0]); T=np.eye(4); T[:,0]=N*inv[:,0]*(-1)
    uh=np.linalg.solve(T,U); aa=np.linalg.solve(T,p*A); vel=uh[1:]/uh[0]; gam=uh[0]
    ar=-gam*vel*aa[0]+aa[1:]+gam*gam/(gam+1)*vel*(vel@aa[1:])
    return F,ar

def run(b,D,k,sign,E,M):
    sol=solve_ivp(lambda s,y:(D*kin(s,b,D,k,sign,E,M)[0]@y.reshape(4,3)).ravel(),[0,1],init.ravel(),method='DOP853',rtol=2e-12,atol=2e-14)
    assert sol.success; W=sol.y[:,-1].reshape(4,3)
    assert np.max(abs(W.T@eta@W-I))<1e-9 and np.max(abs(W[0]))<1e-9
    return W[1:]

nodes,weights=leggauss(48); ss=(nodes+1)/2; weights=weights/2
for label,EE,MM in [('flat',Z,Z),('combined',E,M)]:
    records={}
    for D in [.06,.12]:
        for b in [.08,.04,.02,.01]:
            raw=[]; corr=[]; oracle=[]; area=b*D*D/np.pi
            for k in range(3):
                p=run(b,D,k,1,EE,MM); m=run(b,D,k,-1,EE,MM)
                rv=Rotation.from_matrix(m.T@p).as_rotvec()/area
                vals=[]; exact=[]
                for s in ss:
                    aa=(kin(s,b,D,k,1,EE,MM)[1]+kin(s,b,D,k,-1,EE,MM)[1])/2
                    dx=2*b*np.sin(2*np.pi*s)*I[k]
                    vals.append(np.cross(aa,dx)); exact.append(np.cross(a0+jerk*D*s,dx))
                raw.append(rv); corr.append(rv-D*(weights@np.array(vals))/area); oracle.append(rv-D*(weights@np.array(exact))/area)
            raw=np.array(raw).T; corr=np.array(corr).T; oracle=np.array(oracle).T
            records[D,b]=corr
            print(label,D,b,'raw',np.linalg.norm(raw-MM),'mean-corrected',np.linalg.norm(corr-MM),'central-corrected',np.linalg.norm(oracle-MM))
        rich=(4*records[D,.01]-records[D,.02])/3
        print(label,D,'Richardson',np.linalg.norm(rich-MM)); assert np.linalg.norm(rich-MM)<1e-4
# Exact lapse-weighted stationary accelerator contrast in quadratic lapse controls.
for d in [.1,.05,.01,.005]:
    err=0.
    for t,k in product([.02,.06,.1],range(3)):
        a=a0+jerk*t; x=d*I[k]; Np=1+a@x+.5*x@E@x; Nm=1-a@x+.5*x@E@x
        ap=(a+E@x)/Np; am=(a-E@x)/Nm
        err=max(err,np.linalg.norm((Np*ap-Nm*am)/(2*d)-E[:,k]))
    print('lapse weighted',d,err); assert err<1e-13
# Full Riemann block inversion using electric, mixed, even optical screens.
rng=np.random.default_rng(2603); worst=0.
for _ in range(200):
    Q=rng.normal(size=(3,3)); EE=(Q+Q.T)/2; Q=rng.normal(size=(3,3)); KK=(Q+Q.T)/2
    MM=rng.normal(size=(3,3)); MM-=I*np.trace(MM)/3
    R=np.zeros((4,4,4,4)); R[1:,0,1:,0]=EE; R[0,1:,1:,0]=-EE; R[1:,0,0,1:]=-EE; R[0,1:,0,1:]=EE
    R[1:,1:,0,1:]=-np.einsum('iab,ik->abk',eps,MM); R[1:,1:,1:,0]=-R[1:,1:,0,1:]; R[0,1:,1:,1:]=R[1:,1:,0,1:].transpose(2,0,1); R[1:,0,1:,1:]=-R[0,1:,1:,1:]
    R[1:,1:,1:,1:]=np.einsum('iab,jcd,ij->abcd',eps,eps,KK)
    assert np.max(abs(R+R.transpose(0,2,3,1)+R.transpose(0,3,1,2)))<1e-12
    out=np.zeros((3,3)); count=np.zeros((3,3))
    for k in range(3):
        a,b=(k+1)%3,(k+2)%3; ind=[a+1,b+1]; O=[]
        for sg in [1,-1]:
            l=np.r_[1.,sg*I[k]]; O.append(np.einsum('ambn,m,n->ab',R[np.ix_(ind,range(4),ind,range(4))],l,l))
        S=(O[0]+O[1])/2-EE[np.ix_([a,b],[a,b])]
        for i,j,val in [(b,b,S[0,0]),(a,a,S[1,1]),(a,b,-S[0,1]),(b,a,-S[1,0])]: out[i,j]+=val; count[i,j]+=1
    out/=count; worst=max(worst,np.max(abs(out-KK)))
print('200 full curvature block controls, max spatial-block error',worst); assert worst<1e-12
# Direct independent central Riemann check, including nonzero acceleration connection.
for t in [.02,.06,.1]:
    x=np.zeros(4); x[0]=t; h=1e-5; g,dg=metric(t,x[1:],E,M); G=conn(g,dg)
    dG=np.array([(conn(*metric(*(lambda y:(y[0],y[1:]))(x+h*np.eye(4)[k]),E,M))-conn(*metric(*(lambda y:(y[0],y[1:]))(x-h*np.eye(4)[k]),E,M)))/(2*h) for k in range(4)])
    R=np.einsum('ae,ebcd->abcd',g,dG.transpose(1,2,0,3)-dG.transpose(1,2,3,0)+np.einsum('ace,edb->abcd',G,G)-np.einsum('ade,ecb->abcd',G,G))
    errE=np.max(abs(R[1:,0,1:,0]-E)); errM=np.max(abs(-.5*np.einsum('iab,abk->ik',eps,R[1:,1:,0,1:])-M))
    print('central curvature independent FD',t,errE,errM); assert max(errE,errM)<1e-8
