import numpy as np
from scipy.integrate import solve_ivp, quad
from hashlib import sha256
from pathlib import Path
G=np.diag([-1.,1,1,1]); ez=np.array([0.,0.,1.]); rng=np.random.default_rng(2615)
def geometry(e,f,de=0.):
    n=np.array([np.cos(f),np.sin(f),0.]); m=np.array([-np.sin(f),np.cos(f),0.])
    g=np.cosh(e); h=np.sinh(e); N=1/g; b=np.tanh(e)
    U=np.r_[g,h*n]; dU=np.r_[h*de,g*de*n+h*m]
    B=np.eye(4); B[0,0]=g; B[0,1:]=B[1:,0]=h*n; B[1:,1:]+=(g-1)*np.outer(n,n)
    k=b*n+N*ez; dk=N*N*de*n+b*m-N*b*de*ez
    Q=np.outer(N*n-b*ez,n)+np.outer(m,m)
    return U,dU,B,k,dk,Q
err=0.
for _ in range(300):
    e=rng.uniform(-3,3); f=rng.uniform(-np.pi,np.pi); a=rng.uniform(-np.pi,np.pi)
    p=np.array([np.cos(a),np.sin(a),0.]); U,dU,B,k,dk,Q=geometry(e,f)
    K=B@np.r_[1.,ez]; P=B@np.r_[0.,p]; q=P[1:]-P[0]*k
    err=max(err,abs(K@G@K),abs(K@G@P),abs(P@G@P-1),np.max(abs(K[1:]/K[0]-k)),np.max(abs(q-Q@p)),abs(q@k),abs(q@q-1))
assert err<1e-11
print('300 independent boost/polarization checks',err)
# Same closed velocity histories: full FW transport and round direction-sphere parallel transport.
worst=0.; constraints=0.
for e0 in [.1,.4,.8,1.2,2.0,-.8]:
 for amp in [0.,.23]:
    profile=lambda f:(e0+amp*np.sin(f),amp*np.cos(f))
    U,dU,B,k,dk,Q=geometry(*[profile(0)[0],0,profile(0)[1]])
    p0=np.array([1.,0.,0.]); q0=Q@p0; S0=B@np.r_[0.,p0]
    def rhs(f,y):
        e,de=profile(f); U,dU,B,k,dk,Q=geometry(e,f,de); S=y[:4]; q=y[4:]
        return np.r_[U*(dU@G@S),-k*(dk@q)]
    sol=solve_ivp(rhs,[0,2*np.pi],np.r_[S0,q0],rtol=2e-12,atol=2e-14,method='DOP853',dense_output=True); assert sol.success
    for f in np.linspace(0,2*np.pi,65):
        e,de=profile(f); u,du,b,k,dk,Qf=geometry(e,f,de); S=sol.sol(f)[:4]; q=sol.sol(f)[4:]
        constraints=max(constraints,abs(S@G@S-1),abs(S@G@u),abs(q@q-1),abs(q@k))
    S=sol.y[:4,-1]; q=sol.y[4:,-1]; p=np.linalg.solve(B,S)[1:]; ps=Q.T@q
    H=quad(lambda f:1-np.cosh(profile(f)[0]),0,2*np.pi,epsabs=1e-13)[0]
    A=quad(lambda f:1-1/np.cosh(profile(f)[0]),0,2*np.pi,epsabs=1e-13)[0]
    target=lambda a:np.array([np.cos(a),np.sin(a),0.])
    worst=max(worst,np.linalg.norm(p-target(H)),np.linalg.norm(ps-target(A)),np.linalg.norm(Q@p-q-Q@(target(H)-target(A))))
    print(f'eta={e0:+.2f} amp={amp:.2f} FW={H:.12f} sphere={A:.12f} ratio={-A/H:.12f} N0={1/np.cosh(e0):.12f}')
    if amp==0: assert abs(-A/H-1/np.cosh(e0))<1e-12
assert max(worst,constraints)<1e-9
print('12 joint integrations; rotation error',worst,'constraint error',constraints)
print('sha256',sha256(Path(__file__).read_bytes()).hexdigest())
