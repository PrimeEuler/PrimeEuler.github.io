"""Directed derivative of finite conserved-reference Weyl sum in log-time s.
Use combined scalar/vector screen multipliers, and exact ODE for U_ss.
For slab enclosure use midpoint value plus mean-value interval.
"""
import numpy as np
from fractions import Fraction as F
from mpmath import iv
from cone2716_reference_interval import I,pack,trigs,rationalI,fromiv,ref,init
from cone2722_continuous_weyl import TBox
def derivative(J,T,fs):
    F1,D1,F2,D2=fs;s,tables=trigs(J,T)
    ti=rationalI(T.denominator,T.numerator);t2=ti*ti
    y,z=np.meshgrid(np.arange(J+1)/2,np.arange(J+1)/2,indexing='ij')
    gyfz=F2[:,None]*F1[None,:];dyfz=D2[:,None]*F1[None,:]
    out=I(np.zeros(3));third=rationalI(1,3);c01=rationalI(1,100);c0025=rationalI(1,400)
    for i in range(J+1):
        x=np.full_like(y,i/2);q=np.array([x,y,z]);L=(q*q).sum(axis=0);Ls=np.where(L>0,L,1.)
        n2=I(q*q)/Ls;sn=n2-third;H=I(q*q)-I(L)*third
        j2=(4*L).astype(int)
        ex=c01*F1[i]*dyfz;ey=c01*D1[i]*gyfz;r0=(ex+ey)/2
        Sd=pack([2*third*r0-ex,2*third*r0-ey,2*third*r0])
        xy=-c0025*x*y*F1[i]*gyfz
        Sq=Sd*q+pack([xy*y,xy*x,I(np.zeros_like(y))])
        nn=(Sq*q).sum(axis=0)/Ls;Sc=3*nn/2
        Ssc=Sc*sn;Sv=2*(Sq*q/Ls-n2*nn)
        a=3*nn;co,si,_=[v[j2] for v in tables[0]]
        r=r0*co-a*(1-co);Jv=3*s*Sq+q*((r0+a)*si-a*s)
        qJ=(Jv*q).sum(axis=0);rs=-qJ;Js=3*Sq+q*r
        def u(c,k):
            co,si,w2=[v[j2] for v in tables[k]]
            g=-18/(2+c*I(L))
            return g*(t2-ti*(co-si)),g*(-2*t2+ti*(2*co+(w2-1)*si))
        ul,uld=u(1,1);uv,uvd=u(rationalI(3,2),2)
        Uq=2*third*L*Sc*ul;Udq=2*third*L*Sc*uld
        # derivative of physical factor e^-2s included in each screen
        X1=H*(3*t2*(rs-4*r)-(Udq-2*Uq)/2)/(1+L)
        Cs=-4*uld-(2+L)*ul-18*t2
        Cv=-4*uvd-(2+rationalI(3,2)*L)*uv-18*t2
        X2=(third*L/(1+L))*Ssc*Cs+(I(L)/(4+3*L))*Sv*Cv
        Jc=Js-4*Jv;qJc=(Jc*q).sum(axis=0)
        X3=t2*(3*sn*qJc/(1+L)+12*(Jc*q-n2*qJc)/(4+3*L))
        X=X1+X2+X3
        out=out+(X-third*X.sum(axis=0)).sum(axis=(1,2))
    return rationalI(3,2)*t2*out
if __name__=='__main__':
    J=47;fs=init(J)
    for t in map(F,('1.02','1.04','1.06')):
        V=derivative(J,TBox(t,t),fs)
        # numerical centered derivative in s of independently assembled G2716 reference.
        d=F(1,1000000);A=ref(J,t-d,fs);B=ref(J,t+d,fs)
        fd=(B.l+B.h-A.l-A.h)*float(t)/(4*float(d))
        print('t',float(t),'derivative',V.l.tolist(),V.h.tolist(),'finite difference',fd.tolist(),'max gap',float(np.max(abs(fd-(V.l+V.h)/2))),flush=True)
    for a,b in [(F(1),F(201,200)),(F(207,200),F(26,25)),(F(211,200),F(53,50))]:
        V=derivative(J,TBox(a,b),fs)
        print('slab',float(a),float(b),'ref derivative box',V.l.tolist(),V.h.tolist(),flush=True)
