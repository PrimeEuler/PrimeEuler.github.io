import numpy as np
import sympy as s
from scipy.linalg import expm
from scipy.integrate import solve_ivp
from itertools import product
# Frozen K4 action: independent principal-value stress derivative.
a,C,eta,eps=s.symbols('a C eta eps',positive=True)
b=s.symbols('b0:3',positive=True); x=s.symbols('x0:3',real=True)
F=C*s.prod(b)**s.Rational(1,3)*(1+eta*(sum(q*q for q in b)/sum(b)**2-s.Rational(1,3)))
P=[-F+2*q*s.diff(F,q) for q in b]
subs=dict(zip(b,[(1+eps*y)/a**2 for y in x]))
dp=[s.simplify(s.diff(p.subs(subs),eps).subs(eps,0)) for p in P]
dr=s.simplify(s.diff(F.subs(subs),eps).subs(eps,0))
assert s.simplify(dr-C*sum(x)/(3*a*a))==0
assert s.simplify(sum(dp)+dr)==0
for i,j in product(range(3),repeat=2):
    assert s.simplify(dp[i]-dp[j]-4*eta*C*(x[i]-x[j])/(9*a*a))==0
# Finite static material rotations preserve all strain invariants.
t=s.symbols('t',real=True); O=s.Matrix([[s.cos(t),-s.sin(t),0],[s.sin(t),s.cos(t),0],[0,0,1]])
assert s.simplify(O*O.T)==s.eye(3)
M=s.diag(*b); Mr=O*M*O.T
assert s.trigsimp(Mr.trace()-M.trace())==0
assert s.trigsimp(s.trace(Mr*Mr)-s.trace(M*M))==0
assert s.trigsimp(Mr.det()-M.det())==0
# Single spin-half STF vanishes; a symmetric paired strain term preserves singlet.
I=s.eye(2); p=[s.Matrix([[0,1],[1,0]])/2,s.Matrix([[0,-s.I],[s.I,0]])/2,s.diag(1,-1)/2]
JA=[s.kronecker_product(q,I) for q in p]; JR=[s.kronecker_product(I,q) for q in p]
for i,j in product(range(3),repeat=2):
    assert (p[i]*p[j]+p[j]*p[i])/2-s.KroneckerDelta(i,j)*I/4==s.zeros(2)
y=s.symbols('y0:6',real=True); U=s.Matrix([[y[0],y[3],y[4]],[y[3],y[1],y[5]],[y[4],y[5],y[2]]]); U=U-s.trace(U)*s.eye(3)/3
Hs=sum((U[i,j]*JA[i]*JR[j] for i,j in product(range(3),repeat=2)),s.zeros(4))
sing=s.Matrix([0,1,-1,0])/s.sqrt(2)
assert s.simplify(Hs*sing)==s.zeros(4,1)
print('K4 variation, static rotation invariants, spin-half STF and paired singlet identities: PASS')
# Spacetime parallel transport on a fixed-cosmic-time circle in flat FLRW.
# Orthonormal tetrad components ordered (t,x,y,z). h=H*physical circle radius.
J=np.zeros((4,4)); J[2,1]=1.; J[1,2]=-1.
Kx=np.zeros((4,4)); Kx[0,1]=Kx[1,0]=1.
Ky=np.zeros((4,4)); Ky[0,2]=Ky[2,0]=1.
g=np.diag([-1.,1.,1.,1.]); eye=np.eye(4); tau=2*np.pi
err=lor=poly=0.; count=0
for h in [0.,.001,.01,.05,.2,.5,.8,.99,1.,1.01,1.2]:
    M=J+h*Ky
    poly=max(poly,np.max(abs(M@M@M-(h*h-1)*M)))
    target=expm(-tau*M)
    def rhs(phi,Y): return (-h*(-np.sin(phi)*Kx+np.cos(phi)*Ky)@Y.reshape(4,4)).ravel()
    for sg in [1,-1]:
        P=solve_ivp(rhs,[0,sg*tau],eye.ravel(),method='DOP853',rtol=1e-12,atol=1e-14).y[:,-1].reshape(4,4)
        expected=target if sg==1 else expm(tau*M)
        err=max(err,np.max(abs(P-expected))); lor=max(lor,np.max(abs(P.T@g@P-g))); count+=1
    print('H*r',h,'trace',np.trace(target),'max departure from identity',np.max(abs(target-eye)))
assert max(err,lor,poly)<1e-8
print('FLRW loop comparisons',count,'max ODE error',err,'Lorentz error',lor,'cubic identity error',poly)
for h in [.001,.002,.004,.008]:
    P=expm(-tau*(J+h*Ky)); print('small-loop angle proxy',h,P[2,1]/(np.pi*h*h))
