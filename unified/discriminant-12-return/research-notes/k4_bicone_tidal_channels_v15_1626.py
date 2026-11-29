import numpy as np
import sympy as s
from scipy.integrate import solve_ivp
x=s.symbols('x',real=True); y=s.sqrt(1-x*x); T1=s.diag(1,-1); T2=s.Matrix([[0,1],[1,0]]); J=s.Matrix([[0,-1],[1,0]])
N=[s.Matrix([x,y]),s.Matrix([-x,y])]; P,M=[2*n*n.T-s.eye(2) for n in N]
assert s.simplify(P+M-2*(2*x*x-1)*T1)==s.zeros(2)
assert s.simplify(P-M-4*x*y*T2)==s.zeros(2)
assert s.simplify(P*M-M*P-8*x*y*(2*x*x-1)*J)==s.zeros(2)
print('symbolic PASS',flush=True)
# orientation convention chosen to give positive rotation: reflected minus branch
# x is a prescribed scan, not a physical clock prediction.
def control(t,mode):
    x=np.sin(np.pi*t/2) if mode=='angle' else t
    if mode=='fixed': return 1+0j
    if mode=='equal':return complex(2*x*x-1)
    return complex(2*x*x-1,-2*x*np.sqrt(max(0,1-x*x)))

def run(mode,eta):
    def rhs(t,Y):
        e=control(t,mode); R=np.array([[e.real,e.imag],[e.imag,-e.real]])
        return np.r_[Y[4:8],(-eta*R@Y[:4].reshape(2,2)).ravel()]
    D=solve_ivp(rhs,(0,1),np.r_[np.zeros(4),np.eye(2).ravel()],rtol=2e-12,atol=2e-14).y[:4,-1].reshape(2,2)
    return np.arctan2(D[1,0]-D[0,1],np.trace(D)),1-np.sqrt(np.linalg.det(D))
for mode in ('fixed','equal','linear','angle'):
    for eta in (.025,.1):
        p,h=run(mode,eta); print(mode,eta,p,h,p/eta**2,h/eta**2,flush=True)
    p,h=run(mode,.025); pp,hh=run(mode,.1); print('ratios',mode,pp/p if p else None,hh/h,flush=True)
# Constant relative imbalance, same scan and amplitude cap; normalized eta=.1 replay.
for mode in ('linear','angle'):
    for imbalance in (-1.,-.5,0.,.5,1.):
        def rhs(t,Y):
            e=control(t,mode); e=complex(e.real,imbalance*e.imag)
            R=np.array([[e.real,e.imag],[e.imag,-e.real]])
            return np.r_[Y[4:],(-.1*R@Y[:4].reshape(2,2)).ravel()]
        D=solve_ivp(rhs,(0,1),np.r_[np.zeros(4),np.eye(2).ravel()],rtol=2e-12,atol=2e-14).y[:4,-1].reshape(2,2)
        p=np.arctan2(D[1,0]-D[0,1],np.trace(D))/.01; h=(1-np.sqrt(np.linalg.det(D)))/.01
        print('imbalance',mode,imbalance,p,h,flush=True)
# Leading-order budgets, with separate real and imaginary components.
for mode in ('linear','angle'):
    def weak(t,Y):
        e=control(t,mode); m=Y[0]+1j*Y[1]; n=Y[2]+1j*Y[3]
        if t==0: P=H0=H2=0.
        else:
            z=-2*(m-n/t); zp=-2*n/t**2
            P=(z.conjugate()*zp).imag/4
            H0=t*(1-t)*zp.real**2/4; H2=t*(1-t)*zp.imag**2/4
        return [t*e.real,t*e.imag,t*t*e.real,t*t*e.imag,P,H0,H2]
    v=solve_ivp(weak,(0,1),np.zeros(7),rtol=2e-12,atol=2e-14).y[:,-1]
    P,H0,H2=v[-3:]; budget=.003
    candidates=[0.,1.,np.clip(np.sqrt(H0/H2),0,1)]
    if budget>H0:candidates.append(np.clip(np.sqrt((budget-H0)/H2),0,1))
    d=max(candidates,key=lambda d:d*P*min(1,budget/(H0+d*d*H2)))
    scale=min(1,budget/(H0+d*d*H2))
    print('weak',mode,'P,H0,H2',P,H0,H2,'best imbalance',d,'scale squared',scale,'budget response',scale*d*P,'gap vs prior',1-scale*d*P/.004982805057208081,flush=True)
