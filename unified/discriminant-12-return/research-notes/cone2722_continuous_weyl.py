"""Uniform slab enclosures for the frozen continuum W and D.
Frozen interval reference (2716) supports a positive interval via TBox.
Local numerator divided by log(t)^2 before evaluating, including apex extension.
No dynamic FFT. Explicit same arithmetic assumptions as G2720.
"""
import json
import numpy as np
from fractions import Fraction as F
from mpmath import iv
from cone2715_local_interval import data,I as ivrat,eval_poly
from cone2716_reference_interval import ref,init,pack,fromiv,lower,upper,I
from cone2717_refined_reference_tail import sharp
from cone2721_quadratic_kernel import cap
iv.dps=40
class TBox:
    def __init__(self,a,b):
        self.numerator=iv.mpf([ivrat(a).a,ivrat(b).b]);self.denominator=1
def local_slab(T,D):
    C,caps,b=D;s=iv.log(T);r=F(3,50)
    e0=r**61/(1-r);ed=r**60*(61-60*r)/(1-r)**2
    def rem(B,e):
        x=ivrat(F(int(B.numerator),int(B.denominator))*e)
        return iv.mpf([-x.b,x.b])
    V=[[eval_poly(c,s)+rem(B,e0) for c in group] for group,B in zip(C,caps)]
    Vd=[eval_poly([c[j]*j for j in range(1,len(c))],s)+rem(caps[0],ed) for c in C[0]]
    bz=sum(ivrat(c)*s**m for m,c in b.items())
    S=[bz**2,bz**2,-2*bz**2]
    Wloc=[ivrat(F(3,2))/T**2*(-3*si/T**2+(-vd/3+vl-2*va/3)/T) for si,vd,vl,va in zip(S,Vd,V[1],V[2])]
    assert all(c[0]==c[1]==0 for c in C[0]) and all(m>=1 for m in b)
    Vs=[eval_poly(c[2:],s)+rem(caps[0],r**59/(1-r)) for c in C[0]]
    zs=sum(ivrat(c)*s**(m-1) for m,c in b.items())
    Ss=[zs**2,zs**2,-2*zs**2]
    Q=[v/T**3+9*si/T**4 for v,si in zip(Vs,Ss)]
    return Wloc,iv.sqrt(sum(v**2 for v in Q)),s,Q
def normbox(W):
    m=np.where((W.l>0)|(W.h<0),np.minimum(abs(W.l),abs(W.h)),0.)
    M=np.maximum(abs(W.l),abs(W.h))
    # safe 1e-16 absolute cushion on 3-term squared norm as G2720.
    return max(0.,lower(np.sqrt(max(0.,lower(np.sum(lower(m*m)))-1e-16)))),upper(np.sqrt(upper(np.sum(upper(M*M)))+1e-16))
def slab(a,b,J,fs,D):
    T=TBox(a,b);Wl,Qn,s,Q=local_slab(T.numerator,D)
    W=ref(J,T,fs)+pack([fromiv(x) for x in Wl])
    nlo,nhi=normbox(W);e=upper(float(sharp(J)+cap(b,128,tlo=a)))
    wnlo=max(0.,lower(nlo-e));wnhi=upper(nhi+e)
    p=fromiv(Qn);cx=upper(W.h[0]+e)
    row=dict(a=float(a),b=float(b),J=J,Wnorm=[wnlo,wnhi],Wxx_upper=cx,Qnorm=[float(p.l),float(p.h)],error=e,anchor_norm=[nlo,nhi])
    if wnlo>0:
        quot=I(p.l,p.h)/(2*I(wnlo,wnhi));dd=quot*fromiv(s**2)
        # log(t)/(t-1) decreases from 1. Enclose from endpoints.
        rat=lambda t: iv.mpf(1) if t==1 else iv.log(ivrat(t))/ivrat(t-1)
        ratbox=fromiv(iv.mpf([rat(b).a,rat(a).b]))
        epsquot=quot*ratbox*ratbox
        row.update(D_over_s2=[float(quot.l),float(quot.h)],D_over_eps2=[float(epsquot.l),float(epsquot.h)],D=[max(0.,float(dd.l)),float(dd.h)])
    return row
if __name__=='__main__':
    J=47;fs=init(J);D=data();rows=[]
    def cover(a,b):
        row=slab(a,b,J,fs,D)
        if row['Wnorm'][0]<=0 or row['Qnorm'][0]<=0:
            assert b-a>F(1,100000)
            m=(a+b)/2;cover(a,m);cover(m,b)
        else:
            rows.append(row);print(json.dumps(row),flush=True)
    for k in range(12):cover(1+F(k,200),1+F(k+1,200))
    print('validated slab count',len(rows))
    print('uniform Wnorm lower/upper',min(r['Wnorm'][0] for r in rows),max(r['Wnorm'][1] for r in rows))
    print('uniform Wxx upper',max(r['Wxx_upper'] for r in rows))
    print('uniform Qnorm lower/upper',min(r['Qnorm'][0] for r in rows),max(r['Qnorm'][1] for r in rows))
    print('uniform D/(t-1)^2 bounds',min(r['D_over_eps2'][0] for r in rows),max(r['D_over_eps2'][1] for r in rows))
