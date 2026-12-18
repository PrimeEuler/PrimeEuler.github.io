"""Directed extended-time point values; new r=.1 local radius and reference tail."""
import json
from fractions import Fraction as F
import numpy as np
from mpmath import iv
from cone2715_local_interval import data,I as ivrat,eval_poly
from cone2716_reference_interval import ref,init,I,fromiv,pack,upper,lower
from cone2722_continuous_weyl import TBox,normbox
from cone2717_refined_reference_tail import pt,sharp
from cone2737_euclidean_shell import cap,sup_log,ru,up,add
def local_slab(T,D,r=F(1,10)):
    C,caps,b=D;s=iv.log(T)
    assert s.b<=ivrat(r).a and s.a>=0
    e0=r**61/(1-r);ed=r**60*(61-60*r)/(1-r)**2
    def rem(B,e):
        x=ivrat(F(int(B.numerator),int(B.denominator))*e)
        return iv.mpf([-x.b,x.b])
    V=[[eval_poly(c,s)+rem(B,e0) for c in group] for group,B in zip(C,caps)]
    Vd=[eval_poly([c[j]*j for j in range(1,len(c))],s)+rem(caps[0],ed) for c in C[0]]
    bz=sum(ivrat(c)*s**m for m,c in b.items())
    S=[bz**2,bz**2,-2*bz**2]
    Wl=[ivrat(F(3,2))/T**2*(-3*si/T**2+(-vd/3+vl-2*va/3)/T) for si,vd,vl,va in zip(S,Vd,V[1],V[2])]
    Vs=[eval_poly(c[2:],s)+rem(caps[0],r**59/(1-r)) for c in C[0]]
    zs=sum(ivrat(c)*s**(m-1) for m,c in b.items())
    Ss=[zs**2,zs**2,-2*zs**2]
    Q=[v/T**3+9*si/T**4 for v,si in zip(Vs,Ss)]
    return Wl,iv.sqrt(sum(v**2 for v in Q)),s,Q
def ref_tail(J,t):
    # G2711 bound ||R|| <= (3+14s)|r0|+111s||S0||.
    s=sup_log(t)
    A=pt([(1,'F'),(2,'D'),(1,'F')],J)/100
    B=pt([(1,'D'),(2,'F'),(1,'F')],J)/100
    C=pt([(1,'qF'),(2,'qF'),(1,'F')],J)/400
    return F(3,2)*(((3+14*s)/2+222*s)*(A+B)+222*s*C)
def cert(t,J,fs,D,Jshell=256):
    Wl,Q,s,_=local_slab(TBox(t,t).numerator,D)
    W=ref(J,t,fs)+pack([fromiv(x) for x in Wl]);lo,hi=normbox(W)
    e0=ru(ref_tail(J,t));e1=cap(t,Jshell);e=add(e0,e1)
    a=max(0.,lower(lo-e));b=upper(hi+e);p=fromiv(Q*s**2)
    out=dict(t=float(t),J=J,Jshell=Jshell,anchor_norm=[lo,hi],reference_tail=float(e0),dynamic_tail=float(e1),Wnorm=[a,b],Pnorm=[float(p.l),float(p.h)])
    if a>0:
        v=p/(2*I(a,b));out.update(D=[float(v.l),float(v.h)])
    return out
if __name__=='__main__':
    D=data()
    for J,ts in [(96,('1.06','1.07','1.075','1.08','1.085','1.09','1.10'))]:
        fs=init(J)
        for t in map(F,ts):
            print(json.dumps(cert(t,J,fs,D)),flush=True)
