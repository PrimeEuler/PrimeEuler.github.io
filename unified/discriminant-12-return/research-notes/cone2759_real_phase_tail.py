"""Real-phase STF dyad improvement to all-band value and derivative bounds.
Frozen E modes purely imaginary, B modes purely real; derivatives preserve phase.
For each real pair, ||STF(sym ab^T)|| <= sqrt(2/3)||a||||b||.
Extra sqrt(2/3) in q^T STF contraction yields exact factor 2/3 in
the quartic density bound, but the crude density cap 4 is unchanged.
"""
import numpy as np
from fractions import Fraction as F
from cone2737_euclidean_shell import shell_euclidean,up,ru,mul,add,sumup,sup_log
from cone2728_derivative_tail import field_mass,moments
eta=ru(F(817,1000))
assert F(817,1000)**2>F(2,3)
def value_cap(t,J=256,n=8,tlo=None,return_parts=False):
    if tlo is None:tlo=t
    s=ru(sup_log(t));H,inside,out,missing=shell_euclidean(J)
    j=np.arange(len(H),dtype=np.float64)
    b,c=np.meshgrid(j,j,indexing='ij')
    kmax=(b+c)**2/4;kmean=(b*b+c*c)/4 # exact dyadic
    o2=3*kmax;g2=2+1.5*kmean;w2=1+kmax;Rcoef=mul(mul(mul(kmean,o2),.125),ru(F(2,3)))
    # Upper polynomial integrals on normalized segments, exact moments then convert.
    SS=np.zeros_like(kmax);RR=SS.copy()
    for m in moments(n):
        a,b0,c0,d,e,f,g,h=[mul(ru(v),ru(sup_log(t)**p)) for v,p in zip(m,[1,3,3,5,5,2,6,7])]
        S=np.minimum.reduce([np.full_like(SS,mul(4.,a)),mul(o2,b0),mul(g2,c0),mul(mul(mul(o2,g2),d),.25)])
        R=np.minimum.reduce([np.full_like(RR,mul(12.,a)),mul(mul(3.,Rcoef),e),mul(4.,add(add(a,f),mul(w2,c0))),mul(Rcoef,add(add(e,g),mul(w2,h)))])
        SS=add(SS,S);RR=add(RR,R)
    m=mul(H[:,None],H[None,:])
    BS=add(sumup(mul(m,SS)),mul(mul(4.,s),missing))
    BR=add(sumup(mul(m,RR)),mul(mul(12.,s),missing))
    W=mul(ru(F(3,2)/tlo**2),add(mul(mul(6.,eta),BS),mul(ru(F(49,20)),BR)))
    return (W,inside,out,missing,BS,BR) if return_parts else W
def derivative_cap(t,J=256,tlo=None,n=8):
    if tlo is None:tlo=t
    s=ru(sup_log(t));H,inside,out,miss=shell_euclidean(J)
    M,Mw,L,Lw=field_mass(J);missw=ru(2*(M*Mw-L*Lw))
    BS=mul(s,add(mul(20.,miss),mul(2.5,missw)))
    BR=add(mul(4.,miss),mul(mul(4.,s),add(mul(12.,miss),mul(2.,missw))))
    j=np.arange(len(H),dtype=float);b,c=np.meshgrid(j,j,indexing='ij')
    kmax=(b+c)**2/4;kmean=(b*b+c*c)/4
    o2=3*kmax;g2=2+1.5*kmean;w2=1+kmax
    Rcoef=mul(mul(mul(kmean,o2),.125),ru(F(2,3)))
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
    return mul(ru(F(3,2)/tlo**2),add(mul(mul(6.,eta),BS),mul(ru(F(49,20)),BR)))

if __name__=='__main__':
    from cone2737_euclidean_shell import cap as oldval
    from cone2739_euclidean_derivative import cap as oldder
    for t in map(F,('1.06','1.075','1.08','1.085','1.10')):
        v=value_cap(t);d=derivative_cap(t)
        print('t',float(t),'old/new value',float(oldval(t)),float(v),'old/new derivative',float(oldder(t)),float(d),flush=True)
    # Independent exact rational STF dyads and q contraction inequalities.
    import sympy as S
    from random import Random
    rng=Random(2759)
    for _ in range(100):
        a,b,q=[S.Matrix([rng.randint(-5,5) for j in range(3)]) for i in range(3)]
        M=(a*b.T+b*a.T)/2-S.eye(3)*a.dot(b)/3
        assert S.trace(M*M)==a.dot(a)*b.dot(b)/2+a.dot(b)**2/6
        assert S.trace(M*M)<=S.Rational(2,3)*a.dot(a)*b.dot(b)
        assert q.dot(M*q)**2<=S.Rational(2,3)*q.dot(q)**2*S.trace(M*M)
    print('100 exact STF dyad and q-contraction controls PASS')
