"""Certified shift bounds for ALL finite-estimator zeros in [1.064,1.08].
Uses a completed directed slope cover; no derivative of detector itself needed.
"""
from fractions import Fraction as F
from math import floor,ceil
from pathlib import Path
from functools import lru_cache
from bisect import bisect_right
import json
from cone2790_axial_optics import axial,sqrt_up
from cone2771_even_envelope import cap
from cone2781_fermi_sign import spatial
from cone2787_weighted_magnetic import rates
from cone2795_full_slope import readrows,covercheck,KEY
from cone2713_pair_tail import upp
def ff(x):return F(float(x))    # recover exact binary64 endpoints from upstream JSON
def t(x):return F(str(x))      # exact decimal slab endpoints
def endpoints(rows):
    return [(t(r['a']),t(r['b'])) for r in rows]
def row_error(rows,i,H,k):
    r=rows[i];a,b=t(r['a']),t(r['b']);L=F('1.08')*H
    assert 0<H<=F('.0001') and 2*L<F('.001')
    # Each clock/optical evaluation lies in [a-.001,b+.001].
    # Use exact outward rates over every intersecting center slab, with G2785 endpoint extensions.
    nearby=[x for x in rows if t(x['a'])<=b+F('.001') and t(x['b'])>=a-F('.001')]
    w_rates=[ff(x['Ws']) for x in nearby];b_rates=[ff(x['Bs']) for x in nearby]
    for ts in ('1.064','1.08'):
        if a-F('.001')<F(ts)<b+F('.001'):
            ws,bs=rates[ts];w_rates.append(ws);b_rates.append(bs)
    ws=max(w_rates);bs=max(b_rates)
    wl,wu=map(ff,r['Wnorm']);rl,ru=map(ff,r['rad']);bm=ff(r['Bmax'])
    drift=(F('38.371645')*H*H+cap(H)+(ws+2*wu)*H/2)/(1-2*H)
    ew=sqrt_up(sum((2*(drift+axial(F('.867')*H,j)))**2 for j in range(3))/6)
    R=F('.633') if k==1 else F('1.05')
    eb=bs*(k*L+L*L/(1-L*L))+F(7,4)*spatial(R*L)
    coarse=2*ew+eb
    # If ghat=0: |S|<=2 ew Bmax +2 Rmax eb+2 ew eb+eb^2.
    # R+w >= max(rl+wl,2rl-coarse).
    den=max(rl+wl,2*rl-coarse)
    es=2*ew*bm+2*ru*eb+2*ew*eb+eb*eb
    return min(coarse,es/den),ew,eb,es
@lru_cache(None)
def data_for(parts):
    xs=[p[0] for p in parts];pre=[F(0)]
    for a,b,m in parts:pre.append(pre[-1]+(b-a)*m)
    return xs,pre
def integral(parts,a,b):
    xs,pre=data_for(tuple(parts))
    def primitive(z):
        i=bisect_right(xs,z)-1
        return pre[i]+(z-xs[i])*parts[i][2]
    return primitive(b)-primitive(a)
def mincost(parts,d,measured=None,sgn=1):
    # min over all subsegments length d with one endpoint in measured slab if requested.
    left,right=parts[0][0],parts[-1][1]
    lo,hi=left,right-d
    if measured:
        a,b=measured
        if sgn==1:lo,hi=max(lo,a),min(hi,b)
        else:lo,hi=max(lo,a-d),min(hi,b-d)
    if lo>hi:return None
    xs={lo,hi}
    for a,b,m in parts:
        for z in (a,b,a-d,b-d):
            if lo<=z<=hi:xs.add(z)
    return min(integral(parts,x,x+d) for x in xs)
def select_slopes(rows,delta):
    for key in ('1/100000','1/20000','1/10000','1/5000','1/2500','1/1000','1/10'):
        if delta>F(key):continue
        vals=[ff(x['g_s_lower'][key]) for x in rows if x['g_s_lower'][key] is not None]
        if min(vals)>0:
            m=min(vals)
            return key,[(t(x['a']),t(x['b']), (ff(x['g_s_lower'][key]) if x['g_s_lower'][key] is not None else m)/t(x['b'])) for x in rows]
    return None,None
def bound(rows,H,k):
    errors=[row_error(rows,i,H,k) for i in range(len(rows))]
    delta=max(r[0] for r in errors)
    key,parts=select_slopes(rows,delta)
    if parts is None:return dict(H=float(H),k=float(k),delta=upp(delta),status='unresolved band')
    width=parts[-1][1]-parts[0][0]
    m=min(z[2] for z in parts)
    uniform=min(width,delta/m)
    # Min integral over subsegments; bisection on length; return outward upper.
    lo,hi=F(0),uniform
    for _ in range(30):
        d=(lo+hi)/2
        cost=mincost(parts,d)
        if cost>delta:hi=d
        else:lo=d
    pooled=hi
    # Localize measured endpoint slab using its own delta. A subsegment toward
    # exact root of length d must pay at most its local error, by monotonic g in the band.
    out=[]
    for p,er,row in zip(parts,errors,rows):
        wl,wu=map(ff,row['Wnorm']);rl,ru=map(ff,row['rad'])
        if rl-wu>er[0] or wl-ru>er[0]:continue
        for sgn in (-1,1):
            lo,hi=F(0),pooled
            for _ in range(25):
                d=(lo+hi)/2;c=mincost(parts,d,p[:2],sgn)
                if c is None or c>er[0]:hi=d
                else:lo=d
            out.append(hi)
    assert out
    return dict(H=float(H),k=float(k),band=key,delta=upp(delta),min_g_t=float(m),uniform=upp(uniform),piecewise=upp(pooled),local=upp(max(out)),Werr=upp(max(x[1] for x in errors)),Berr=upp(max(x[2] for x in errors)))
if __name__=='__main__':
    # Finite-measurement endpoint sign at H<=1.5e-6 inherited G2793 (for largest
    # H, bound monotone in underlying positive phase/clock moduli).
    toy=[(F(0),F(1),F(2)),(F(1),F(2),F(1)),(F(2),F(3),F(3))]
    assert mincost(toy,F(1,2))==F(1,2) and mincost(toy,F(3,2))==F(2)
    assert mincost(toy,F(1,2),(F(0),F(1,4)),1)==F(1)
    path='cone2795_full_slope_results.txt'
    rows=readrows(path);covercheck(rows)
    for H in map(F,('0.00000001','0.00000003','0.0000001','0.0000003','0.000001','0.0000015','0.000003','0.00001','0.000015')):
        for k in (F(1),F(1,2)):
            print(json.dumps(bound(rows,H,k)),flush=True)
