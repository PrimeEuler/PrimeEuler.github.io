"""Uniform small-H folded bounds, no fixed far-cutoff floor.
Generic O(H) for x/y, O(H² log(1/H)) for z in frozen source.
"""
from fractions import Fraction as F
from itertools import product as cart
from functools import lru_cache
from cone2713_pair_tail import FAC,K,SCALE,coeffs,product
from cone2770_screen_modulus import moments
from cone2803_axis_folded_tail import coeffdata
# For j=max |input integer| >=1, k<=1.733j, |q_i|<=j.
A0=F('8.3')+F('1.56')*F('1.733')
D0=83+41*F('1.733')+F('3.13')*F('1.733')**2
assert max(A0,D0*F('1.733')/20)<15
assert max(A0*F('1.733')*3/16,D0*F('1.733')/20)<15
# envelope <=15 j min(1,j²H²) for same axis;
# <=15 |q_i| j H min(1,jH) for different max axis.
@lru_cache(None)
def finite(a,m,power):
    _,hi,_=coeffs(a,m)
    return F(2*sum(hi[K+j]*j**power for j in range(1,K+1)),SCALE)
def logceil(n):
    return max(0,(n-1).bit_length())
def term(a,m,H,same):
    assert 0<H<=F(1,K)
    N=int(1/H);n=logceil((N+K-1)//K)
    _,_,_,C=coeffdata(a,m)
    if same:
        far=3*H if m==1 else H*H*(n+2)
        return 15*(finite(a,m,3)*H*H+C*far)
    far=H*H*(n+2) if m==1 else H*H*(F(1,K)+2*H)
    return 15*(finite(a,m,2)*H*H+C*far)
def bound(H,axis):
    v=F(0)
    for a,b in cart(FAC,repeat=2):
        ps=a+b;M=[coeffdata(*p)[1] for p in ps];Q=[moments(*p)[1]/M[i] for i,p in enumerate(ps)]
        for l,p in enumerate(ps):
            same=l%3==axis
            w=F(1) if same else Q[axis]+Q[axis+3]
            v+=term(*p,H,same)*w*product(M[j] for j in range(6) if j!=l)/100
    return v
if __name__=='__main__':
    print('exact envelope constant checks PASS',float(A0),float(D0),flush=True)
    for H in map(F,('1e-4','1e-6','1e-8','1e-10','1e-12')):
        v=[bound(H,i) for i in range(3)]
        print('H',float(H),'no-floor upper',*[float(x) for x in v],'x/H',float(v[0]/H),'y/H',float(v[1]/H),'z/H²',float(v[2]/H**2),flush=True)
