"""Axis-resolved folded optical magnetic cap, one-large-coordinate vs multiple-large.
All tail bin arithmetic exact with fixed rational outward rounding; Euclidean inner shell
as G2800. No new spectral data or evolution.
"""
from fractions import Fraction as F
from functools import lru_cache
from itertools import product as cart
import numpy as np
from cone2713_pair_tail import FAC,K,SCALE,coeffs,product,ceil,upp
from cone2708_anchor_bounds import tail_p
from cone2737_euclidean_shell import shell_euclidean,ru,add,mul,sumup
from cone2800_folded_magnetic import half
from cone2790_axial_optics import axial
TH=F(1,16)
Qgood=(1+TH)/2
Kgood=F('.54')
assert Kgood*Kgood >= Qgood*Qgood+2*TH*TH
def rnd(x):return F(ceil(x*10**26),10**26)
@lru_cache(None)
def coeffdata(a,m):
    _,hi,M=coeffs(a,m)
    pref=[0]
    for j in range(1,K+1):pref.append(pref[-1]+2*hi[K+j])
    e=3-m;C=F(tail_p(3,a,K,m))*e*K**e
    return pref,M,e,C
def tail(a,m,B):
    pref,M,e,C=coeffdata(a,m)
    if B<K:return F(pref[K]-pref[B],SCALE)+C/e/K**e
    return C/e/B**e
def band(a,m,B,D):
    pref,M,e,C=coeffdata(a,m)
    if D<=K:return F(pref[D]-pref[B],SCALE)
    assert B>=K
    return C/e*(F(1,B**e)-F(1,D**e))
# positive half-density in z=d/H: 12(1/4-z²), z in [0,1/2]
def moment(j,a,b):return 3*(b**(j+1)-a**(j+1))/(j+1)-12*(b**(j+3)-a**(j+3))/(j+3)
assert [moment(j,F(0),F(1,2)) for j in range(4)]==[1,F(3,16),F(1,20),F(1,64)]
def integrated(A,D,q,H):
    if not A or not D or not q:return F(0)
    # folded mode: min(A,D H z) * min(1,1.733 q H z).
    U=D*H;V=F('1.733')*q*H
    points=sorted({F(0),F(1,2),min(F(1,2),A/U),min(F(1,2),1/V)})
    out=F(0)
    for a,b in zip(points,points[1:]):
        mid=(a+b)/2
        v,i=(U,1) if U*mid<=A else (A,0)
        w,j=(V,1) if V*mid<=1 else (F(1),0)
        out+=v*w*moment(i+j,a,b)
    return out
def env(k,q,H):
    # Split vector and tensor derivative bounds from G2800 (scalar sym M=0).
    return rnd(integrated(F('8.3'),83+F('19.1')*k,q,H)+integrated(F('1.56')*k,F('21.85')*k+F('3.13')*k*k,q,H))
assert F('19.1')>=F('1.061')*18 and F('21.85')>=F('.867')*F('25.2')
@lru_cache(None)
def bins(J=128):
    # group bin masses by maximum coordinate direction; bad region = some other coordinate > TH*j.
    # For B<j<=D, use union mass for other coordinate > floor(TH*B).
    B=J;out=[]
    while B<2**40:
        D=min(K,(17*B+15)//16) if B<K else (17*B+15)//16
        good=[F(0)]*3;bad=F(0)
        for a,b in cart(FAC,repeat=2):
            ps=a+b;M=[coeffdata(*p)[1] for p in ps]
            T=[min(M[i],tail(*p,B//16)) for i,p in enumerate(ps)]
            for i,p in enumerate(ps):
                mass=band(*p,B,D)*product(M[j] for j in range(6) if j!=i)/100
                good[i%3]+=mass
                bad+=mass*min(F(1),sum(T[j]/M[j] for j in range(6) if j!=i))
        out.append((D,tuple(map(rnd,good)),rnd(bad)))
        B=D
    # Ultimate tail crude A(k), k<=1.733 j, integrated exactly.
    ultimate=F(0)
    for a,b in cart(FAC,repeat=2):
        ps=a+b;M=[coeffdata(*p)[1] for p in ps]
        for i,p in enumerate(ps):
            _,_,e,C=coeffdata(*p)
            z=C*(F('8.3')*F(1,e*B**e)+F('1.56')*F('1.733')*F(1,(e-1)*B**(e-1)))
            ultimate+=z*product(M[j] for j in range(6) if j!=i)/100
    return out,rnd(ultimate)
@lru_cache(None)
def inner(H,J=128):
    V,_,_,_=shell_euclidean(J)
    j=np.arange(len(V),dtype=float);k=(j[:,None]+j[None,:])/2
    A=add(ru(F('8.3')),mul(ru(F('1.56')),k))
    D=add(add(83.,mul(41.,k)),mul(ru(F('3.13')),mul(k,k)))
    E=np.minimum.reduce([A,mul(D,ru(3*H/16)),mul(mul(A,k),ru(F('1.733')*3*H/16)),mul(mul(D,k),ru(F('1.733')*H*H/20))])
    return F(float(sumup(mul(mul(V[:,None],V[None,:]),E))))
@lru_cache(None)
def folded(H):
    bb,last=bins();g=[F(0)]*3;bad=F(0)
    for j,good,other in bb:
        ka=Kgood*j
        eg=env(ka,Qgood*j,H)
        en=env(ka,TH*j,H)
        eb=env(F('1.733')*j,F(j),H)
        for i in range(3):g[i]+=eg*good[i]+en*(sum(good)-good[i])
        bad+=eb*other
    base=inner(H)
    return tuple(rnd(x+bad+base+last) for x in g),tuple(map(rnd,g)),rnd(bad),rnd(base),last
def controls():
    # exact folded piece polynomial controls, both saturations and just one.
    assert integrated(F(100),F(4),F(1),F(1,10))==F(4)*F('1.733')*F(1,100)/20
    assert integrated(F(0),F(1),F(1),F(1))==0
    # Compare exact piece integral with direct split quadrature, sanity only.
    from scipy.integrate import quad
    from random import Random
    rng=Random(2803);worst=0.
    for _ in range(40):
        A,D,q,H=(F(rng.randint(1,100),10) for j in range(4))
        xs=[0.,.5]+[float(x) for x in (A/(D*H),1/(F('1.733')*q*H)) if 0<x<F(1,2)]
        ref=quad(lambda z:(3-12*z*z)*min(float(A),float(D*H)*z)*min(1,float(F('1.733')*q*H)*z),0,.5,points=sorted(xs),epsabs=1e-12)[0]
        worst=max(worst,abs(float(integrated(A,D,q,H))-ref))
    assert worst<1e-12
    print('kernel controls max discrepancy',worst,flush=True)
if __name__=='__main__':
    controls()
    bb,last=bins();print('bins',len(bb),'ultimate',float(last),flush=True)
    for H in map(F,('1e-8','1e-7','1e-6','3e-6','1e-5','3e-5','1e-4')):
        v,g,b,i,l=folded(H)
        dr=[axial(F('.325')*H,j)/(1-H) for j in range(3)]
        print('H',float(H),'folded',*[float(x) for x in v],'good',*[float(x) for x in g],'bad',float(b),'inner',float(i),'direct',*[float(x) for x in dr],flush=True)
