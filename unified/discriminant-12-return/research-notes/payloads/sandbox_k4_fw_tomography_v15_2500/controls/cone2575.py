import numpy as np
from scipy.integrate import solve_ivp, quad
from scipy.linalg import expm
from hashlib import sha256
from pathlib import Path
G=np.diag([-1.,1.,1.,1.]); I=np.eye(4); E=I[:,1:]; J=np.array([[0.,-1.,0.],[1.,0.,0.],[0.,0.,0.]])
def K(v):
    C=np.zeros((4,4)); C[0,1:]=v; C[1:,0]=v; return C

def path(s,b,sg):
    theta=2*np.pi*(3*s*s-2*s**3); dtheta=12*np.pi*s*(1-s)
    speed=4*b*s*(1-s); dspeed=4*b*(1-2*s)
    e=np.array([np.cos(theta),sg*np.sin(theta),0.]); ep=np.array([-np.sin(theta),sg*np.cos(theta),0.])
    v=speed*e; dv=dspeed*e+speed*dtheta*ep
    return v,dv

def transport(b,sg,alpha):
    def rhs(s,Y):
        v,dv=path(s,b,sg); gam=1/np.sqrt(1-v@v); dg=gam**3*(v@dv)
        U=gam*np.r_[1.,v]; dU=dg*np.r_[1.,v]+gam*np.r_[0.,dv]
        C=alpha*K(v); A=dU+C@U
        F=np.outer(U,A@G)-np.outer(A,U@G)-C
        return (F@Y.reshape(4,3)).ravel()
    sol=solve_ivp(rhs,[0,1],E.ravel(),method='DOP853',rtol=2e-12,atol=2e-14)
    assert sol.success
    return sol.y[:,-1].reshape(4,3)

err=flaterr=gram=temporal=0.; count=0
for b in [.05,.2,.4,.6,.8]:
    theta=quad(lambda s:(1/np.sqrt(1-(4*b*s*(1-s))**2)-1)*12*np.pi*s*(1-s),0,1,epsabs=1e-13)[0]
    flat={sg:transport(b,sg,0.) for sg in [-1,1]}
    for alpha in [.01,.08,.3,1.]:
        out={sg:transport(b,sg,alpha) for sg in [-1,1]}
        for sg in [-1,1]:
            W=out[sg]; expected=expm(-sg*theta*J)
            err=max(err,np.max(abs(W[1:]-expected)))
            flaterr=max(flaterr,np.max(abs(W-flat[sg])))
            gram=max(gram,np.max(abs(W.T@G@W-np.eye(3))))
            temporal=max(temporal,np.max(abs(W[0])))
            count+=1
        rel=out[-1][1:].T@out[1][1:]
        assert np.max(abs(rel-expm(-2*theta*J)))<1e-9
    print('peak speed',b,'one-arm angle deg',np.degrees(theta),'relative angle deg',2*np.degrees(theta))
assert max(err,flaterr,gram,temporal)<1e-9
print('FLRW runs',count,'flat runs',10,'analytic error',err,'matched flat difference',flaterr,'Gram error',gram,'endpoint time component',temporal)
# t0=1; alpha=log(tf/t0). Flat comparator duration tf-t0.
alpha=.08; b=.6
proper=quad(lambda s:alpha*np.exp(alpha*s)*np.sqrt(1-(4*b*s*(1-s))**2),0,1)[0]
flatproper=np.expm1(alpha)*quad(lambda s:np.sqrt(1-(4*b*s*(1-s))**2),0,1)[0]
print('sample proper clocks FLRW',proper,'flat',flatproper)
print('sha256',sha256(Path(__file__).read_bytes()).hexdigest())
