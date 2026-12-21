"""Rational sign and nondegeneracy margins, no off-center uniqueness radius claim."""
from fractions import Fraction as F
from cone2771_even_envelope import cap
# outward widened completed G2769/2770 caps:
WL=F('38.371645');PL=F('14.645159')
WT=F('38.108783');PT=F('7.389919') # 22.5429802598+15.5658012704 < 38.108783
rows={
'1.06':('0.01829818268','0.02204542522','0.03128913096','0.03128913098'),
'1.064':('0.01772027150','0.02228660759','0.03463660804','0.03463660805'),
'1.085':('0.01611800885','0.02510079460','0.05251660965','0.05251660966')}
def bound(r,ds):
    return WL*r*r+cap(r)+WT*ds,PL*r*r+PT*ds
def sign(t,r,ds,noise):
    w0,w1,p0,p1=map(F,rows[t])
    ew,ep=bound(r,ds)
    wl,wu=w0-ew,w1+ew
    pl,pu=p0-ep,p1+ep
    assert wl>0 and pl>0
    lo=wl*wl-pu*pu/4;hi=wu*wu-pl*pl/4
    # tomography errors eps_W=eps_B=noise, eps_A<=3 noise
    err=4*noise*(wu+pu/2)+3*noise*noise
    print(t,'r',float(r),'ds',float(ds),'epsW,P',float(ew),float(ep),
          'S interval',float(lo),float(hi),'measured S interval',float(lo-err),float(hi+err),flush=True)
    return lo-err,hi+err
if __name__=='__main__':
    r=F('.002');ds=F('.000005')
    assert sign('1.06',r,ds,F('.0001'))[0]>0
    assert sign('1.085',r,ds,F('.0001'))[1]<0
    # uniform nonzero W on center [1.06,1.085] inherited G2745 min .004069918...
    ew,_=bound(r,F(0))
    assert F('.0040699')-ew>0
    print('uniform W lower in r=.002 tube:',float(F('.0040699')-ew))
    # narrower interval with nondegenerate channels at every event
    r=F('.0015')
    assert sign('1.064',r,F(0),F(0))[0]>0
    assert sign('1.085',r,F(0),F(0))[1]<0
    ew,ep=bound(r,F(0))
    ab=F('.0097070')*F('.3008')-ew-ep/2
    assert ab>0
    print('nondegenerate A and B lower throughout [1.064,1.085], r=.0015:',float(ab))
    print('at least one D=1 on every fixed comoving line in either tube; no quantified uniqueness radius')
