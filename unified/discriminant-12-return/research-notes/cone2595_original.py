import numpy as np
from scipy.integrate import solve_ivp, quad
from scipy.spatial.transform import Rotation
from hashlib import sha256
from pathlib import Path
# Flat accelerated Fermi coordinates; central proper time t, arbitrary a(t).
eta=np.diag([-1.,1.,1.,1.]); I=np.eye(3); init=np.eye(4)[:,1:]
# a(t)=a0+j*t; jerk in central FW frame.
a0=np.array([.12,-.08,.05]); j=np.array([-.03,.20,.15])
def frame(beta,D,k,sign,jerk):
    e=sign*I[k]
    def rhs(s,Y):
        t=D*s; a=a0+jerk*t
        x=beta*D/np.pi*np.sin(np.pi*s)**2*e
        v=beta*np.sin(2*np.pi*s)*e; acc=2*np.pi*beta/D*np.cos(2*np.pi*s)*e
        N=1+a@x; Nt=jerk@x
        g=eta.copy();g[0,0]=-N*N
        G=np.zeros((4,4,4));G[0,0,0]=Nt/N;G[0,0,1:]=G[0,1:,0]=a/N;G[1:,0,0]=N*a
        V=np.r_[1.,v]; dV=np.r_[0.,acc]
        norm=N*N-v@v; assert norm>0
        gam=norm**-.5; dg=-(N*(Nt+a@v)-v@acc)*gam**3
        U=gam*V; dU=dg*V+gam*dV; C=np.einsum('abc,b->ac',G,V); A=dU+C@U
        F=np.outer(U,A@g)-np.outer(A,U@g)-C
        return (D*F@Y.reshape(4,3)).ravel()
    sol=solve_ivp(rhs,[0,1],init.ravel(),rtol=2e-12,atol=2e-14,method='DOP853'); assert sol.success
    W=sol.y[:,-1].reshape(4,3); assert np.max(abs(W.T@eta@W-I))<1e-9 and np.max(abs(W[0]))<1e-9
    return W[1:]
T=np.column_stack([np.cross(e,j) for e in I]); count=0; records={}; nullmax=0.
for D in [.04,.12]:
    for beta in [.08,.04,.02,.01]:
        for label,jerk in [('jerk',j),('constant',np.zeros(3))]:
            cols=[]
            for k in range(3):
                a=frame(beta,D,k,1,jerk); b=frame(beta,D,k,-1,jerk); count+=2
                cols.append(Rotation.from_matrix(b.T@a).as_rotvec()/(beta*D**2/np.pi))
            M=np.column_stack(cols); target=T if label=='jerk' else np.zeros((3,3)); err=np.linalg.norm(M-target)
            if label=='constant':nullmax=max(nullmax,err)
            else:records[D,beta]=M
            print(D,beta,label,'err',err,'sym',np.linalg.norm((M+M.T)/2))
    rich=(4*records[D,.01]-records[D,.02])/3
    print('Richardson',D,np.linalg.norm(rich-T))
assert np.linalg.norm((4*records[.12,.01]-records[.12,.02])/3-T)<1e-6
print('FW solves',count,'constant acceleration finite speed max',nullmax)
# Direct replay of committed Sandbox summary, no trajectory rerun.
Bw=np.array([[-.0019600402083140424,-.004508195324080616,.0019455747559153518],[-.004508195324080616,.001968702053456057,.0025686778889399357],[.0019455747559153518,.0025686778889399357,-.000008661845142014557]])
Bm=np.array([[-.0020042484352651518,-.004606707833682552,.001987819169173878],[-.004606707833682552,.0020121849200044483,.002623557828039316],[.001987819169173878,.002623557828039316,-.000007718665707799405]])
fm=np.array([-.004220672590296816,.0802082656196462,.056655896601161014]); fw=np.array([-.001876704585664335,.0009941631158218768,-.004808704131883713]);
print('B relative error',np.linalg.norm(Bm-Bw)/np.linalg.norm(Bw),'flux error',np.linalg.norm(fm-fw),'jerk target',(fm-fw)/2)
L=np.log(1.06/1.02); w=lambda s:np.sin(np.pi*s)**2
rho=quad(lambda s:w(s)*np.exp(2*L*s),0,1)[0]/quad(lambda s:w(s)*np.exp(L*s),0,1)[0]
print('background area ratio',rho,'scaled B error',np.linalg.norm(Bm-rho*Bw)/np.linalg.norm(Bw),'unscaled',np.linalg.norm(Bm-Bw))
print('sha256',sha256(Path(__file__).read_bytes()).hexdigest())
