import numpy as np
from scipy.linalg import expm
from itertools import product

def slab(w,o,g,L):
    eps=1+g*g/(o*o-w*w)
    n=np.sqrt(complex(eps)); k=w*n
    f=L if abs(k)<1e-12 else np.sin(k*L)/k
    C=np.cos(k*L)
    # exp(-iwt), E'=iw H, H'=iw eps E
    M=np.array([[C,1j*w*f],[1j*w*eps*f,C]])
    v=np.array([1,1]); u=np.array([1,-1])
    r,t=np.linalg.solve(np.column_stack([M@u,-v]),-M@v)
    return eps,r,t,M
err=0.; flux=0.; ntest=0
for w,o,g,L in product([.2,.7,.95,1.05,1.15,1.3,2,3],[.8,1,1.4],[0,.3,.65],[.25,.65,1]):
    if abs(w-o)<1e-12: continue
    eps,r,t,M=slab(w,o,g,L)
    ref=expm(1j*w*L*np.array([[0,1],[eps,0]]))
    err=max(err,np.max(abs(M-ref)))
    flux=max(flux,abs(abs(r)**2+abs(t)**2-1)); ntest+=1
    assert np.max(abs(M-ref))<1e-8
    assert abs(abs(r)**2+abs(t)**2-1)<1e-9
print('PASS',ntest,'matrix exponential and flux comparisons',err,flux)
for w in [.5,.9,1.05,1.1,1.19,1.3,2]:
    eps,r,t,M=slab(w,1,.65,.65)
    print(w,eps,abs(r)**2,abs(t)**2)
    z=(1+r)/(1-r)
    for mu in [.25,.5,.75]:
        I=2*mu*abs(r)**2/(1-abs(r)**2)
        assert abs(I-mu*((abs(z)**2+1)/(2*z.real)-1))<1e-8
print('PASS shell action reconstruction')
z=2.36-.1j; R=abs((z-1)/(z+1))**2
print('user impedance',R,2*.75*R/(1-R))
