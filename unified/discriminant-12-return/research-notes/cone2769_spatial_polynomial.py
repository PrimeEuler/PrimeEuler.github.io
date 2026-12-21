"""Exact causal-local polynomial norm and center-displacement caps.
Radius R=1/20 comoving, s<=1/10; no metric/geodesic solve.
"""
import cone2671_local_solid as p
from fractions import Fraction as F
from math import factorial
R=F(1,20);s=F(1,10)
# For each matrix polynomial, sum over all components and monomials.
# split 0: full sup; 2: center-difference coefficient / |x|_infty^2.
def weights(M,shift=0):
    out={}
    for row in M:
        for pol in row:
            for k,c in pol.items():
                d=sum(k[:3]);m=k[3]
                assert d%2==0
                if d<shift:continue
                out[m]=out.get(m,F(0))+abs(F(int(c.numerator),int(c.denominator)))*R**(d-shift)
    return out
def add(A,B):return {m:A.get(m,0)+B.get(m,0) for m in A.keys()|B.keys()}
def value(A,dt=0):
    return sum(c*F(factorial(m),factorial(m-dt))*s**(m-dt) for m,c in A.items() if m>=dt)
def lap(M):return [[-p.lap(x) for x in row] for row in M]
def ret(A,k,dt=0):
    # V=-18 integral exp(-u) sin(sqrt(1+A)(s-u))/sqrt(1+A) S du.
    # binom(k+r,k) <= 2^(k+r); factorial split => cosh(sqrt2 s)< 2
    # (use bound 1011/1000: cosh(sqrt2/10)<1.011, geometric Taylor tail)
    from fractions import Fraction as F
    c=F(1011,1000)
    assert 1+F(1,100)/(1-F(1,600))<c
    d=2*k+1-dt
    return 18*c*2**k*sum(v*F(factorial(m),factorial(m+d+1))*s**(m+d+1) for m,v in A.items())
def calc():
    x,y,z=p.x,p.y,p.z
    chi=(1-x*x)**3*(1-y*y/4)**3*(1-z*z)**3
    E0=[p.diff(chi,1)/10,-p.diff(chi,0)/10,p.R.zero]
    E=[p.evolve(q) for q in E0];B=[-p.evolve(q,1) for q in p.curl(E0)]
    S=p.stf([[-E[i]*E[j]-3*B[i]*B[j] for j in range(3)] for i in range(3)])
    results=[]
    for sh in (0,2):
        # V, V_s, L V, A V, (L V)_s, (A V)_s
        v=vs=lv=av=lvs=avs=F(0)
        M=S;k=0
        while any(pol for row in M for pol in row):
            N=p.A(M);L=lap(M)
            ww=weights(M,sh);wl=weights(L,sh);wa=weights(N,sh)
            v+=ret(ww,k);vs+=ret(ww,k,1)
            lv+=ret(wl,k);lvs+=ret(wl,k,1)
            av+=ret(wa,k);avs+=ret(wa,k,1)
            M=N;k+=1
        sw=weights(S,sh);S0=value(sw);Ss=value(sw,1)
        vss=v+av+18*S0
        W=F(3,2)*(3*S0+vs/3+lv+F(2,3)*av)
        P=v+9*S0
        W_s=F(3,2)*(3*(Ss+4*S0)+(vss+3*vs)/3+lvs+3*lv+F(2,3)*(avs+3*av))
        P_s=vs+3*v+9*(Ss+4*S0)
        results.append((W,P,W_s,P_s))
        print('shift',sh,'A powers',k,'Wloc,P,Wloc_s,P_s caps',*[float(q) for q in results[-1]],flush=True)
    return results
if __name__=='__main__':calc()
