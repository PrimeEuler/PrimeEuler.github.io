"""Rigorous omitted ordered Fourier-pair majorant on inclusive box J.
mpmath.iv outward intervals; endpoint conversion to integers is exact.
Fixedpoint intervals, exact integer pair sums, rational analytic far tail.
Dependencies: cone2708_anchor_bounds.py, mpmath, sympy.
"""
from mpmath import iv
from fractions import Fraction as F
from functools import lru_cache
from cone2708_anchor_bounds import tail_p
iv.dps=40
SCALE=10**16
K=4096
def rational(mpf_tuple):
    sign,man,exp,bc=mpf_tuple
    return F((-1 if sign else 1)*man)*(F(2)**exp)
def floor(x): return x.numerator//x.denominator
def ceil(x): return -floor(-x)
def enclosure(a,j,m):
    x=iv.mpf(a)*j/2
    if j==0: y=iv.mpf(a)*96/(105*iv.pi*4) # 2^4*3!/(7!!)=96/105
    else:
        z=iv.sin(x)/x
        w=iv.sin(x)/x**2-iv.cos(x)/x
        for n in (1,2): z,w=w,(2*n+1)*w/x-z
        y=iv.mpf(a)*96*w/(4*iv.pi*x**3)
    if m:y*=iv.mpf(j)/2
    y=abs(y)
    lo,hi=map(rational,y._mpi_)
    return max(0,floor(lo*SCALE)),ceil(hi*SCALE)
@lru_cache(None)
def coeffs(a,m):
    v=[enclosure(a,j,m) for j in range(K+1)]
    lo=[v[abs(j)][0] for j in range(-K,K+1)]
    hi=[v[abs(j)][1] for j in range(-K,K+1)]
    cap=F(sum(hi),SCALE)+F(tail_p(3,a,K,m))
    return lo,hi,cap
def pair_ret_lower(a,b,J):
    # lower sum over |p|,|k|,|p+k|<=J, all terms nonnegative.
    av=coeffs(*a)[0][K-J:K+J+1];bv=coeffs(*b)[0][K-J:K+J+1]
    prefix=[0]
    for x in bv:prefix.append(prefix[-1]+x)
    out=0
    for p,x in zip(range(-J,J+1),av):
        l=max(-J,-J-p);r=min(J,J-p)
        out+=x*(prefix[r+J+1]-prefix[l+J])
    return F(out,SCALE**2)
def product(xs):
    v=F(1)
    for x in xs:v*=x
    return v
FAC=[((1,0),(2,1),(1,0)),((1,1),(2,0),(1,0))]
@lru_cache(None)
def omitted(J):
    E=F(0)
    for a in FAC:
        for b in FAC:
            allpairs=product(coeffs(*i)[2]*coeffs(*k)[2] for i,k in zip(a,b))
            kept=product(pair_ret_lower(i,k,J) for i,k in zip(a,b))
            E+=(allpairs-kept)/100
    return E
def upp(x,n=12):return float(F(ceil(x*10**n),10**n))
if __name__=='__main__':
    for a,m in ((1,0),(1,1),(2,0),(2,1)):
        print('1D l1 cap a,m',a,m,upp(coeffs(a,m)[2]),flush=True)
    M=sum(product(coeffs(*i)[2] for i in a)/10 for a in FAC)
    print('field joint l1 cap',upp(M),flush=True)
    for J in (23,31,47,63,95,127,191,255,511,1024):
        E=omitted(J)
        print('J',J,'omitted pair cap',upp(E),'W cap s<=.06',upp(F(27,5)*E),flush=True)
