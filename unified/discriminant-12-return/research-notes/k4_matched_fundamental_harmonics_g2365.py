import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import minimize_scalar,brentq
from math import pi,sqrt
# Fundamental matched, phase origin at positive stiffness maximum.
def f(phi,M):
    k=np.arange(1,M+1,2)
    return np.sum((-1.)**((k-1)//2)*np.cos(k*phi)/k)
def seg(k,t):
    w=sqrt(k);return np.array([[np.cos(w*t),np.sin(w*t)/w],[-w*np.sin(w*t),np.cos(w*t)]])
def discr(O,b,M,tol=2e-10):
    period=2*pi/O
    if M==0:
        # exact square with same fundamental: amplitude pi/4
        return np.trace(seg(1-b*pi/4,period/2)@seg(1+b*pi/4,period/2))/2
    k=np.arange(1,M+1,2); a=(-1.)**((k-1)//2)/k
    def rhs(phi,y):
        return (np.array([[0,1],[-(1+b*np.dot(a,np.cos(k*phi))),0]])@y.reshape(2,2)).ravel()/O
    mat=solve_ivp(rhs,[0,2*pi],np.eye(2).ravel(),rtol=tol,atol=tol*.01,method='DOP853',max_step=2*pi/max(80,8*M)).y[:,-1].reshape(2,2)
    assert abs(np.linalg.det(mat)-1)<1e-8
    return np.trace(mat)/2
def rate(O,b,M,tol=2e-10):return np.arccosh(max(1,abs(discr(O,b,M,tol))))*O/(2*pi)
for b in [.1,.2,.4]:
    for M in [1,3,5,15,0]:
        lo=brentq(lambda O:discr(O,b,M)+1,2-b,2)
        hi=brentq(lambda O:discr(O,b,M)+1,2,2+b)
        opt=minimize_scalar(lambda O:-rate(O,b,M),bounds=(lo,hi),method='bounded',options={'xatol':1e-10})
        g=rate(opt.x,b,M,2e-12)
        assert abs(g+opt.fun)<1e-8
        print(f'{b:4.2f} {M:2d} {lo:.10f} {hi:.10f} {(lo+hi)/2:.10f} {opt.x:.10f} {g:.10f}',flush=True)
print('PASS')
