"""Use actual single-coordinate phase on each axial ray and diagonal LS norm."""
from fractions import Fraction as F
from functools import lru_cache
from math import isqrt,floor,ceil
from cone2776_mixed_modulus import axis,pair_moments
from cone2770_screen_modulus import moments
from cone2713_pair_tail import FAC,product,upp
from cone2771_even_envelope import cap
from cone2787_weighted_magnetic import rates,rows,clock,magnetic
@lru_cache(None)
def axial(r,i):
    M,Mw,_=pair_moments();D=Dw=F(0)
    for a in FAC:
        z=[moments(*p) for p in a]
        d=axis(*a[i],0,r)
        D+=product(d if j==i else v[0] for j,v in enumerate(z))/10
        for k in range(3):
            Dw+=product(axis(*a[i],1,r) if j==i==k else d if j==i else v[1] if j==k else v[0] for j,v in enumerate(z))/10
    return 2*(F('8.3')*M*D+F('1.56')*(M*Dw+Mw*D))
def sqrt_up(x,n=14):
    z=x*10**(2*n);a=isqrt(z.numerator//z.denominator)
    if a*a<z:a+=1
    return F(a,10**n)
def optical(t,H):
    wl,wu,pl,pu=map(F,rows[t]);ws,bs=rates[t]
    drift=(F('38.371645')*H*H+cap(H)+(ws+2*wu)*H/2)/(1-2*H)
    r=F('.867')*H
    mixes=[axial(r,i) for i in range(3)]
    # G2765: on STF diagonal subspace T^*T=6 I.
    err=sqrt_up(sum((2*(drift+m))**2 for m in mixes)/6)
    return err,mixes
def sign(t,H,L,k):
    ew,mixes=optical(t,H);eb=clock(t,L,k);ea=2*ew+eb
    wl,wu,pl,pu=map(F,rows[t]);err=(ea+eb)*(wu+pu/2)+ea*eb
    return ew,eb,wl*wl-pu*pu/4-err,wu*wu-pl*pl/4+err,mixes
if __name__=='__main__':
    for H in map(F,('0.000001','0.000003','0.000005','0.000007','0.000009','0.00001','0.000012')):
        for t in ('1.06','1.085'):
            ew,eb,lo,hi,mix=sign(t,H,F('.0003'),F(1,2))
            print(t,'H',float(H),'L',.0003,'W error',upp(ew),'axis mixed',*[upp(m) for m in mix],'S interval',floor(lo*10**12)/10**12,ceil(hi*10**12)/10**12,flush=True)
        assert sum(axial(F('.867')*H,i) for i in range(3))==magnetic(F('.867')*H)
    for H in map(F,('0.0000003','0.0000005','0.0000007','0.000001','0.0000015')):
        for t in ('1.064','1.08'):
            ew,eb,lo,hi,_=sign(t,H,F('.00004'),F(1,2))
            print('closer',t,'H',float(H),'L',.00004,'W error',upp(ew),'S interval',floor(lo*10**12)/10**12,ceil(hi*10**12)/10**12,flush=True)
    assert sign('1.06',F('.000003'),F('.0003'),F(1,2))[2]>0
    assert sign('1.085',F('.000003'),F('.0003'),F(1,2))[3]<0
