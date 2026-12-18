"""Native AMGM internal oscillator experiments. Positive-energy toy models only.
No modification of frozen K4 PDE or gravitational predictions.
"""
import sympy as s
import numpy as np
from itertools import product
from scipy.linalg import eigh
from math import sqrt
Q=s.Rational
I=s.eye(3)
x,y,z,a,b=s.symbols('x y z a b',real=True)
M=s.Matrix([[x,a,b],[a,y,z],[b,z,-x-y]])
def stf(A):return A-s.trace(A)/3*I
ns=[s.Matrix(v)/s.sqrt(3) for v in [(1,1,1),(1,-1,-1),(-1,1,-1),(-1,-1,1)]]
Ps=[I-n*n.T for n in ns]
assert sum(Ps,s.zeros(3))==Q(8,3)*I
Ks=[stf((M*P+P*M)/2) for P in Ps]
assert sum(Ks,s.zeros(3))==Q(8,3)*M
# Native independent face norm and uniform/difference bath projection.
Bs=[M*P for P in Ps]
frob=lambda A:s.trace(A.T*A)
assert s.expand(sum(frob(v) for v in Bs)-Q(8,3)*frob(M))==0
avg=sum(Bs,s.zeros(3))/4
assert s.expand(4*frob(avg)-Q(16,9)*frob(M))==0
assert s.expand(sum(frob(v-avg) for v in Bs)-Q(8,9)*frob(M))==0
# An equally weighted scalar normal bath is a DIFFERENT tetrahedral operator.
H=[stf(n*n.T) for n in ns]
probe=s.simplify(sum(((n.T*M*n)[0]*h for n,h in zip(ns,H)),s.zeros(3)))
assert probe==Q(8,9)*(M-s.diag(*M.diagonal()))
print('exact tetra face Gram 8/3 I; uniform and difference blocks 16/9 I, 8/9 I; normal probe spectrum 0x2,8/9x3')
# Curl row map, local derivative version of the column restriction.
q1,q2,q3=s.symbols('q1 q2 q3',real=True)
q=s.Matrix([q1,q2,q3]);C=s.Matrix([[0,-q3,q2],[q3,0,-q1],[-q2,q1,0]])
assert s.expand(frob(M*C)-(q.dot(q)*frob(M)-(M*q).dot(M*q)))==0
print('exact row-curl Gram identity')
# 5D Frobenius orthonormal STF embedding.
basis=[np.diag([1.,-1.,0.])/sqrt(2),np.diag([1.,1.,-2.])/sqrt(6)]
for i,j in [(0,1),(0,2),(1,2)]:
    A=np.zeros((3,3));A[i,j]=A[j,i]=1/sqrt(2);basis.append(A)
basis=np.array(basis)
rng=np.random.default_rng(2700);err=0.;bad=0;me=0.;op=0.
def bmat(q):
    x,y,z=q;J=np.array([[0.,-z,y],[z,0.,-x],[-y,x,0.]])
    return (basis@J).reshape(5,9).T
def matrix_test(B,K,ell,omega2):
    # dimensionless mass m0=mr=Omega=1. y is 9-component auxiliary field.
    # Bare stiffness K, spring ||y-ell Bx||².
    G=ell*B
    A=np.block([[K+G.T@G,-G.T],[-G,np.eye(9)]])
    roots=np.linalg.eigvalsh(A)
    return roots
# Aligned directional model: no spatial derivative in coupling magnitude,
# retained-direction operator depends on n. Fixed-q local derivative model instead.
for _ in range(100):
    q=rng.normal(size=3);k=np.linalg.norm(q);B=bmat(q);K=B.T@B
    vals=np.linalg.eigvalsh(K/k**2);err=max(err,np.max(abs(vals-[1/3,1/2,1/2,1,1])))
    # coupling uses dimensionless g=ell*k in local derivative, or normalized B.
    # full 14D matrix includes 4 uncoupled optical modes.
    for mode in ('normalized','local'):
        ell=.75/k if mode=='normalized' else .75
        roots=matrix_test(B,K,ell,1.)
        a0=np.linalg.eigvalsh(K);b0=ell**2*a0
        dis=np.sqrt((1+a0+b0)**2-4*a0)
        lo=2*a0/(1+a0+b0+dis);hi=(1+a0+b0+dis)/2
        ana=np.sort(np.r_[lo,hi,np.ones(4)])
        me=max(me,np.max(abs(roots-ana)))
        assert min(roots)>-1e-12
        # Schur elimination identity away from resonance.
        w2=.73
        G=ell*B;D=K+G.T@G-w2*np.eye(5)-G.T@G/(1-w2)
        expr=K-w2*(np.eye(5)+G.T@G/(1-w2))
        op=max(op,np.linalg.norm(D-expr))
assert err<1e-12 and me<1e-11 and op<1e-11
print('100 rotated q controls; spectrum max error',err,'full oscillator eig max error',me,'Schur max error',op)
# Chosen r=1 for one fixed normalized direction only.
lam=np.array([1/3,1/2,1.])
print('illustrative normalized direction r=1; zero frequencies',np.sqrt(1+lam))
print('low-frequency c_i^2',lam/(1+lam),'relative to T',2*lam/(1+lam))
for t in [0.9,1.01,1.2,1.3,1.6]:
    mass=1+lam/(1-t*t)
    print('fixed-normal frequency',t,'m_eff S,V,T',mass)
# Local gradient case delta=mr*ell²*Omega²/c0²=.5625. Same frequency passbands for all sectors.
d=.75**2
print('local delta',d,'common gap',1/sqrt(1+d),1,'front-speed T',sqrt(1+d))
for k in [.01,.1,1,10,100,1000]:
    a0=lam*k*k;b0=d*a0;dis=np.sqrt((1+a0+b0)**2-4*a0)
    lo=np.sqrt(2*a0/(1+a0+b0+dis));hi=np.sqrt((1+a0+b0+dis)/2)
    print('local k',k,'low S,V,T',lo,'high S,V,T',hi,'T high/k',hi[-1]/k)
for w in [.3,.79,.81,.9,.99,1.01,1.3,2.]:
    xx=w*w
    aa=xx*(1-xx)/(1-(1+d)*xx)
    print('local fixed freq',w,'k² S,V,T',aa/lam)
