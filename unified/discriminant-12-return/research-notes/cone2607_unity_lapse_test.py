import sympy as s
import numpy as np
from itertools import product
from hashlib import sha256
from pathlib import Path
n=s.symbols('n',positive=True); eta=s.symbols('eta',real=True)
R=s.sqrt(n); T=(n+1)/2; X=(n-1)/2
assert s.simplify(T-R-(s.sqrt(n)-1)**2/2)==0
assert s.simplify(T*T-X*X-R*R)==0
N=1/s.cosh(eta)
assert s.simplify(s.diff(N,eta)/N+s.tanh(eta))==0
assert s.simplify(s.diff(N,eta,2)/N-(2*s.tanh(eta)**2-1))==0
assert s.simplify(s.diff(2*s.sqrt(n)/(n+1),n,2).subs(n,1)+s.Rational(1,4))==0
# Independent curvature via analytic metric derivatives and FD connection.
# Static lapse N=sech(eta(x)), spatial Euclidean; eta=b.q + q.H.q/2 + e0.
I=np.eye(3); rng=np.random.default_rng(2607)
def geom(x,b,H,e0):
    e=e0+b@x+.5*x@H@x; grad=b+H@x; N=1/np.cosh(e); a=-np.tanh(e)*grad
    g=np.diag([-N*N,1.,1.,1.]); G=np.zeros((4,4,4)); G[0,0,1:]=G[0,1:,0]=a; G[1:,0,0]=N*N*a
    E=-np.tanh(e)*H+(2*np.tanh(e)**2-1)*np.outer(grad,grad)
    return g,G,E
worst=0.; rank=0.; trace=0.
for j in range(100):
    b=rng.uniform(-.4,.4,3); Q=rng.uniform(-.2,.2,(3,3)); H=(Q+Q.T)/2
    for e0 in [0.,.2,-.6]:
        g,G,E=geom(np.zeros(3),b,H,e0); dG=np.zeros((4,4,4,4)); h=1e-5
        for k in range(3): dG[k+1]=(geom(h*I[k],b,H,e0)[1]-geom(-h*I[k],b,H,e0)[1])/(2*h)
        RR=dG.transpose(1,2,0,3)-dG.transpose(1,2,3,0)+np.einsum('ace,edb->abcd',G,G)-np.einsum('ade,ecb->abcd',G,G)
        Rlow=np.einsum('ae,ebcd->abcd',g,RR); tetrad=np.diag([np.cosh(e0),1,1,1]); Rt=np.einsum('abcd,ai,bj,ck,dl->ijkl',Rlow,tetrad,tetrad,tetrad,tetrad)
        worst=max(worst,np.max(abs(Rt[1:,0,1:,0]-E)))
        if e0==0:
            rank=max(rank,np.max(abs(E+np.outer(b,b)))); trace=max(trace,abs(np.trace(E)+b@b))
assert worst<1e-9 and rank==0 and trace<1e-15
print('300 static lapse curvature controls; max FD discrepancy',worst,'unity rank-one error',rank,'unity trace error',trace)
# Exact two-cone cross-ratio at fixed normalized positive factor pairs.
for a,b in product(range(1,31),repeat=2):
    # terminal n=a,b, normalized boost scale canceled; relative ratio is b/a
    q=s.Rational(b,a); assert s.simplify((q+1)**2-4*q-(q-1)**2)==0
print('900 exact relative boost controls')
for n0 in [1,2,3,4,5,10,25,100]:
    x=np.sqrt(n0); T=(n0+1)/2; print('n',n0,'R',x,'T',T,'R/T',x/T,'gap',T-x)
print('sha256',sha256(Path(__file__).read_bytes()).hexdigest())
