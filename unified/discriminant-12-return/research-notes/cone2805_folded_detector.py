"""Calibrated chord with certified folded magnetic cap; no changes to inherited clocks."""
from fractions import Fraction as F
from math import floor,ceil
from functools import lru_cache
from cone2790_axial_optics import sqrt_up
from cone2801_centered_full_detector import optical_space,clock_space
from cone2804_folded_axial_moment import best
import cone2801_centered_full_detector as base
from cone2713_pair_tail import upp
@lru_cache(None)
def ew(H,ws):
    # base optical space includes even W cap only; drop direct M (replaced by folded).
    space,_=optical_space(H,'chord')
    drift=(space+ws*3*H/16)/(1-H)
    mixes=best(H) # folded already normalized (Z_c >= 1), direct comparator divided by (1-H)
    return sqrt_up(sum((2*(drift+m))**2 for m in mixes)/6)
def errors(H,k,ws,bs,Lmax,kind):
    assert kind=='chord' and 0<H<=F('.0001')
    mad=F(1,4) if k==1 else F(81,256)
    return ew(H,ws),bs*(mad*H+3*H*H)+clock_space(H,k,Lmax)
def sign(ts,H,k,kind='chord'):
    old=base.errors
    try:
        base.errors=errors
        return base.sign(ts,H,k,kind)
    finally:base.errors=old
def row_error(rows,i,H,k):
    old=base.errors
    try:
        base.errors=errors
        return base.row_error(rows,i,H,k,'chord')
    finally:base.errors=old
if __name__=='__main__':
    for ends,hs in [(('1.064','1.08'),('4e-6','1e-5','2e-5','3e-5','4e-5','5e-5')), (('1.06','1.085'),('4e-5','6e-5','8e-5','1e-4'))]:
        for H in map(F,hs):
            for k in (F(1),F(1,2)):
                a,b=sign(ends[0],H,k),sign(ends[1],H,k)
                print(ends,'H',float(H),'k',float(k),'left lower',floor(a[0]*10**12)/10**12,'right upper',ceil(b[1]*10**12)/10**12,'Werr',upp(max(a[2],b[2])),'Berr',upp(max(a[3],b[3])),'PASS',a[0]>0 and b[1]<0,flush=True)
