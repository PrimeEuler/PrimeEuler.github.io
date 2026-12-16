"""Exact local-polynomial continuum solid response for frozen K4.
No Fourier truncation. Inputs from v15.2539/v15.2543.
Run: python cone2671_local_solid.py
"""
from sympy.polys.rings import ring
from sympy.polys.domains import QQ
from math import factorial,comb
import mpmath as mp
import json
import numpy as np
from scipy.integrate import solve_ivp
R,x,y,z,s=ring('x,y,z,s',QQ)
xyz=(x,y,z)
def diff(p,i): return p.diff(xyz[i])
def lap(p): return sum((diff(diff(p,i),i) for i in range(3)),R.zero)
def curl(v): return [diff(v[(i+2)%3],(i+1)%3)-diff(v[(i+1)%3],(i+2)%3) for i in range(3)]
def stf(M):
    tr=sum((M[i][i] for i in range(3)),R.zero)/3
    return [[M[i][j]-(tr if i==j else R.zero) for j in range(3)] for i in range(3)]
def A(M):
    dv=[sum((diff(M[i][j],i) for i in range(3)),R.zero) for j in range(3)]
    D=stf([[diff(dv[j],i)+diff(dv[i],j) for j in range(3)] for i in range(3)])
    return [[-3*lap(M[i][j])+QQ(3,2)*D[i][j] for j in range(3)] for i in range(3)]
def evolve(p,odd=0):
    ans=R.zero;n=0
    while p:
        ans+=p*s**(2*n+odd)*QQ(3**n,factorial(2*n+odd))
        p=lap(p);n+=1
    return ans
def center(p):
    return {m[3]:v for m,v in p.items() if m[:3]==(0,0,0)}
def moments():
    chi=(1-x*x)**3*(1-y*y/4)**3*(1-z*z)**3
    E0=[diff(chi,1)/10,-diff(chi,0)/10,R.zero]
    E=[evolve(p) for p in E0]
    # B/sqrt(3), since its squared and mixed products carry exactly 3.
    B=[-evolve(p,1) for p in curl(E0)]
    assert not any(center(p) for p in E)
    assert not center(B[0]) and not center(B[1])
    M=stf([[-E[i]*E[j]-3*B[i]*B[j] for j in range(3)] for i in range(3)])
    out=[]
    while any(p for row in M for p in row):
        out.append([center(M[i][i]) for i in range(3)])
        M=A(M)
    return out,center(B[2])
def coeffs(mom,order):
    # V=e^s U, V''+(1+A)V=-18 e^-s S.
    # Integral beta factor yields (m+j)!/(m+j+2l+2)!.
    V=[[QQ.zero]*(order+1) for _ in range(3)]
    for l in range((order-2)//2+1):
        for p in range(min(l,len(mom)-1)+1):
            for i in range(3):
                for m,c in mom[p][i].items():
                    for j in range(order-m-2*l-1):
                        n=m+j+2*l+2
                        V[i][n]+= -18*(-1)**(l+j)*comb(l,p)*c*QQ(factorial(m+j),factorial(j)*factorial(n))
    return V
def ev(C,u):
    total=mp.mpf(0)
    for c in C[::-1]: total=total*u+mp.mpf(int(c.numerator))/int(c.denominator)
    return total
def check_ode(mom,u):
    # Independently integrate the closed hierarchy for A^p V at x=0.
    # Scale with u^(2p), and integrate in tau=s/u so no large couplings.
    n=len(mom);u=float(u)
    def rhs(t,Y):
        Y=Y.reshape(2,n,3)
        src=np.array([[sum(float(c)*(t*u)**m for m,c in d.items()) for d in row] for row in mom])
        src*=np.array([u**(2*p+2) for p in range(n)])[:,None]
        acc=-u*u*Y[0]-18*np.exp(-t*u)*src
        acc[:-1]-=Y[0,1:]
        return np.stack((Y[1],acc)).ravel()
    sol=solve_ivp(rhs,(0,1),np.zeros(6*n),method='DOP853',rtol=2.3e-14,atol=1e-19)
    assert sol.success
    return np.exp(-3*u)*sol.y[:,-1].reshape(2,n,3)[0,0]
def cauchy_bound(mom):
    # On |s|=1, bound e^s < 3 in modulus, cosh(sqrt(2)) < 3.
    # binom(p+r,p) <= 2^(p+r); (2p+2r+1)! >= (2p+1)!(2r)!.
    # Integral along a unit segment in the exact retarded formula.
    B=[162*sum((abs(c)*QQ(2**p,factorial(2*p+1)) for p,row in enumerate(mom) for c in row[i].values()),QQ.zero) for i in range(3)]
    return max(B)
def main():
    mom,b=moments()
    print('operator powers',len(mom),'center B/sqrt3',b,flush=True)
    V=coeffs(mom,40);V60=coeffs(mom,60)
    q=[-(a-b)/12 for a,b in zip(V[0],V[1])]
    print('Qz V coefficients through 10', [str(c) for c in q[:11]],flush=True)
    assert q[:4]==[QQ.zero]*4 and q[4]==QQ(27,320)
    mp.mp.dps=75
    bound=cauchy_bound(mom);print('Cauchy supremum bound',float(bound),flush=True)
    # Positivity on 0 < s <= 3/50: exact rational polynomial bound
    # plus Cauchy tail for q=(Vyy-Vxx)/12.
    r=QQ(3,50)
    err=sum((abs((V60[1][j]-V60[0][j])/12)*r**(j-4) for j in range(5,61)),QQ.zero)+bound/6*r**57/(1-r)
    lower=QQ(27,320)-err
    assert lower>QQ(2,25)-QQ(1,100)
    print('Qz*exp(3s)/s^4 lower bound on 0<s<=0.06',float(lower),flush=True)
    for t in ('1.005','1.01','1.02','1.04','1.06','1.1','1.2','1.4'):
        t=mp.mpf(t);u=mp.log(t);P=[t**-3*ev(v,u) for v in V60]
        qz=-(P[0]-P[1])/12
        Bz=mp.sqrt(3)*sum(mp.mpf(int(c.numerator))/int(c.denominator)*u**m for m,c in b.items())
        emf=3*Bz**2/t**4;T=[P[0]+emf,P[1]+emf,P[2]-2*emf]
        Q=[-(T[(i+1)%3]-T[(i+2)%3])/12 for i in range(3)]
        err=max(abs(P[i]-t**-3*ev(V[i],u)) for i in range(3))
        assert abs(sum(P))<mp.mpf('1e-65')
        ode=check_ode(mom,u);oderr=max(abs(float(P[i])-ode[i]) for i in range(3))
        tail=mp.mpf(int(bound.numerator))/int(bound.denominator)*u**61/(1-u)
        assert oderr<2e-13
        print(json.dumps(dict(t=float(t),solid=[float(p) for p in P],Qz=float(qz),total_Q=[float(q) for q in Q],normalized=float(qz/(t-1)**4),order40vs60=float(err),odeerr=float(oderr),series_tail=float(tail))),flush=True)
if __name__=='__main__': main()
