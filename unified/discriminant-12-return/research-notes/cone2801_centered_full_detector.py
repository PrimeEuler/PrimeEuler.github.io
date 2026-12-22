"""Directed full linear detector bounds with centered target event, not common emission."""
from fractions import Fraction as F
from functools import lru_cache
from math import floor,ceil
from cone2790_axial_optics import axial,sqrt_up
from cone2771_even_envelope import cap
from cone2781_fermi_sign import spatial
from cone2787_weighted_magnetic import rates,rows as points
from cone2792_correlated_scalar import Bmax
from cone2796_detector_displacement import ff,t
from cone2713_pair_tail import upp
# Weighted optical radius moments, rounded upwards.
assert F('.388')**2>=F(3,20) and F('.325')**2>=F(27,256)
assert F('.867')**2>=F(3,4)
@lru_cache(None)
def optical_space(H,kind):
    r=F('.388')*H if kind=='chord' else H
    m=F('.325')*H if kind=='chord' else F('.867')*H
    return F('38.371645')*r*r+cap(r),tuple(axial(m,i) for i in range(3))
@lru_cache(None)
def clock_space(H,k,Lmax):
    return F(7,4)*spatial((F('.633') if k==1 else F('1.05'))*Lmax)
def errors(H,k,ws,bs,Lmax,kind):
    assert kind in ('chord','outward') and k in (1,F(1,2))
    assert 0<H<=F('.0001')
    # exp(2v)/Zc <= 1/(1-H), Zc>=1 by symmetry; positive envelope.
    space,mixes=optical_space(H,kind)
    drift=space+ws*3*H/16
    ew=sqrt_up(sum((2*(drift+m)/(1-H))**2 for m in mixes)/6)
    mad=F(1,4) if k==1 else F(81,256)
    # clock emits at s_c-kH, radius L=t_emit H, log pullback remainder <=3H^2
    eb=bs*(mad*H+3*H*H)+clock_space(H,k,Lmax)
    return ew,eb
def row_error(rows,i,H,k,kind='chord'):
    r=rows[i];a,b=t(r['a']),t(r['b']);L=F('1.08')*H
    nearby=[x for x in rows if t(x['a'])<=b+F('.001') and t(x['b'])>=a-F('.001')]
    w_rates=[ff(x['Ws']) for x in nearby];b_rates=[ff(x['Bs']) for x in nearby]
    for ts in ('1.064','1.08'):
        if a-F('.001')<F(ts)<b+F('.001'):
            ws,bs=rates[ts];w_rates.append(ws);b_rates.append(bs)
    ew,eb=errors(H,k,max(w_rates),max(b_rates),L,kind)
    wl,wu=map(ff,r['Wnorm']);rl,ru=map(ff,r['rad']);bm=ff(r['Bmax'])
    coarse=2*ew+eb;es=2*ew*bm+2*ru*eb+2*ew*eb+eb*eb
    return min(coarse,es/max(rl+wl,2*rl-coarse)),ew,eb,es
def sign(ts,H,k,kind):
    ew,eb=errors(H,k,*rates[ts],F(ts)*H,kind)
    wl,wu,pl,pu=map(F,points[ts]);bm=Bmax.get(ts,wu+pu/2)
    err=2*ew*bm+pu*eb+2*ew*eb
    return wl*wl-pu*pu/4-err-eb*eb,wu*wu-pl*pl/4+err,ew,eb
if __name__=='__main__':
    for kind in ('outward','chord'):
        for ends,hs in [(('1.064','1.08'),('1.5e-6','2e-6','3e-6','4e-6','5e-6','6e-6','7e-6','8e-6')), (('1.06','1.085'),('1e-5','1.5e-5','2e-5','2.5e-5','3e-5','4e-5'))]:
            for H in map(F,hs):
                for k in (F(1),F(1,2)):
                    a,b=sign(ends[0],H,k,kind),sign(ends[1],H,k,kind)
                    print(kind,ends,'H',float(H),'k',float(k),'left lower',floor(a[0]*10**12)/10**12,'right upper',ceil(b[1]*10**12)/10**12,'Werr',upp(max(a[2],b[2])),'Berr',upp(max(a[3],b[3])),'PASS',a[0]>0 and b[1]<0,flush=True)
