"""Linear curvature counterexample + two-length Jacobi reduction controls."""
import sympy as S
from itertools import product
import numpy as np
from scipy.integrate import solve_ivp
a,xx,yy,zz,tt,L=S.symbols('a x y z t L',real=True)
x=(tt,xx,yy,zz);g=S.zeros(4);g[0,2]=g[2,0]=a*xx**2*zz
N=range(4)
def J(i,j,k,l):return S.diff(g[i,j],x[k],x[l])
def R(i,j,k,l):return (J(j,k,i,l)+J(i,l,j,k)-J(j,l,i,k)-J(i,k,j,l))/2
for sign in (-1,1):
    k=[1,sign,0,0]
    T=S.Matrix(2,2,lambda i,j:sum(k[b]*k[d]*R(i+2,b,j+2,d) for b,d in product(N,repeat=2)))
    T=T.subs({xx:sign*L,yy:0,zz:0})
    assert T==S.Matrix([[0,a*L],[a*L,0]])
print('inversion-symmetric static shift g_0y=a x^2 z: both opposite-ray optical matrices = a lambda [[0,1],[1,0]]; exact linearized control PASS')
v=S.symbols('v',nonnegative=True)
assert S.integrate((L-v)*v*v,(v,0,L))==L**4/12
rng=np.random.default_rng(2773)
for i in range(12):
    K0=rng.normal(size=(2,2));K0=(K0+K0.T)/2
    K1=rng.normal(size=(2,2));K1=(K1+K1.T)/2
    K2=rng.normal(size=(2,2));K2=(K2+K2.T)/2
    for opt in (False,True):
        def estimate(l):
            I=np.eye(2);z0=np.stack((0*I,I) if opt else (I,0*I)).ravel()
            def rhs(t,z):
                Y,V=z.reshape(2,2,2);return np.stack((V,-(K0+t*K1+t*t*K2)@Y)).ravel()
            J=solve_ivp(rhs,(0,l),z0,rtol=2.3e-14,atol=1e-15).y[:4,-1].reshape(2,2)
            return 6*(l*I-J)/l**3 if opt else 2*(I-J)/l**2
        for l in (.2,.1,.05):
            M=np.linalg.norm(K0,2)+l*np.linalg.norm(K1,2)+l*l*np.linalg.norm(K2,2)
            om=2*l*np.linalg.norm(K2,2)
            raw=estimate(l);rich=2*estimate(l/2)-raw
            b=(1 if opt else 2/3)*l*om+1.5*M*M*l*l*np.cosh(np.sqrt(M)*l)/(20 if opt else 12)
            assert np.linalg.norm(rich-K0,2)<=b+1e-10
print('72 two-length Richardson Jacobi error bound numerical controls PASS')
print('optical linearized counterexample has raw estimator a L/2; two-length combination removes it')
