"""Complementary AMGM internal oscillator gate: local reciprocal positive energy.
Compare exact sector dispersion with full 8D generalized eigenproblem.
Units c0=Omega=m0=mr=1, delta=ell² (chosen saturation delta=1).
"""
import numpy as np
from math import sqrt
rng=np.random.default_rng(2701)
basis=[np.diag([1.,-1.,0.])/sqrt(2),np.diag([1.,1.,-2.])/sqrt(6)]
for i,j in [(0,1),(0,2),(1,2)]:
    A=np.zeros((3,3));A[i,j]=A[j,i]=1/sqrt(2);basis.append(A)
basis=np.array(basis)
def matrices(q,delta):
    C=(basis@q).T     # 3x5, div U after harmless i-phase
    K=(q@q)*np.eye(5)-C.T@C
    G=sqrt(delta)*C
    A=np.block([[K+G.T@G,-G.T],[-G,np.eye(3)]])
    return A,K,C
def roots(lam,k,delta):
    a=lam*k*k;b=delta*(1-lam)*k*k
    r=1+a+b;d=np.sqrt(r*r-4*a)
    return np.array([sqrt(2*a/(r+d)),sqrt((r+d)/2)])
err=gram=front=0
for sample in range(100):
    q=rng.normal(size=3);k=np.linalg.norm(q)
    for delta in (0.,.25,.5,1.,1.5):
        A,K,C=matrices(q,delta)
        ws2=np.linalg.eigvalsh(A)
        expected=np.sort(np.r_[np.repeat(k*k,2),roots(1/2,k,delta)**2,
                               roots(1/2,k,delta)**2,roots(1/3,k,delta)**2])
        assert min(ws2)>-1e-12
        err=max(err,np.max(abs(ws2-expected)))
        gram=max(gram,np.linalg.norm(K+C.T@C-k*k*np.eye(5)))
        if delta==1.:
            front=max(front,np.linalg.norm(A[:5,:5]-k*k*np.eye(5)))
assert err<1e-10 and gram<1e-10 and front<1e-10
print('500 full 8D controls: eig max error',err,'Gram complement',gram,'saturated principal error',front)
for d in (0.25,0.5,1.,1.5):
    lam=np.array([1/3,1/2,1.])
    f2=lam+d*(1-lam)
    print('delta',d,'lower gap edges (S,V; T uncoupled)',np.sqrt(lam[:2]/f2[:2]),'front speeds',np.sqrt(f2))
for k in (.001,.01,.1,1,10,100,1000):
    print('delta=1 k',k,'S roots',roots(1/3,k,1),'V roots',roots(1/2,k,1),'T',k)
# Fixed omega: k² = x(1-x)/(lambda-x) at saturation, except T exactly x.
for w in (.5,.6,.7,.8,.9,1.01,1.2):
    x=w*w
    vals=np.array([x*(1-x)/(1/3-x),x*(1-x)/(.5-x),x])
    print('delta=1 fixed frequency',w,'k² S,V,T',vals,'propagating',vals>0)
# Exact closed forms in generic sector and passive energy identity verified symbolically.
import sympy as s
a,b,t=s.symbols('a b t',nonnegative=True)
# mass scaled auxiliary, coupling sqrt(b). char poly at omega²=t.
P=s.Matrix([[a+b-t,-s.sqrt(b)],[-s.sqrt(b),1-t]]).det().expand()
assert s.expand(P-(t*t-(1+a+b)*t+a))==0
lam=s.symbols('lambda',positive=True);x=s.symbols('x')
d=s.symbols('delta',nonnegative=True)
g=lam+d*(1-lam)
# k² parameter a0, solve polynomial for a0 where a=lam*k²,b=d*(1-lam)*k².
k2=s.symbols('k2')
assert s.factor(P.subs({a:lam*k2,b:d*(1-lam)*k2,t:x})-(x*x-x+k2*(lam-g*x)))==0
print('symbolic determinant and inversion controls exact')
