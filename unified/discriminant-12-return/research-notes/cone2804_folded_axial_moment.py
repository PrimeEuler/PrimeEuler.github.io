"""Jensen axial-frequency refinement of one-large-coordinate folded bound."""
from fractions import Fraction as F
from functools import lru_cache
from itertools import product as cart
from cone2713_pair_tail import FAC,K,product
from cone2770_screen_modulus import moments
from cone2803_axis_folded_tail import coeffdata,tail,band,rnd,env,inner,folded
from cone2790_axial_optics import axial
TH=F(1,32); Kgood=F('.518');Qgood=(1+TH)/2
assert Kgood*Kgood>=Qgood*Qgood+2*TH*TH
@lru_cache(None)
def bins(J=128):
    B=J;out=[]
    while B<2**40:
        D=min(K,(17*B+15)//16) if B<K else (17*B+15)//16
        good=[F(0)]*3;weighted=[[F(0)]*3 for i in range(3)];bad=F(0)
        for a,b in cart(FAC,repeat=2):
            ps=a+b;M=[coeffdata(*p)[1] for p in ps]
            T=[min(M[i],tail(*p,B//32)) for i,p in enumerate(ps)]
            Q=[moments(*p)[1]/M[i] for i,p in enumerate(ps)]
            for i,p in enumerate(ps):
                mass=band(*p,B,D)*product(M[j] for j in range(6) if j!=i)/100
                good[i%3]+=mass
                for j in range(3):
                    weighted[i%3][j]+=mass*sum(F(D,2) if l==i else Q[l] for l in (j,j+3))
                bad+=mass*min(F(1),sum(T[j]/M[j] for j in range(6) if j!=i))
        out.append((D,tuple(map(rnd,good)),tuple(tuple(map(rnd,x)) for x in weighted),rnd(bad)))
        B=D
    ultimate=F(0)
    for a,b in cart(FAC,repeat=2):
        ps=a+b;M=[coeffdata(*p)[1] for p in ps]
        for i,p in enumerate(ps):
            _,_,e,C=coeffdata(*p)
            z=C*(F('8.3')*F(1,e*B**e)+F('1.56')*F('1.733')*F(1,(e-1)*B**(e-1)))
            ultimate+=z*product(M[j] for j in range(6) if j!=i)/100
    return out,rnd(ultimate)
@lru_cache(None)
def refined(H):
    bb,last=bins();g=[F(0)]*3;bad=F(0)
    for j,good,Q,other in bb:
        for l in range(3):
            if not good[l]:continue
            for i in range(3):
                q=min(Qgood*j if i==l else TH*j,Q[l][i]/good[l])
                g[i]+=good[l]*env(Kgood*j,q,H)
        bad+=other*env(F('1.733')*j,F(j),H)
    base=inner(H)
    return tuple(rnd(x+bad+base+last) for x in g),tuple(map(rnd,g)),rnd(bad),rnd(base),last
@lru_cache(None)
def best(H):
    a=refined(H)[0];b=folded(H)[0]
    return tuple(min(x,y,axial(F('.325')*H,i)/(1-H)) for i,(x,y) in enumerate(zip(a,b)))
def controls():
    # Perspective of increasing concave min(1,r q), which is monotone in mass, moment.
    from random import Random
    rng=Random(2804)
    for _ in range(100):
        a,b,p,q,r=[F(rng.randint(1,99),10) for j in range(5)]
        M=a+b;Q=a*p+b*q;val=a*min(1,r*p)+b*min(1,r*q)
        assert val<=min(M,r*Q)<=min(M+1,r*(Q+2))
    print('100 exact concavity/perspective controls PASS',flush=True)
if __name__=='__main__':
    controls()
    for H in map(F,('1e-8','1e-7','1e-6','3e-6','1e-5','3e-5','1e-4')):
        v,g,b,i,l=refined(H)
        print('H',float(H),'refined',*[float(x) for x in v],'good',*[float(x) for x in g],'bad',float(b),'inner',float(i),'selected',*[float(x) for x in best(H)],flush=True)
