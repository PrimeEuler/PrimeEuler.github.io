"""Directed Euclidean field envelope and shell-pair majorant.
Uses exact initial 1D coefficient intervals, positive binary64 upper operations,
conservative reduction error; no numerical dynamic evolution.
"""
import numpy as np
from fractions import Fraction as F
from functools import lru_cache
from cone2713_pair_tail import coeffs,K,SCALE
from cone2728_derivative_tail import field_mass
from cone2723_piecewise_remainder import moments
from math import isqrt
def sup_log(t):
    x=t-1
    assert 0<=x<=F(1,10)
    return x-x*x/2+x**3/3-x**4/4+x**5/5
eps=np.finfo(float).eps
def up(x):return np.nextafter(x,np.inf)
def ru(x):return up(float(x))
def mul(a,b):return up(a*b)
def add(a,b):return up(a+b)
def sumup(x):
    n=x.size
    # gamma_n <= 2 n * 2^-53 for these sizes; 4n*eps is deliberately larger.
    assert n*eps<.01
    return add(mul(up(np.sum(x)),up(1+4*n*eps)),1e-290)
@lru_cache(None)
def shell_euclidean(J):
    # a_j=0.1 sqrt(qx^2+qy^2) |F1(qx)F2(qy)F1(qz)|.
    j=np.arange(J+1,dtype=np.int64)
    def fac(a):
        _,hi,_=coeffs(a,0)
        v=up(up(np.array(hi[K:K+J+1],dtype=float))/SCALE)
        return mul(v,np.where(j==0,1.,2.))
    f,g=fac(1),fac(2)
    j2=j*j;yz=j2[:,None]+j2[None,:];gyfz=mul(g[:,None],f[None,:])
    H=np.zeros(3*J+1)
    # j^2 are integers, small enough for exact square verification.
    for i in range(J+1):
        rr=yz+i*i
        b=np.ceil(np.sqrt(rr)).astype(np.int64)
        # Exact integer corrections in case an integer root is rounded.
        b-=((b>0)&((b-1)**2>=rr))
        b+=(b*b<rr)
        assert np.all((b*b>=rr)&((b==0)|((b-1)**2<rr)))
        amp=mul(up(np.sqrt(i*i+j2))[:,None],ru(F(1,20)))
        mass=mul(mul(f[i],gyfz),amp)
        # Bincount contains only nonnegative additions: uniform upper factor.
        h=np.bincount(b.ravel(),weights=mass.ravel(),minlength=len(H))
        h=mul(up(h),up(1+4*mass.size*eps))
        H=add(H,h)
    # Crop superfluous empty bins (directed zeros are tiny). Omitted field mass
    # outside cube <= old componentwise full upper minus inside lower.
    last=isqrt(3*J*J);last+=(last*last<3*J*J)
    H=H[:last+1]
    inside=sumup(H);M,_,L,_=field_mass(J);out=ru(M-L)
    miss=add(mul(2*inside,out),mul(out,out))
    return H,inside,out,miss
def cap(t,J=256,n=8,tlo=None,return_parts=False):
    if tlo is None:tlo=t
    s=ru(sup_log(t));H,inside,out,missing=shell_euclidean(J)
    j=np.arange(len(H),dtype=np.float64)
    b,c=np.meshgrid(j,j,indexing='ij')
    kmax=(b+c)**2/4;kmean=(b*b+c*c)/4 # exact dyadic
    o2=3*kmax;g2=2+1.5*kmean;w2=1+kmax;Rcoef=mul(mul(kmean,o2),.125)
    # Upper polynomial integrals on normalized segments, exact moments then convert.
    SS=np.zeros_like(kmax);RR=SS.copy()
    for m in moments(n):
        a,b0,c0,d,e,f,g,h=[mul(ru(v),ru(sup_log(t)**p)) for v,p in zip(m,[1,3,3,5,5,2,6,7])]
        S=np.minimum.reduce([np.full_like(SS,mul(4.,a)),mul(o2,b0),mul(g2,c0),mul(mul(mul(o2,g2),d),.25)])
        R=np.minimum.reduce([np.full_like(RR,mul(12.,a)),mul(mul(3.,Rcoef),e),mul(4.,add(add(a,f),mul(w2,c0))),mul(Rcoef,add(add(e,g),mul(w2,h)))])
        SS=add(SS,S);RR=add(RR,R)
    m=mul(H[:,None],H[None,:])
    BS=add(sumup(mul(m,SS)),mul(mul(4.,s),missing))
    BR=add(sumup(mul(m,RR)),mul(mul(12.,s),missing))
    W=mul(ru(F(3,2)/tlo**2),add(mul(6.,BS),mul(ru(F(49,20)),BR)))
    return (W,inside,out,missing,BS,BR) if return_parts else W
if __name__=='__main__':
    for J in (128,256,512):
        v=cap(F('1.06'),J,return_parts=True)
        print('J',J,'W error,inside euclidean mass,outside L1 cap,missing pairs,BS,BR',*[float(x) for x in v],flush=True)
