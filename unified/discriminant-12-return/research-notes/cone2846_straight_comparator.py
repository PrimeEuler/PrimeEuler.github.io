"""Straight parallel-ray axial comparator, same four readouts and
independent launch/translation per ray. Two station rigid reference jets;
matched x span (half L=5) and matched flight length (half L=6).
No claim about general interferometers or detectability.
"""
import numpy as np
import sympy as s
from cone2838_ppwave_axial import Eplus,Ecross,gn,gw
from cone2843_frame_frequency import ds,projector,mat,noise
from cone2833_disk_modes import h
d,y,x,A,B=s.symbols('d y x A B',real=True)
alpha=-2*A*x+2*B*y
C=s.integrate((d-x)*alpha,(x,0,d))
G=s.integrate(alpha,(x,0,d))
assert s.simplify(C-(-A*d**3/3+B*y*d*d))==0
assert s.simplify(G-(-A*d*d+2*B*y*d))==0
print('static straight position residual',s.expand(C),'slope residual',s.expand(G))
def straight(D,om,E,d):
    # signed launch height y=2hD; x=-s after midpoint
    ss=d*(gn+1)/2;X=np.column_stack([-ss,np.full(len(ss),2*h*D)])
    n=np.array([-1.,0.])
    f=-np.einsum('ij,jk,ik->i',X,E,X)
    al=(-2*X@E@n-.5j*om*f)*np.exp(-1j*om*(d+ss))
    return d/2*np.array([gw@((d-ss)*al),h*(gw@al)])
def whiten(d):
    W=np.array([[-1.,1.,0.,-d/h],[0.,0.,1.,-1.]])
    return np.linalg.inv(np.linalg.cholesky(W@W.T))
def proj(d):
    w=whiten(d)
    # independent affine reference error columns on C and h*G; proved
    # by exit b0, ky and independent bd,kdy at fixed x, y.
    N=np.vstack([w@np.column_stack((np.eye(2),D*np.eye(2))) for D in ds])
    Q=np.linalg.qr(N,mode='complete')[0];return Q[:,4:].T,w
if __name__=='__main__':
    for d0 in (5.,6.):
        Pj,w=proj(d0)
        for om in (0.,.002,.02,.1,.4):
            C=np.vstack([w@np.column_stack([straight(D,om,E,d0) for E in (Eplus,Ecross)]) for D in ds])
            C=Pj@C
            gain=np.linalg.norm(C,axis=0)
            assert gain[1]<1e-11
            if om==0.:assert gain[0]<1e-11
            par=np.linalg.norm(projector(3)@(mat(om)/noise[:,None]),axis=0)
            print('half length',d0,'omega',om,'straight whitened A/B gains',gain,'parabolic same count',par)
    # straight exact dynamic D² coefficient for plus arises solely from the
    # partial_u F term, while cross stays affine D for all omega.
