"""Gates 2587-2590: optical/gyro cross-calibration and temporal windows."""
import numpy as np
from scipy.integrate import quad, solve_ivp
from scipy.linalg import expm
from itertools import product
from pathlib import Path
from hashlib import sha256
# Reuse audited full coordinate FW integrator without its top-level sweep.
parent=Path(__file__).with_name('cone2583.py')
assert sha256(parent.read_bytes()).hexdigest()=='01765e4f14114b70c237009b78f944fd2f866aec62874dde44070295a85954f7'
exec(compile(parent.read_text().split('\ncount=0; maxpar=')[0],str(parent),'exec'))
# Direct Hessian curvature, independent of optical inversion formulas.
def curvature(M,E):
    d2=np.zeros((4,4,4,4))
    for k in range(3): d2[k+1]=metric(I[k],M,E)[1]
    R=np.zeros((4,4,4,4))
    for a,b,c,d in product(range(4),repeat=4):
        R[a,b,c,d]=(d2[c,b,a,d]-d2[c,a,d,b]-d2[d,b,a,c]+d2[d,a,c,b])/2
    return R

def observables(R,L):
    Q=[]; X=[]; P=[]
    for k in range(3):
        a,b=(k+1)%3,(k+2)%3; A=np.array([a+1,b+1]); results=[]
        for sg in [1,-1]:
            l=np.r_[1.,sg*I[k]]; O=np.einsum('am bn,m,n->ab',R,l,l)[np.ix_(A,A)]
            # Exact Jacobi propagator for frozen curvature, dimensionless length.
            F=np.block([[np.zeros((2,2)),np.eye(2)],[-L*L*O,np.zeros((2,2))]])
            d=expm(F)[:2,2:]; assert np.linalg.det(d)>0
            results.append(np.array([(d[0,0]-d[1,1])/2,(d[0,1]+d[1,0])/2,np.linalg.slogdet(d)[1]/2]))
        q,r,p=(results[0]-results[1])/(2*L*L); Q.append(q); X.append(r); P.append(p)
    return np.array(Q),np.array(X),np.array(P)

def reconstruct(q,r,p):
    B=np.diag([-2*(r[2]-r[1]),-2*(r[0]-r[2]),-2*(r[1]-r[0])])
    for k in range(3):
        a,b=(k+1)%3,(k+2)%3; B[a,b]=B[b,a]=3*q[k]
    return B-3*np.einsum('ikj,j->ik',eps,p)

# Algebraic tests on random metric jets, using the exact O odd local derivative.
rng=np.random.default_rng(2587); maxerr=0.
for n in range(100):
    M=rng.normal(size=(3,3)); M-=np.trace(M)*I/3
    e=rng.normal(size=(3,3)); e=(e+e.T)/2
    R=curvature(M,e); q=[]; r=[]; p=[]
    for k in range(3):
        A=np.array([(k+1)%3+1,(k+2)%3+1]); l=np.r_[1.,I[k]]; m=np.r_[1.,-I[k]]
        O=(np.einsum('ambn,m,n->ab',R,l,l)-np.einsum('ambn,m,n->ab',R,m,m))[np.ix_(A,A)]/2
        q.append(-(O[0,0]-O[1,1])/12); r.append(-(O[0,1]+O[1,0])/12); p.append(-np.trace(O)/12)
    maxerr=max(maxerr,np.max(abs(reconstruct(np.array(q),np.array(r),np.array(p))-M)))
assert maxerr<1e-13
print('random local optical calibrations',100,'max error',maxerr)
M=MB+MR; R=curvature(M,E)
for L in [.12,.06,.03,.015]:
    q,r,p=observables(R,L); rec=reconstruct(q,r,p)
    print('optical L',L,'matrix error',np.linalg.norm(rec-M),'diagonal closure',sum(r))
L=.06; O0=reconstruct(*observables(R,L)); O1=reconstruct(*observables(R,L/2)); O=(4*O1-O0)/3
G0,_=response(.04,.06,M,E); G1,_=response(.02,.06,M,E); G=(4*G1-G0)/3
print('extrapolated optical error',np.linalg.norm(O-M),'gyro error',np.linalg.norm(G-M),'cross mismatch',np.linalg.norm(O-G))
print('optical extrapolated matrix',O.tolist()); print('gyro extrapolated matrix',G.tolist())
assert np.linalg.norm(O-G)<1e-6
# Compare centered optical and gyro temporal kernels on smooth time-only test functions.
wopt=lambda s:6*s*(1-s); wgyro=lambda s:2*np.sin(np.pi*s)**2
mom=lambda w,j:quad(lambda s:w(s)*(s-.5)**j,0,1,epsabs=1e-13)[0]
muo=mom(wopt,2); mug=mom(wgyro,2); ratio=np.sqrt(mug/muo)
assert abs(muo-1/20)<1e-14 and abs(mug-(1/12-1/(2*np.pi**2)))<1e-14
print('matched L/D',ratio,'fourth moments optical scaled, gyro',ratio**4*mom(wopt,4),mom(wgyro,4))
for D in [.4,.2,.1,.05]:
    o=quad(lambda s:wopt(s)*np.cos(3*ratio*D*(s-.5)),0,1)[0]
    g=quad(lambda s:wgyro(s)*np.cos(3*D*(s-.5)),0,1)[0]
    print('time window D',D,'matched difference',o-g)
print('sha256',sha256(Path(__file__).read_bytes()).hexdigest())
