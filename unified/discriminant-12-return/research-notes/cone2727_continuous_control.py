"""Numerical kernel checks and exact rational coverage/threshold log replay.
The interval calculations and analytic proofs are in the prior scripts.
"""
from math import sqrt,exp,sin,cos
from scipy.integrate import quad
import numpy as np
from fractions import Fraction as F
from pathlib import Path
import json
from cone2723_piecewise_remainder import moments,sup_log
from cone2715_local_interval import data
def controls():
    rng=np.random.default_rng(2727);err=0;err2=0;maxratio=0.
    for _ in range(100):
        L=10**rng.uniform(-2,5);c=rng.choice([1,1.5]);w=sqrt(1+c*L)
        u=rng.uniform(0,.06);d=rng.uniform(0,.06-u)
        K=exp(-2*u)*(exp(-2*d)-exp(-d)*(cos(w*d)-sin(w*d)/w))
        ans=exp(-2*u)*(2+c*L)*quad(lambda v:exp(-2*(d-v))*exp(-v)*sin(w*v)/w,0,d,epsabs=1e-14,epsrel=1e-12)[0]
        err=max(err,abs(K-ans));assert abs(K)<=min(2,(2+c*L)*d*d/2)+1e-13
        maxratio=max(maxratio,abs(K)/((2+c*L)*d*d/2))
        R=exp(-d)-2*cos(sqrt(1+L)*d)
        assert abs(R)<=min(3,1+d+(1+L)*d*d)+1e-13
    print('100 kernel integral identity max error',err,'max quadratic cap ratio',maxratio)
    # Direct high-order quadratures of piecewise positive envelopes: control
    # only, not part of the certified rational bound.
    for _ in range(100):
        b=int(rng.integers(1,600));tt=1+F(int(rng.integers(1,61)),1000)
        s=sup_log(tt);k2=F(b*b,4);o2=3*k2;g2=2+F(3,2)*k2;w2=1+k2
        S=R=F(0)
        for a,b0,c,d,e,f,g,h in moments(8):
            a,b0,c,d,e,f,g,h=a*s,b0*s**3,c*s**3,d*s**5,e*s**5,f*s**2,g*s**6,h*s**7
            S+=min(4*a,o2*b0,g2*c,o2*g2*d/4)
            R+=min(12*a,o2**2*e/8,4*(a+f+w2*c),o2**2*(e+g+w2*h)/24)
        S0=quad(lambda u:min(2,float(g2)*(float(s)-u)**2/2)*min(2,float(o2)*u*u/2),0,float(s),epsabs=1e-11,limit=150)[0]
        R0=quad(lambda u:min(3,1+float(s)-u+float(w2)*(float(s)-u)**2)*min(4,float(o2)**2*u**4/24),0,float(s),epsabs=1e-11,limit=150)[0]
        assert S0<=float(S)+1e-9 and R0<=float(R)+1e-9
        err2=max(err2,S0-float(S),R0-float(R))
    print('100 independent segment majorant controls max excess',err2)
    C,_,b=data()
    assert b[1]==F(-3,4) and all(all(x==0 for x in c[:4]) for c in C[0])
    print('exact apex Q(0) = (81/16)*(1,1,-2)')
def rows(file,prefix=''):
    return [json.loads(s[len(prefix):],parse_float=F) for s in Path(file).read_text().splitlines() if s.startswith(prefix+'{')]
def replay():
    ss=rows('cone2722_continuous_weyl_results.txt')
    early=[r for r in ss if r['b']<=F('1.04')]
    late=rows('cone2725_threshold_certificate_results.txt','late ')
    cover=early+late
    assert ss[0]['a']==cover[0]['a']==1 and ss[-1]['b']==cover[-1]['b']==F('1.06')
    for rs in [ss,cover]:
        assert all(a['b']==b['a'] for a,b in zip(rs,rs[1:]))
        assert all(r['a']<r['b'] and r['Wnorm'][0]>0 for r in rs)
    assert all(r['Qnorm'][0]>0 and r['Wxx_upper']<0 for r in ss)
    assert all(r['D'][1]<1 for r in cover)
    print('exact rational endpoint coverage:',len(ss),'positivity slabs;',len(cover),'subunit slabs; uniform upper',float(max(r['D'][1] for r in cover)))
    ps=rows('cone2725_threshold_certificate_results.txt','point ')+rows('cone2726_crossing_windows_results.txt','point ')
    q={r['a']:r['D'] for r in ps}
    for a,b,v in [('1.035','1.04',F(1,3)),('1.045','1.05',F(1,2))]:
        assert q[F(a)][1]<v<q[F(b)][0]
        print('strict crossing bracket',str(v),a,b)
if __name__=='__main__':controls();replay()
