"""Numerical independent quadrature replay of the compact moment bound."""
import numpy as np
import sympy as S
from cone2932_direct_moment import *
from cone2848_oblique_transfer import oblique
from cone2843_frame_frequency import ds,noise,projector
from cone2916_compact_secant import frame
pr=projector(3);w=1e-4;I=np.eye(3)
R=[np.roll(I,i,axis=0) for i in range(3)]+[np.array([[1,0,0],[0,2**-.5,-2**-.5],[0,2**-.5,2**-.5]])]
f0,f1=moments()
fn=S.lambdify((D,*ks,*e),(f1-12*f0).as_expr(),'numpy',cse=True)
V=pr@(np.column_stack([ds**4,ds**5])/noise[:,None])/12
dual=np.diag([1.,1.])@np.linalg.solve(V.T@V,V.T)
def stacks(k,p,q):
    EE=[np.outer(p,p)-np.outer(q,q),np.outer(p,q)+np.outer(q,p)]
    Ms=[];Fs=[];Ns=[]
    for i,r in enumerate(R):
        kk=r.T@k
        def col(E):
            E=r.T@E@r;v=[E[j,l] for j,l in pairs]
            num=(np.exp(12j*w)*np.array([oblique(d,w,kk,E) for d in ds])-np.exp(-12j*w)*np.array([oblique(d,-w,kk,E) for d in ds]))/(-2j*w)
            return pr@(num/noise),pr@(fn(ds,*kk,*v)/noise)
        C,G=map(np.column_stack,zip(*(col(E) for E in EE)))
        Ms.append(C);Fs.append(G)
        Ns.append(np.diag([np.sqrt(2) if i==3 else 1,1])@dual@G)
    return np.vstack(Ms)/np.sqrt(3),np.vstack(Fs)/np.sqrt(3),np.vstack(Ns)
def compact(G,H,a):
    return np.column_stack(((G+H)/2,(G-H)/(2*np.sin(a))))
rng=np.random.default_rng(2937)
mx=raw=full=0.
for i in range(100):
    m,d,q=frame([0,2][i%2],rng.uniform(-1,1,3)).T
    a=[1e-4,1e-2,.375,np.pi/2][i%4] if i<40 else rng.uniform(.001,np.pi/2)
    c,s=np.cos(a),np.sin(a)
    A=stacks(c*m+s*d,c*d-s*m,q);B=stacks(c*m-s*d,c*d+s*m,q)
    Q,M,N=[compact(a0,b0,a) for a0,b0 in zip(A,B)]
    err=np.linalg.norm(Q-M,2)
    mx=max(mx,err);raw=max(raw,np.linalg.norm(N,2));full=max(full,np.linalg.norm(M,2))
assert mx<1e-4 and raw<234 and full<10.6
print('100 seeded compact first moment independent quadrature checks')
print('max quadrature finite-difference error',mx)
print('max raw, full compact operator norms',raw,full)
print('sample maxima are not upper certificates')
