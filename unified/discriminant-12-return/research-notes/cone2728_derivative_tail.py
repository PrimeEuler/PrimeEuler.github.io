"""Exact shell derivative cap for the physical continuum dynamic correction.
Differentiation in log-time s, with weighted first-moment tail.
"""
from cone2713_pair_tail import coeffs,product,F,K,SCALE,FAC,upp
from cone2708_anchor_bounds import tail_p
from cone2714_shell_remainder import shell
from cone2723_piecewise_remainder import sup_log
from functools import lru_cache
from math import comb
@lru_cache(None)
def field_mass(J):
    data={}
    for a,m in [(1,0),(1,1),(2,0),(2,1)]:
        lo,hi,M=coeffs(a,m)
        Mw=F(sum(abs(j)*v for j,v in zip(range(-K,K+1),hi)),2*SCALE)+F(tail_p(3,a,K,m+1))
        L=F(sum(lo[K-J:K+J+1]),SCALE)
        Lw=F(sum(abs(j)*v for j,v in zip(range(-J,J+1),lo[K-J:K+J+1])),2*SCALE)
        data[a,m]=(M,Mw,L,Lw)
    M=Mw=L=Lw=F(0)
    for a in FAC:
        d=[data[i] for i in a]
        M+=product(v[0] for v in d)/10
        L+=product(v[2] for v in d)/10
        for k in range(3):
            Mw+=product(v[1] if i==k else v[0] for i,v in enumerate(d))/10
            Lw+=product(v[3] if i==k else v[2] for i,v in enumerate(d))/10
    return M,Mw,L,Lw
@lru_cache(None)
def moments(n):
    def m(a,b,k,l):return sum((-1)**j*comb(l,j)*(b**(k+j+1)-a**(k+j+1))/F(k+j+1) for j in range(l+1))
    return [[m(F(i,n),F(i+1,n),k,l) for k,l in [(0,0),(2,0),(0,2),(2,2),(4,0),(0,1),(4,1),(4,2),(2,1)]] for i in range(n)]
def cap(t,J=128,tlo=None,n=8):
    if tlo is None:tlo=t
    s=sup_log(t);pairs,den,miss=shell(J)
    M,Mw,L,Lw=field_mass(J);missw=2*(M*Mw-L*Lw)
    # missing pair k <= |p|+|k| <= l1 weight.
    BS=s*(20*miss+F(5,2)*missw)
    BR=4*miss+4*s*(12*miss+2*missw)
    MM=[[a*s,b*s**3,c*s**3,d*s**5,e*s**5,f*s*s,g*s**6,h*s**7,i*s**4] for a,b,c,d,e,f,g,h,i in moments(n)]
    for b,p in enumerate(pairs):
        if not p:continue
        k=F(b,2);k2=k*k;o2=3*k2;g2=2+F(3,2)*k2;w2=1+k2
        S=F(0);R=min(4,o2**2*s**4/24)
        C=2+F(5,4)*k;A=12+2*k;B=4+2*w2;G=3*w2
        for a,b0,c,d,e,f,g,h,i in MM:
            S+=4*min(4*a,o2*b0,g2*c,o2*g2*d/4)
            S+=min(2*C*a,C*o2*b0/2,2*g2*f,g2*o2*i/2)
            R+=min(4*A*a,A*o2**2*e/24,4*(2*a+B*f+G*c),o2**2*(2*e+B*g+G*h)/24)
        BS+=F(p,den)*S;BR+=F(p,den)*R
    return F(3,2)/tlo**2*(6*BS+F(49,20)*BR)
if __name__=='__main__':
    M,Mw,L,Lw=field_mass(128)
    print('joint envelope total mass and weighted mass cap',upp(M),upp(Mw),flush=True)
    print('omitted pair weighted mass cap J128',upp(2*(M*Mw-L*Lw)),flush=True)
    for t in map(F,('1.01','1.02','1.03','1.04','1.05','1.06')):
        print('t',float(t),'derivative physical W delta cap',upp(cap(t)),flush=True)
