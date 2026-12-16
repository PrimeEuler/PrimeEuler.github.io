"""Finite-band Z solid response and common-kernel subtraction diagnostic.
Requires unchanged cone2667_streaming_green.py from v15.2543.
"""
import numpy as np
from numpy.polynomial.legendre import leggauss
from cone2667_streaming_green import Source
import sys,json
def compute(src,t,m):
    s=np.log(t);n=src.n;k2=src.k2
    def at(a):return np.sum(a*src.phase).real
    wv=[np.sqrt(1+c*k2) for c in (1,1.5,3)]
    nodes,weights=leggauss(m)
    raw=leak=corrected=0.;split=0.
    for u,w in zip((nodes+1)*s/2,weights*s/2):
        r,tn,tp,tt,Pi,Td,_=src.src(u)
        S=(3*tn-r)/2*(n[0]**2-n[1]**2)
        V=2*(n[0]*tp[0]-n[1]*tp[1])
        TT=tt[0]-tt[1]
        H=Pi[0]-Pi[1]
        orig=at(Td[0]-Td[1])
        split=max(split,abs(at(S+V+TT)+H-orig))
        d=s-u;ref=np.sin(d);fac=1.5/t**2*w*np.exp(-d-2*u)
        raw+=fac*(sum(at(a*np.sin(om*d)/om) for a,om in zip((S,V,TT),wv))+H*ref)
        leak+=fac*ref*orig
        corrected+=fac*sum(at(a*(np.sin(om*d)/om-ref)) for a,om in zip((S,V,TT),wv))
    assert split<1e-12 and abs(raw-leak-corrected)<1e-15
    return dict(N=src.N,m=m,t=t,raw=raw,leakage_common=leak,corrected=corrected,split_err=split,identity_err=abs(raw-leak-corrected))
if __name__=='__main__':
    N,m=map(int,sys.argv[1:3]);src=Source(N)
    for t in map(float,sys.argv[3:]):
        r=compute(src,t,m);print(json.dumps(r),flush=True)
