"""Tightened point and late-time slab bounds from mean-value reference.
Continuity gives threshold existence; no claim of unique crossings or monotonicity.
"""
import json, pathlib
import numpy as np
from fractions import Fraction as F
from mpmath import iv
from cone2715_local_interval import data,I as ivrat
from cone2716_reference_interval import I,fromiv,pack,ref,init,upper,lower
from cone2722_continuous_weyl import TBox,local_slab,normbox
from cone2724_reference_derivative import derivative
from cone2717_refined_reference_tail import sharp
from cone2723_piecewise_remainder import cap
def cert(a,b,J,fs,D):
    T=TBox(a,b);Wl,Q,s,_=local_slab(T.numerator,D)
    m=(a+b)/2;W=ref(J,m,fs)
    if a!=b:
        V=derivative(J,T,fs)
        d=fromiv(iv.log(T.numerator)-iv.log(ivrat(m)))
        W=W+V*d
    W=W+pack([fromiv(x) for x in Wl])
    lo,hi=normbox(W);e=upper(float(sharp(J)+cap(b,128,tlo=a,n=8)))
    low=max(0.,lower(lo-e));high=upper(hi+e)
    if low>0:
        Di=fromiv(Q*s**2)/(2*I(low,high))
        vals=[max(0.,float(Di.l)),float(Di.h)]
    else:vals=[0.,float('inf')]
    return dict(a=float(a),b=float(b),J=J,anchor_norm=[lo,hi],error=e,Wnorm=[low,high],D=vals)
if __name__=='__main__':
    J=64;fs=init(J);D=data()
    for t in map(F,('1.02','1.04','1.06')):
        row=cert(t,t,J,fs,D);print('point',json.dumps(row),flush=True)
    # Earlier coverage copied from actual G2722 replay output with no alternate numerics.
    er=[json.loads(s) for s in pathlib.Path('cone2722_continuous_weyl_results.txt').read_text().splitlines() if s.startswith('{')]
    early=[r for r in er if r['b']<=1.04]
    assert len(early)==8 and early[0]['a']==1 and early[-1]['b']==1.04 and all(a['b']==b['a'] for a,b in zip(early,early[1:]))
    assert max(r['D'][1] for r in early)<1.
    print('early [1,1.04] D upper',max(r['D'][1] for r in early),flush=True)
    late=[]
    def cover(a,b):
        row=cert(a,b,J,fs,D)
        if row['D'][1]>=1:
            assert b-a>F(1,100000)
            m=(a+b)/2;cover(a,m);cover(m,b)
        else:late.append(row);print('late',json.dumps(row),flush=True)
    for k in range(8,12):cover(1+F(k,200),1+F(k+1,200))
    print('late slab count',len(late),'uniform D upper',max(r['D'][1] for r in late+early),flush=True)
