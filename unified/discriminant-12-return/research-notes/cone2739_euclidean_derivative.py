"""Directed all-band derivative majorant with Euclidean envelope and parity.
Extends to log t<.1; independent of actual numerical dynamics.
"""
import numpy as np
from fractions import Fraction as F
from cone2737_euclidean_shell import shell_euclidean,up,ru,mul,add,sumup,sup_log
from cone2728_derivative_tail import field_mass,moments
def cap(t,J=256,tlo=None,n=8):
    if tlo is None:tlo=t
    s=ru(sup_log(t));H,inside,out,miss=shell_euclidean(J)
    M,Mw,L,Lw=field_mass(J);missw=ru(2*(M*Mw-L*Lw))
    BS=mul(s,add(mul(20.,miss),mul(2.5,missw)))
    BR=add(mul(4.,miss),mul(mul(4.,s),add(mul(12.,miss),mul(2.,missw))))
    j=np.arange(len(H),dtype=float);b,c=np.meshgrid(j,j,indexing='ij')
    kmax=(b+c)**2/4;kmean=(b*b+c*c)/4
    o2=3*kmax;g2=2+1.5*kmean;w2=1+kmax
    Rcoef=mul(mul(kmean,o2),.125)
    A=12+2*(b+c)/2;B=4+2*w2;G=3*w2 # exact dyadic
    C=add(2.,mul(1.25,up(np.sqrt(kmean))))
    SS=np.zeros_like(kmax);RR=np.minimum(4.,mul(Rcoef,ru(sup_log(t)**4)))
    for mm in moments(n):
        a,b0,c0,d,e,f,g,h,i=[mul(ru(v),ru(sup_log(t)**p)) for v,p in zip(mm,[1,3,3,5,5,2,6,7,4])]
        S=np.minimum.reduce([np.full_like(SS,mul(4.,a)),mul(o2,b0),mul(g2,c0),mul(mul(mul(o2,g2),d),.25)])
        S2=np.minimum.reduce([mul(mul(2.,C),a),mul(mul(mul(C,o2),b0),.5),mul(mul(2.,g2),f),mul(mul(mul(g2,o2),i),.5)])
        R=np.minimum.reduce([mul(mul(4.,A),a),mul(mul(A,Rcoef),e),mul(4.,add(add(mul(2.,a),mul(B,f)),mul(G,c0))),mul(Rcoef,add(add(mul(2.,e),mul(B,g)),mul(G,h)))])
        SS=add(SS,add(mul(4.,S),S2));RR=add(RR,R)
    m=mul(H[:,None],H[None,:])
    BS=add(BS,sumup(mul(m,SS)));BR=add(BR,sumup(mul(m,RR)))
    return mul(ru(F(3,2)/tlo**2),add(mul(6.,BS),mul(ru(F(49,20)),BR)))
if __name__=='__main__':
    for t in map(F,('1.06','1.065','1.07','1.075','1.08','1.085','1.09','1.10')):
        print('t',float(t),'new physical W_s dynamic error',float(cap(t)),flush=True)
