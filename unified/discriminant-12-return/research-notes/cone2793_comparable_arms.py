"""Comparable clock proper radius and optical affine span: L=t0 H.
No identification of physical endpoints; lambda/L=(exp(2H)-1)/(2H).
"""
from fractions import Fraction as F
from math import floor,ceil
from cone2792_correlated_scalar import sign
def test(H,ts,k):
    ok=True
    for j,t in enumerate(ts):
        L=F(t)*H
        lo,hi=sign(t,H,L,k)
        print(t,'H',float(H),'L',float(L),'mirror',('fixed' if k==1 else 'free'),'S enclosure',floor(lo*10**12)/10**12,ceil(hi*10**12)/10**12,flush=True)
        ok &= lo>0 if j==0 else hi<0
    print('paired sign',ok,flush=True)
    return ok
if __name__=='__main__':
    for H in map(F,('0.000012','0.000014','0.000015','0.000016','0.00002')):
        for k in (F(1),F(1,2)):test(H,('1.06','1.085'),k)
    for H in map(F,('0.000001','0.0000015','0.000002')):
        for k in (F(1),F(1,2)):test(H,('1.064','1.08'),k)
    H=F('.000012')
    assert test(H,('1.06','1.085'),F(1))
