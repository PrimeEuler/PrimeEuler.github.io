import numpy as np
from scipy.integrate import solve_ivp
from hashlib import sha256
from pathlib import Path
G=np.diag([-1.,1.,1.,1.]); J=np.zeros((4,4)); J[1,2]=-1; J[2,1]=1
err=0.; match=0.; cons=0.; count=0
# Uniform laboratory magnetic field perpendicular to orbit, qB/m=-1, c=1.
# dphi/dtau=1 and dU/dphi=J U. gmag denotes the gyromagnetic g-factor.
for eta in [.1,.4,.8,1.2,2.,-.8]:
    gam=np.cosh(eta); sh=np.sinh(eta); N=1/gam; beta=np.tanh(eta)
    U0=np.array([gam,sh,0.,0.]); B=np.eye(4); B[:2,:2]=[[gam,sh],[sh,gam]]
    S0=B@np.array([0.,1.,0.,0.]); sphere=2*np.pi*(1-N)
    for gmag in [0.,1.,2.,2*beta*beta]:
        def rhs(phi,y):
            U,S=y[:4],y[4:]; dU=J@U
            dS=gmag/2*(J@S)+(1-gmag/2)*U*(S@G@dU)
            return np.r_[dU,dS]
        sol=solve_ivp(rhs,[0,2*np.pi],np.r_[U0,S0],rtol=2e-12,atol=2e-14,method='DOP853',dense_output=True); assert sol.success
        U,S=sol.y[:4,-1],sol.y[4:,-1]; p=np.linalg.solve(B,S)
        angle=2*np.pi*(1+(gmag/2-1)*gam); expected=np.array([0.,np.cos(angle),np.sin(angle),0.])
        err=max(err,np.linalg.norm(U-U0),np.linalg.norm(p-expected))
        for y in sol.sol(np.linspace(0,2*np.pi,33)).T:
            U,S=y[:4],y[4:]; cons=max(cons,abs(U@G@U+1),abs(S@G@S-1),abs(U@G@S))
        if gmag==2*beta*beta:
            match=max(match,np.linalg.norm(p-np.array([0.,np.cos(sphere),np.sin(sphere),0.]))); print('eta',eta,'g_required',gmag,'sphere angle',sphere)
        count+=1
assert max(err,match,cons)<1e-8
print('BMT controls',count,'analytic error',err,'sphere matching error',match,'constraints',cons)
print('sha256',sha256(Path(__file__).read_bytes()).hexdigest())
