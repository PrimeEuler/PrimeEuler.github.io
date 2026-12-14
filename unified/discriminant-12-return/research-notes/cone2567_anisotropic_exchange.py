import numpy as np
import sympy as sp
from scipy.integrate import solve_ivp
from scipy.linalg import expm
from itertools import product
import hashlib
sx=np.array([[0,1],[1,0]],complex); sy=np.array([[0,-1j],[1j,0]],complex); sz=np.diag([1.,-1.]).astype(complex)
pa=np.array([sx,sy,sz]); eye=np.eye(2,dtype=complex); z=np.array([0.,0.,1.]); tau=2*np.pi
mat=lambda b:np.einsum('i,ijk->jk',b,pa)
rot=lambda b,x:expm(-.5j*x*mat(b))
S=rot(np.array([0.,1.,0.]),-np.pi/2)
# classical cap paths and common field compatible with axial exchange tensor K.
# K=diag(0,0,k), arbitrary signed k in units of azimuthal angular rate.
def normal(t,c,h,sg): return np.array([h*np.cos(sg*t),h*np.sin(sg*t),c])
def run(u,v,k,sg):
    ca=np.sqrt(u/(u+v)); cr=np.sqrt(v/(u+v)); K=np.diag([0.,0.,k])
    def fields(t):
        a=normal(t,ca,cr,sg); r=normal(t,cr,-ca,sg)
        la=a@K@a-a@K@r
        b=sg*z+K@r+la*a
        return a,r,b-K@r,b-K@a
    def rhs(t,Y):
        a,r,ba,br=fields(t); U,V=Y.reshape(2,2,2)
        return np.array([-.5j*mat(ba)@U,-.5j*mat(br)@V]).ravel()
    a,r,ba,br=fields(0.)
    Y=solve_ivp(rhs,[0,tau],np.array([eye,eye]).ravel(),method='DOP853',rtol=2e-12,atol=2e-14).y[:,-1].reshape(2,2,2)
    W=S.conj().T@Y[1]@S@Y[0].conj().T
    target=rot(a,tau*k*(cr*cr-ca*ca))
    residual=max(np.linalg.norm(np.cross(ba,a)-sg*np.cross(z,a)),np.linalg.norm(np.cross(br,r)-sg*np.cross(z,r)))
    return W,target,residual
err=0.; count=0; compat=0.
for u,v in [(1,1),(2,1),(5,1),(12,1),(1,5),(3,7),(20,2),(.5,4)]:
    ca=np.sqrt(u/(u+v)); cr=np.sqrt(v/(u+v))
    for sg in [-1,1]:
        for k in [0.,.3,-.8,-sg/(ca+cr)]:
            W,target,e=run(u,v,k,sg); err=max(err,np.max(abs(W-target))); compat=max(compat,e); count+=2
            if k==-sg/(ca+cr): assert np.max(abs(W-rot(np.array([cr,0.,ca]),sg*tau*(ca-cr))))<1e-10
assert max(err,compat)<1e-10
print('propagators',count,'max relative operator error',err,'compatibility error',compat)
# General compatibility in an orthonormal basis ordered a,r,e (even if left-handed).
K=sp.Matrix(3,3,lambda i,j:sp.Symbol(f'k{i}{j}',real=True))
a,r,e=[sp.eye(3)[:,i] for i in range(3)]
la=K[0,0]-K[0,1]; lr=K[1,1]-K[0,1]
assert K*r+la*a-K.T*a-lr*r==(K[2,1]-K[0,2])*e
assert lr-la==K[1,1]-K[0,0]
# symmetric two-spin bilinear exchange, and antisymmetric DM control
P=[sp.Matrix([[0,1],[1,0]])/2,sp.Matrix([[0,-sp.I],[sp.I,0]])/2,sp.diag(1,-1)/2]
JA=[sp.kronecker_product(p,sp.eye(2)) for p in P]; JR=[sp.kronecker_product(sp.eye(2),p) for p in P]
L=[JA[i]+JR[i] for i in range(3)]; D=[JA[i]-JR[i] for i in range(3)]
sing=sp.Matrix([0,1,-1,0])/sp.sqrt(2)
M=K+K.T
H=sum((M[i,j]*JA[i]*JR[j] for i,j in product(range(3),repeat=2)),sp.zeros(4))
assert sp.simplify(H*sing+sp.trace(M)*sing/4)==sp.zeros(4,1)
C=[JA[(i+1)%3]*JR[(i+2)%3]-JA[(i+2)%3]*JR[(i+1)%3] for i in range(3)]
for i in range(3):
    trip=D[i]*sing
    assert sp.simplify(C[i]*sing+sp.I*trip/2)==sp.zeros(4,1)
    assert sp.simplify(C[i]*trip-sp.I*sing/2)==sp.zeros(4,1)
A=L[0]**2-L[1]**2; B=L[0]*L[1]+L[1]*L[0]
h,j=sp.symbols('h j',real=True); vec=h*sing-j*D[1]*sing
assert sp.simplify((vec.H*A*vec)[0]-j*j)==0
assert sp.simplify((vec.H*B*vec)[0])==0
print('general exchange compatibility, symmetric singlet eigenray and antisymmetric control: PASS')
