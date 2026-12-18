"""Independent numerical full-tensor ODE control of conserved anchor."""
import numpy as np
from scipy.integrate import solve_ivp
from cone2707_conserved_anchor import mode
rng=np.random.default_rng(2709)
def stf(M):return M-np.trace(M)/3*np.eye(3)
def calc(q,r0,S0,t):
    L=q@q
    def rhs(s,Y):
        U=Y[:9].reshape(3,3);Ud=Y[9:18].reshape(3,3);r=Y[18];J=Y[19:]
        D=stf(np.outer(q,U@q)+np.outer(U@q,q))
        Udd=-2*Ud-(2+3*L)*U+1.5*D-18*np.exp(-2*s)*S0
        return np.r_[Ud.ravel(),Udd.ravel(),-q@J,3*S0@q+r*q]
    s=np.log(t);Y0=np.r_[np.zeros(18),r0,np.zeros(3)]
    sol=solve_ivp(rhs,(0,s),Y0,method='DOP853',rtol=2.3e-14,atol=1e-16)
    assert sol.success
    V=sol.y[:,-1];U=V[:9].reshape(3,3);Ud=V[9:18].reshape(3,3);r=V[18];J=V[19:]
    H=stf(np.outer(q,q));D=stf(np.outer(q,Ud@q)+np.outer(Ud@q,q))
    R1=H*(3/t**2*r-q@U@q/2)/(1+L)
    R2=(D+6/t**2*stf(np.outer(q,J)+np.outer(J,q)))/(4+3*L)
    R3=-H*(q@Ud@q/2+3/t**2*q@J)/((1+L)*(4+3*L))
    return np.diag(R1+R2+R3)
m=0.
for _ in range(100):
    q=rng.normal(size=3)*rng.uniform(.1,30);r=rng.normal()
    S=rng.normal(size=(3,3));S=stf((S+S.T)/2);t=rng.uniform(1.001,1.06)
    ref=calc(q,r,S,t);v=mode(q,q@q,r,S@q,np.diag(S),t)
    m=max(m,np.max(abs(ref-v)))
assert m<1e-12
print('100 direct full-tensor ODE controls max abs error',m)
