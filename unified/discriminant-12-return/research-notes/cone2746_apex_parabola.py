"""Frozen exact apex jets, screened initial coefficient, and controls."""
import json
from fractions import Fraction as F
import numpy as np
from mpmath import iv
from cone2715_local_interval import data,I as rat
from cone2716_reference_interval import I,pack,init,rationalI,ref,fromiv,lower,upper
from cone2722_continuous_weyl import normbox,TBox
from cone2724_reference_derivative import derivative
from cone2738_extended_points import ref_tail
from cone2740_extended_local_derivative import local_derivative
from cone2737_euclidean_shell import ru
def apex(J,fs,shift=False):
    """At s=0, W0=(9/2) sum H r0/(1+L). Optional translation x by pi."""
    F1,D1,F2,D2=fs
    y,z=np.meshgrid(np.arange(J+1)/2,np.arange(J+1)/2,indexing='ij')
    gyfz=F2[:,None]*F1[None,:];dyfz=D2[:,None]*F1[None,:]
    out=I(np.zeros(3));third=rationalI(1,3)
    for i in range(J+1):
        x=np.full_like(y,i/2);q=np.array([x,y,z]);L=(q*q).sum(axis=0)
        H=I(q*q)-I(L)*third
        r0=(F1[i]*dyfz+D1[i]*gyfz)/200
        if shift:r0=r0*[1,0,-1,0][i%4]
        X=H*r0/(1+L)
        out=out+(X-third*X.sum(axis=0)).sum(axis=(1,2))
    return rationalI(9,2)*out
def inflate(W,e):
    return I(lower(W.l-e),upper(W.h+e))
def norm_inflate(W,e):
    lo,hi=normbox(W);return I(max(0.,lower(lo-e)),upper(hi+e))
def C0(W,e):
    n=norm_inflate(W,e);assert n.l>0
    return fromiv(rat(F(81,16))*iv.sqrt(6))/(2*n)
def pair(x):return [float(x.l),float(x.h)]
def main():
    D=data();C,cap,b=D
    assert all(all(c[i]==0 for i in range(4)) for c in C[0])
    assert b[1]==F(-3,4) and all(k%2==1 for k in b)
    Wd,Q,Qd,Qlog=local_derivative(TBox(F(1),F(1)).numerator,D)
    assert all(float(x.a)<=0<=float(x.b) for x in Wd)
    assert float(Qlog.a)<=-4<=float(Qlog.b)
    print('exact local Q0=(81/16)(1,1,-2), Q_s(0)=-4Q0, Wloc_s(0)=0',flush=True)
    J=32;fs=init(J);A=apex(J,fs);B=ref(J,F(1),fs);X=derivative(J,TBox(F(1),F(1)),fs)
    for Y in (A-B,X+3*A):
        assert np.all(Y.l<=0) and np.all(Y.h>=0)
    print('independent finite reference control J32 max residual enclosure',float(np.max(np.maximum(abs((X+3*A).l),abs((X+3*A).h)))),flush=True)
    for J in (64,96,128):
        fs=init(J);A=apex(J,fs);e=ru(ref_tail(J,F(1)));K=C0(A,e)
        print(json.dumps(dict(J=J,apex_vec=[A.l.tolist(),A.h.tolist()],tail=float(e),Wnorm=pair(norm_inflate(A,e)),C0=pair(K))),flush=True)
    print('exact C_s(0)=-C0, D=C0*s^2*(1-s+o(s)); no exact constant-curvature parabola in s',flush=True)
if __name__=='__main__':main()
