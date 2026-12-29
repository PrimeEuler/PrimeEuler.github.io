"""Numerical follow-up across chart seam; not a global search."""
from cone3014_retarded_branch import *
from scipy.optimize import minimize
def canon(z):
    x,y,z0,t=z
    if abs(z0)>1 and abs(z0)>=max(abs(x),abs(y)):
        return np.array([-y/z0,x/z0,-1/z0,t])
    return np.array(z)
def f(P,w):return sig(2,np.array(P),w)**2
if __name__=='__main__':
    # Test the exact swap symmetry numerically in retarded transfer.
    for w in (0.,.01,.02,.05):
        p=np.array([.1,-.08,-1.2,.93]);q=canon(p)
        A=compact(2,p,w);B=compact(2,q,w);assert np.max(abs(A-B@np.diag([1,1,-1,-1])))<1e-11
    print('retarded chart seam swap crosschecks passed',flush=True)
    p=np.array([.08673411689336,-.07244066888045,-.96655103568579,1.])
    for w in (.015,.02,.03,.05):
        # Homogeneous chart2 need not be clipped to canonical [-1,1]^3; only t is constrained.
        b=[(-2,2)]*3+[(0,1)]
        r=minimize(lambda z:f(z,w),p,method='Nelder-Mead',bounds=b,options={'maxiter':500,'xatol':1e-9,'fatol':1e-19})
        p=r.x;q=canon(p)
        assert abs(sig(2,p,w)-sig(2,q,w))<1e-12
        print('omega',w,'local gain',np.sqrt(r.fun),'unclipped q',*p,'canonical q',*q,'converged',r.success,flush=True)
