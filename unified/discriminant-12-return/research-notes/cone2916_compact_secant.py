"""Compact, diagonal-regular four-plane secant matrix and numerical margin survey."""
import numpy as np
import sympy as sp
from cone2854_inverse_map import high
from scipy.optimize import minimize
from itertools import product
# k±=c m±s d, p±=c d∓s m, q=m×d, using s²=1-c².
# Each static row is a polynomial in k,E; even/odd-in-s coefficients give C0,C1.
def build_symbolic():
    m=sp.Matrix(sp.symbols('mx my mz'));d=sp.Matrix(sp.symbols('dx dy dz'));q=sp.Matrix(sp.symbols('qx qy qz'))
    c,z=sp.symbols('c z')
    k=c*m+z*d;p=c*d-z*m
    Ep=p*p.T-q*q.T;Ec=p*q.T+q*p.T
    h=sp.sqrt(2)/2
    rolls=[sp.eye(3)[:,[i,(i+1)%3,(i+2)%3]] for i in range(3)]+[sp.Matrix([[1,0,0],[0,h,-h],[0,h,h]])]
    cols=[]
    for E in [Ep,Ec]:
        cs=[[],[]]
        for idx,R in enumerate(rolls):
            rows=high(R.T*k,R.T*E*R)
            if idx==3:rows[0]*=sp.sqrt(2)
            for r in rows:
                pz=sp.Poly(sp.expand(r),z)
                for j in [0,1]:
                    e=sp.expand(sum(co*(1-c*c)**(i[0]//2) for i,co in pz.terms() if i[0]%2==j))
                    assert not e.has(sp.sqrt(2));cs[j].append(e)
                assert sp.expand(r-sum(co*z**i[0] for i,co in pz.terms()))==0
        cols.append(cs)
    C=sp.Matrix.hstack(sp.Matrix(cols[0][0]),sp.Matrix(cols[1][0]),sp.Matrix(cols[0][1]),sp.Matrix(cols[1][1]))
    return (*m,*d,*q,c),C
def frame(chart,xyz):
    Q=np.insert(np.asarray(xyz),chart,1.0);w,x,y,z=Q;D=Q@Q
    U=np.array([[w*w+x*x-y*y-z*z,2*(x*y-w*z),2*(x*z+w*y)],[2*(x*y+w*z),w*w-x*x+y*y-z*z,2*(y*z-w*x)],[2*(x*z-w*y),2*(y*z+w*x),w*w-x*x-y*y+z*z]])/D
    return U
def evalC(fun,j,P):
    F=frame(j,P[:3])
    return np.asarray(fun(*F.T.ravel(),P[3]),float)
if __name__=='__main__':
    args,C=build_symbolic()
    fun=sp.lambdify(args,C,'numpy',cse=True)
    rng=np.random.default_rng(2916)
    print('C0=(S+ + S-)/2, C1=(S+ - S-)/(2 sin(alpha)); entries polynomial in frame and c=cos(alpha)')
    test=0.
    for j in [0,2]:
      for _ in range(100):
        P=np.r_[rng.uniform(-1,1,3),rng.uniform(0,1)]
        m,d,q=frame(j,P[:3]).T;c=P[3];s=np.sqrt(1-c*c)
        k=[c*m+s*d,c*m-s*d];p=[c*d-s*m,c*d+s*m]
        def raw(k,p,q):
            E=[np.outer(p,p)-np.outer(q,q),np.outer(p,q)+np.outer(q,p)]
            R=[np.roll(np.eye(3),i,axis=0) for i in range(3)]+[np.array([[1,0,0],[0,2**-.5,-2**-.5],[0,2**-.5,2**-.5]])]
            M=np.array([[float(v)*(np.sqrt(2) if i==3 and j==0 else 1) for i,r in enumerate(R) for j,v in enumerate(high(r.T@k,r.T@e@r))] for e in E]).T
            return M
        A,B=[raw(k[i],p[i],q) for i in range(2)]
        X=np.column_stack(((A+B)/2,(A-B)/(2*s)))
        test=max(test,np.max(abs(evalC(fun,j,P)-X)))
    print('200 direct secant crosschecks max abs discrepancy',test)
    for j in [0,2]:
      def f(P):return np.linalg.svd(evalC(fun,j,P),compute_uv=False)[-1]
      samples=[(f(P),P) for P in np.column_stack((rng.uniform(-1,1,(4000,3)),rng.uniform(0,1,4000)))]
      samples.sort(key=lambda kv:kv[0]);best=samples[0]
      for _,P in samples[:40]:
        q=minimize(f,P,bounds=[(-1,1)]*3+[(0,1)],method='Nelder-Mead',options={'maxiter':1200,'xatol':1e-10,'fatol':1e-11})
        if q.fun<best[0]:best=(q.fun,q.x)
      print('chart',j,'sample min',samples[0][0],'optimized min',best[0],'at',best[1])
    print('Numerical minima are upper bounds on putative global infimum, not certificates.')
