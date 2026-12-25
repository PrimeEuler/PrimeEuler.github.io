"""Numerical continuation to actual complex retarded transfer.
Finite-frequency inverse is not the static plane map; these are examples only."""
import numpy as np
from scipy.optimize import least_squares
from cone2854_inverse_map import Rs,W0,weights,design,basis
from cone2843_frame_frequency import ds,noise,projector
from cone2848_oblique_transfer import oblique
from cone2867_rational_inverse import inverse_x
from cone2866_direction_polynomial import pairs
from cone2869_global_inverse import permute
Q0=projector(3)
U=W0/np.linalg.norm(W0,axis=0)[None,:]
def dynamic(theta,phi,w):
    k,Es=basis(theta,phi)
    out=[]
    for R in Rs:
        M=np.array([[oblique(d,w,R.T@k,R.T@E@R) for E in Es] for d in ds])
        out.append((Q0@(M/noise[:,None]))/np.sqrt(3))
    return np.vstack(out)
def static_comp(y):
    return np.concatenate([U.T@y[i:i+8] for i in range(0,24,8)])/weights
def numeric_inverse(y,products,ratios):
    M=np.column_stack([y.real,y.imag]);p=np.array([np.linalg.det(M[[i,j],:]) for i,j in pairs]);p/=np.linalg.norm(p)
    out=[]
    for j in range(3):
        q=np.array(permute(p,j));v=np.array([q[i]*q[l] for i,l in products])
        R=ratios[0]@v;Q=ratios[1]@v
        out.append(Q@R/(Q@Q))
    k=np.array(out);return k/np.linalg.norm(k)
def ang(k):return np.array([np.arctan2(np.linalg.norm(k[:2]),k[2]),np.arctan2(k[1],k[0])])
def angle(k,l):return np.rad2deg(np.arctan2(np.linalg.norm(np.cross(k,l)),k@l))
def residual(x,w,y):
    M=dynamic(*x,w);a=np.linalg.lstsq(M,y,rcond=None)[0]
    r=M@a-y;return np.r_[r.real,r.imag]
if __name__=='__main__':
    products,ratios,_=inverse_x()
    ar=[];br=[]
    for a,b in ratios:
        L=sum(abs(c) for c in a+b)
        ar.append([float(c/L) for c in a]);br.append([float(c/L) for c in b])
    rr=(np.array(ar),np.array(br))
    cases=[(.61,.83,np.array([.8+.2j,-.6+.7j])),(1.2,2.4,np.array([.29+.3j,.94-.7j])),(2.2,4.1,np.array([1.,1.j]))]
    for th,ph,a in cases:
        k=basis(th,ph)[0]
        for w in (0.,.002,.1,.4):
            y=dynamic(th,ph,w)@a
            est=numeric_inverse(static_comp(y),products,rr)
            fit=least_squares(lambda x:residual(x,w,y),ang(est),max_nfev=100,ftol=1e-11,gtol=1e-11,xtol=1e-11)
            fitk=basis(*fit.x)[0]
            print('theta phi omega',th,ph,w,'static angle err degrees',angle(est,k),'dynamic fit angle err',angle(fitk,k),'relative residual',np.linalg.norm(fit.fun)/np.linalg.norm(y),flush=True)
            if w==0.:assert angle(est,k)<1e-8
            if np.linalg.norm(fit.fun)/np.linalg.norm(y)>1e-6:
                # Try a fixed deterministic sphere seed set only for failed local starts.
                from cone2855_inverse_numeric import seedlist
                candidates=[least_squares(lambda x:residual(x,w,y),seed,max_nfev=80,ftol=1e-10,gtol=1e-10,xtol=1e-10) for seed in seedlist(16)]
                best=min(candidates,key=lambda f:np.linalg.norm(f.fun))
                print('16-seed rescue',w,'angle err',angle(basis(*best.x)[0],k),'relative residual',np.linalg.norm(best.fun)/np.linalg.norm(y),flush=True)
