"""At any measured zero: physical curvature and conditional secant deficit bounds."""
from fractions import Fraction as F
from cone2796_detector_displacement import readrows,covercheck,row_error,ff
from cone2713_pair_tail import upp
import json
def bounds(rows,H,k):
    dmax=xmax=amax=F(0);count=0
    for i,row in enumerate(rows):
        delta,ew,eb,es=row_error(rows,i,H,k)
        wl,wu=map(ff,row['Wnorm']);rl,ru=map(ff,row['rad'])
        if rl-wu>delta or wl-ru>delta:continue
        # at a measured zero, |g|<=delta; strengthen true lower radii jointly.
        wl=max(wl,rl-delta);rl=max(rl,wl-delta)
        # D=R/w; x_A/h=D^2-1=-S/w^2.
        d=delta/wl
        x=min(es/(wl*wl),d*(2+d))
        # ||A||||B|| >=2wR |sin(W,P)| > .6016 wR by G2754.
        angle=min(F(1),es/(F('.6016')*wl*rl),x/(F('.6016')*max(F(0),1-d))) if d<1 else min(F(1),es/(F('.6016')*wl*rl))
        dmax=max(dmax,d);xmax=max(xmax,x);amax=max(amax,angle);count+=1
    assert count
    return dict(H=float(H),k=float(k),active_slabs=count,D_minus_one=upp(dmax),x_A_over_h=upp(xmax),AMGM_deficit=upp(xmax*xmax),cos_AB=upp(amax),both_secant_products_positive=xmax<1)
if __name__=='__main__':
    rows=readrows('cone2795_full_slope_results.txt');covercheck(rows)
    for H in map(F,('0.00000001','0.0000001','0.000001','0.0000015','0.00001','0.000015')):
        for k in (F(1),F(1,2)):print(json.dumps(bounds(rows,H,k)),flush=True)
