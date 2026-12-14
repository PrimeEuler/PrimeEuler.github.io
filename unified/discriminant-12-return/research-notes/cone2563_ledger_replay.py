import numpy as np
from scipy.integrate import solve_ivp
from scipy.linalg import expm
sx=np.array([[0,1],[1,0]],complex); sy=np.array([[0,-1j],[1j,0]],complex); sz=np.diag([1.,-1.]).astype(complex)
I=np.eye(2,dtype=complex); pa=np.array([sx,sy,sz]); z=np.array([0.,0.,1.]); tau=2*np.pi
mat=lambda a:np.einsum('i,ijk->jk',a,pa)
rot=lambda a,x:expm(-.5j*x*mat(a))
S=expm(1j*np.pi*sy/4)
# reverse path with even or odd longitudinal control; time units omega=1.
def evolve(c,h,sg,base,odd):
    def direction(t):return np.array([h*np.cos(sg*t),h*np.sin(sg*t),c])
    def rhs(t,y):
        n=direction(t); lam=base+.17*np.cos(t)+sg*odd
        b=sg*(z-c*n)+lam*n
        return (-.5j*mat(b)@y.reshape(2,2)).ravel()
    U=solve_ivp(rhs,[0,tau],I.ravel(),method='DOP853',rtol=2e-12,atol=2e-14).y[:,-1].reshape(2,2)
    n=direction(0); H=tau*(1-c); Lam=tau*(base+sg*odd)
    return U,rot(n,sg*H+Lam)
err=echoerr=relerr=0.; count=0
for u,v in [(1,1),(2,1),(5,1),(12,1),(1,5),(3,7),(20,2),(0.5,4)]:
    ca=np.sqrt(u/(u+v)); cr=np.sqrt(v/(u+v)); na=np.array([cr,0,ca]); nr=np.array([-ca,0,cr]); H=tau*(ca-cr)
    for ba,br,oa,orr in [(0,0,0,0),(.3,1.1,0,0),(-.4,.7,.2,-.1),(0,0,ca,cr)]:
        A={}; R={}
        for sign in [1,-1]:
            A[sign],Ac=evolve(ca,cr,sign,ba,oa); R[sign],Rc=evolve(cr,-ca,sign,br,orr)
            err=max(err,np.max(abs(A[sign]-Ac)),np.max(abs(R[sign]-Rc))); count+=2
        W={sg:S.conj().T@R[sg]@S@A[sg].conj().T for sg in [1,-1]}
        E=W[1]@W[-1].conj().T
        target=rot(na,2*(H+tau*(orr-oa)))
        relerr=max(relerr,np.max(abs(E-target)))
        # physical echo: pi pulse about y swaps normal eigenstates on both branches
        P=rot(np.array([0.,1.,0.]),np.pi)
        EA=P.conj().T@A[-1]@P@A[1]; ER=P.conj().T@R[-1]@P@R[1]
        echoerr=max(echoerr,np.max(abs(S.conj().T@ER@S@EA.conj().T-target)))
assert max(err,echoerr,relerr)<1e-10
print('ODE integrations',count,'max propagator error',err,'relative echo error',relerr,'pulse echo error',echoerr)
# phase bias and near-unity slope; compare exact signed cap angle to asymptotics
for n in [1,2,3,4,5,8,12,25,100]:
    ca=np.sqrt(n/(n+1)); cr=1/np.sqrt(n+1); d=tau*(ca-cr)
    # a Ramsey transverse vector yields cos(2*d), sin(2*d) in the doubled echo
    print('shell',n,'relative deg',np.degrees(d),'echo cos',np.cos(2*d),'echo sin',np.sin(2*d))
import sympy as s
# common classical field plus equal exchange: exact moving orthogonal normal frame
c,d,g,w,la,lr=s.symbols('c d g w la lr',real=True)
na=s.Matrix([d,0,c]); nr=s.Matrix([-c,0,d]); zz=s.Matrix([0,0,1]); ey=s.Matrix([0,1,0])
# For c²+d²=1, na,nr form an orthonormal pair. Effective fields w*z+g*na and w*z+g*nr follow the prescribed trajectories.
b=w*zz+g*(na+nr)
assert s.simplify((b-g*nr).cross(na)-w*zz.cross(na))==s.zeros(3,1)
assert s.simplify((b-g*na).cross(nr)-w*zz.cross(nr))==s.zeros(3,1)
assert s.expand((b-g*nr).dot(na)-(w*c+g*(c*c+d*d)))==0
assert s.expand((b-g*na).dot(nr)-(w*d+g*(c*c+d*d)))==0
# On orthogonal pair, exchange-induced relative phase cancels; longitudinal difference w*(d-c).
assert s.simplify((b-g*na).dot(nr)-(b-g*nr).dot(na)-w*(d-c))==0
# Quantum comparator: isotropic exchange and common field leave singlet a ray.
I2=s.eye(2); p=[s.Matrix([[0,1],[1,0]])/2,s.Matrix([[0,-s.I],[s.I,0]])/2,s.diag(1,-1)/2]
JA=[s.kronecker_product(a,I2) for a in p]; JB=[s.kronecker_product(I2,a) for a in p]; L=[a+b for a,b in zip(JA,JB)]
X=sum((a*b for a,b in zip(JA,JB)),s.zeros(4)); sing=s.Matrix([0,1,-1,0])/s.sqrt(2)
assert X*sing==-s.Rational(3,4)*sing
assert all(a*sing==s.zeros(4,1) for a in L)
print('common-field/exchange compatibility and quantum singlet null passed')
