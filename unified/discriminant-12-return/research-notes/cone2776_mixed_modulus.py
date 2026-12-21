"""Rational absolute curvature envelopes; improved odd centered mixed bound.
Inherited positive separable a_j, source Green bounds, no dynamic FFT.
"""
from cone2770_screen_modulus import moments
from cone2713_pair_tail import coeffs,K,SCALE,F,FAC,product,upp
from cone2708_anchor_bounds import tail_p
from functools import lru_cache
@lru_cache(None)
def axis(a,m,w,r):
    _,hi,_=coeffs(a,m)
    assert w in (0,1)
    if r==0:return F(0)
    # |q|^w min(1, r |q|); tail analytic integration on real axis.
    val=sum(F(v,SCALE)*F(abs(j),2)**w*min(F(1),r*abs(j)/2) for j,v in zip(range(-K,K+1),hi))
    C=F(tail_p(3,a,K,m))*(3-m)*K**(3-m)/2
    power=4-m-w
    X=2/r
    if X<=K:
        integral=F(K)**(1-power)/(power-1)
    elif power==2:
        z=F(X,K);n=0
        while 2**n<z:n+=1
        integral=r*n/2+1/X # ln(X/K) <= ceil(log2(X/K))
    else:
        integral=r/2*(F(K)**(2-power)-X**(2-power))/(power-2)+X**(1-power)/(power-1)
    return val+2*C*integral/2**w
@lru_cache(None)
def pair_moments():
    M=Mw=M15=F(0)
    for a in FAC:
        z=[moments(*i) for i in a]
        M+=product(v[0] for v in z)/10
        for i in range(3):
            Mw+=product(v[1] if i==j else v[0] for j,v in enumerate(z))/10
            M15+=2*product(v[2] if i==j else v[0] for j,v in enumerate(z))/10
    return M,Mw,M15
def center(r):
    M,Mw,_=pair_moments()
    D=Dw=F(0)
    for a in FAC:
        z=[moments(*i) for i in a]
        for i in range(3):
            d=axis(*a[i],0,r)
            D+=product(d if j==i else v[0] for j,v in enumerate(z))/10
            for k in range(3):
                if k==i:
                    Dw+=product(axis(*a[i],1,r) if j==i else v[0] for j,v in enumerate(z))/10
                else:
                    Dw+=product(d if j==i else v[1] if j==k else v[0] for j,v in enumerate(z))/10
    # q_out<=w_p+w_k, min(1, r w_out)<=defect(p)+defect(k)
    return 2*(42*M*D+F(9,5)*(M*Dw+Mw*D))
if __name__=='__main__':
    M,Mw,M15=pair_moments();C0=M*M;C1=2*M*Mw;C15=3*M*M15
    # mean/subtract background caps: conservative trace E, H nonzero plus mean
    Etr=F(9,2)*C0;Etrs=9*(C1+2*C0)
    Htr=42*C0+9*C0/2 # mean u_s <=1.5r0 on t>=1 in s<=.1
    Htrs=420*C0+10*C1+23*C0 # coarse mean derivative
    MM=42*C0+F(9,5)*C1
    print('trE, trE_s, delta trH, delta trH_s, mixed M norm upper',*[upp(v) for v in (Etr,Etrs,Htr,Htrs,MM)],flush=True)
    for r in map(F,('0.002','0.001','0.0001','0.00001','0.000001','0.0000001','0.00000001')):
        print('x_inf radius',float(r),'mixed center difference',upp(center(r)),flush=True)
