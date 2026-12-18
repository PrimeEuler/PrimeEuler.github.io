"""Opposite-wavevector pairing sharpens shell estimate by angular symmetry.
Exact rational Jensen bounds on value correction, no actual FFT.
"""
from cone2714_shell_remainder import shell,F,upp
from cone2723_piecewise_remainder import sup_log,moments
from functools import lru_cache
from math import isqrt
@lru_cache(None)
def shell_mass(J):
    # Recover exact H from deposited exact pair polynomial H*H.
    P,den,miss=shell(J);i=next(i for i,x in enumerate(P) if x)
    assert i%2==0
    j=i//2;H=[0]*(len(P)//2+1);H[j]=isqrt(P[i]);assert H[j]**2==P[i]
    for n in range(j+1,len(H)):
        v=P[j+n]-sum(H[r]*H[j+n-r] for r in range(j+1,n))
        H[n],r=divmod(v,2*H[j]);assert r==0 and H[n]>=0
    assert sum(H)**2==sum(P)
    assert all(sum(H[i]*H[k-i] for i in range(max(0,k-len(H)+1),min(len(H)-1,k)+1))==P[k] for k in range(len(P)))
    return H,den,miss
def cap(t,J=128,n=8):
    s=sup_log(t);H,den,miss=shell_mass(J)
    BS=4*s*miss;BR=12*s*miss
    MM=[[a*s,b*s**3,c*s**3,d*s**5,e*s**5,f*s*s,g*s**6,h*s**7] for a,b,c,d,e,f,g,h in moments(n)]
    # shell mass symmetry: pairs (p,k),(p,-k) have equal initial mass,
    # same Omega bound and mean squared output magnitude <= (b²+c²)/4.
    for b,hb in enumerate(H):
        if not hb:continue
        for c in range(b,len(H)):
            hc=H[c]
            if not hc:continue
            p=hb*hc*(1+(b!=c));kmax=F((b+c)**2,4);kmean=F(b*b+c*c,4)
            o2=3*kmax;g2=2+F(3,2)*kmean;w2=1+kmax
            # average delta r <= min(4,kmean*o2*u^4/8)
            Rcoef=kmean*o2/8
            S=R=F(0)
            for a,b0,c0,d,e,f,g,h in MM:
                S+=min(4*a,o2*b0,g2*c0,o2*g2*d/4)
                R+=min(12*a,3*Rcoef*e,4*(a+f+w2*c0),Rcoef*(e+g+w2*h))
            BS+=F(p,den)*S;BR+=F(p,den)*R
    return F(3,2)/t**2*(6*BS+F(49,20)*BR)
if __name__=='__main__':
    for t in map(F,('1.04','1.06')):
        print('t',float(t),'parity pair all-band value remainder cap',upp(cap(t)),flush=True)
