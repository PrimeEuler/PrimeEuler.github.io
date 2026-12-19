"""Directed polynomial trigonometric tables, avoiding individual mp-interval trig loops."""
import numpy as np
from fractions import Fraction as F
from math import factorial
from mpmath import iv
from cone2716_reference_interval import I,fromiv,rationalI,lower,upper,trigs as oldtrigs
from cone2722_continuous_weyl import TBox
def sym(x):return I(-x,x)
def polyval(v,odd):
    a=rationalI((-1)**10,factorial(20+odd))
    for k in range(9,-1,-1):
        a=a*v+rationalI((-1)**k,factorial(2*k+odd))
    return a
def trigs(J,t):
    si=fromiv(iv.log(iv.mpf(t.numerator)/t.denominator))
    m=(float(si.l)+float(si.h))/2
    h=m/16
    d=si-I(m);dr=max(abs(float(d.l)),abs(float(d.h)))
    dr2=I(dr)*I(dr)
    L=np.arange(3*J*J+1,dtype=float)/4
    out=[]
    for c in (0,1,1.5):
        w2=I(L if c==0 else 1+c*L)
        v=w2*I(h)*I(h)
        assert np.max(v.h)<=1 and abs(h)<=1
        # alternating series after k=10: <=1/22!, |h|/23!; both < 1e-20.
        C=polyval(v,0)+sym(1e-20)
        G=I(h)*polyval(v,1)+sym(1e-20)
        for _ in range(4):
            C,G=2*C*C-1,2*C*G
        # Taylor interval from exact floating m to any s in the interval.
        # |cos''|<=w² and |(sin(ws)/w)''|<=w, w=0 handled continuously.
        ec=(w2*dr2/2).h
        eg=(I(upper(np.sqrt(w2.h)))*dr2/2).h
        CC=C-w2*G*d+sym(ec)
        GG=G+C*d+sym(eg)
        out.append((CC,GG,w2))
    return si,out
def main():
    # Check every valid mode in multiple point/slab tables against old iv.
    # Both are enclosures, hence overlap; direct old interval not assumed subset.
    J=18;j=np.arange(J+1);idx=np.unique(j[:,None,None]**2+j[None,:,None]**2+j[None,None,:]**2)
    count=0;maxpw=0
    for a,b in [('1','1'),('1.071','1.071'),('1.09','1.09'),('1.072','1.07325'),('1.08','1.08125'),('1.098','1.1')]:
        T=TBox(F(a),F(b));_,A=trigs(J,T);_,B=oldtrigs(J,T)
        for x,y in zip(A,B):
            for i in range(3):
                u,v=x[i],y[i];assert np.all(u.l[idx]<=v.h[idx]) and np.all(v.l[idx]<=u.h[idx])
                count+=len(idx)
                if a==b:maxpw=max(maxpw,float(np.max(u.h[idx]-u.l[idx])))
    print('overlap controls',count,'max fast point interval width',maxpw)
    # Direct independent end-to-end point and slab overlap J18.
    import cone2716_reference_interval as R
    import cone2724_reference_derivative as D
    fs=R.init(J);T=TBox(F('1.077'),F('1.07825'))
    X=R.ref(J,T,fs);Y=D.derivative(J,T,fs)
    R.trigs=trigs;D.trigs=trigs
    xx=R.ref(J,T,fs);yy=D.derivative(J,T,fs)
    for x,y in ((X,xx),(Y,yy)):
        assert np.all(x.l<=y.h) and np.all(y.l<=x.h)
    print('end-to-end reference and derivative slab overlap PASS')
if __name__=='__main__':main()
