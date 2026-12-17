"""Independent separable heat-kernel evaluation of initial screened Weyl.
W0 at center: (9/2) STF sum r_q qq^T/(1+|q|²).
The 3D screened Fourier sum factors into 1D sums under Laplace quadrature.
"""
import numpy as np
from scipy.special import spherical_jn
from scipy.integrate import quad_vec
from math import factorial,pi
import json

def fhat(p,a,q):
    x=np.abs(a*q);nx=x>0
    out=np.empty_like(x)
    out[nx]=2**(p+1)*factorial(p)*spherical_jn(p,x[nx])/x[nx]**p
    out[~nx]=2**(p+1)*factorial(p)/float(np.prod(np.arange(1,2*p+2,2,dtype=np.float64)))
    return out*a/(4*pi)

def initial(J):
    q=np.arange(J+1)/2;L=q*q;weight=np.ones(J+1)*2;weight[0]=1
    F=fhat(6,1,q)*weight;G=fhat(6,2,q)*weight
    D=36*(fhat(4,1,q)-fhat(5,1,q))*weight
    E=9*(fhat(4,2,q)-fhat(5,2,q))*weight
    def fn(t):
        w=np.exp(-t*L)
        f,g,d,e=np.array([F,G,D,E])@w
        fx,gx,dx,ex=np.array([F,G,D,E])@(w*L)
        return .005*np.exp(-t)*np.array([(fx*e+dx*g)*f,(f*ex+d*gx)*f,(f*e+d*g)*fx])
    # Split near 0 for narrow tails and use vector adaptive integration.
    val=np.zeros(3);err=0.
    bs=[0,1e-5,1e-4,1e-3,1e-2,.1,1,5,20,np.inf]
    for a,b in zip(bs[:-1],bs[1:]):
        y,e=quad_vec(fn,a,b,epsabs=1e-13,epsrel=1e-12)
        val+=y;err+=e
    return 4.5*(val-val.mean()),err

if __name__=='__main__':
    for J in (64,128,256,512,1024,2048):
        W,e=initial(J);print(json.dumps(dict(J=J,W=W.tolist(),norm=float(np.linalg.norm(W)),quad_error_estimate=float(4.5*e))),flush=True)
