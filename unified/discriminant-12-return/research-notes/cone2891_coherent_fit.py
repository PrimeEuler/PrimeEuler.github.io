"""Coherent full-transfer variable projection from three initializers.
Synthetic held-out examples, not claim of convergence on continuum.
"""
import numpy as np
from fractions import Fraction as F
from scipy.optimize import least_squares
from cone2875_frequency_survey import batch,amps
from cone2870_retarded_inverse import numeric_inverse,static_comp,ang,angle
from cone2867_rational_inverse import inverse_x
from cone2885_direct_marker_survey import marker,seed_candidates
from cone2890_frequency_design import node_family,design
def frames(X):
    X=np.atleast_2d(X);th,ph=X.T
    K=np.column_stack((np.sin(th)*np.cos(ph),np.sin(th)*np.sin(ph),np.cos(th)))
    p=np.column_stack((np.cos(th)*np.cos(ph),np.cos(th)*np.sin(ph),-np.sin(th)))
    q=np.column_stack((-np.sin(ph),np.cos(ph),np.zeros_like(ph)))
    return K,p,q
def transfer(X,ws):
    K,p,q=frames(X)
    return np.concatenate([batch(K,p,q,w) for w in ws],axis=1)[0]
def res(X,ws,y):
    M=transfer(X,ws);a=np.linalg.lstsq(M,y,rcond=None)[0];r=M@a-y
    return np.r_[r.real,r.imag]
def static_seed(y,products,ratios):
    v=numeric_inverse(static_comp(y),products,ratios)
    if not np.all(np.isfinite(v)):raise ValueError('invalid static seed')
    return v
def marker_seed(Y,ws,aw,ystack):
    B=J=0
    for Yj,w,a in zip(Y,ws,aw):
        b,j=marker(Yj[None,:],w);B+=a*b[0];J+=a*j[0]
    vs=seed_candidates(B,J)
    return min(vs,key=lambda v:np.linalg.norm(res(ang(v),ws,ystack)))
if __name__=='__main__':
    products,ratios,_=inverse_x()
    ar=[];br=[]
    for a,b in ratios:
        L=sum(abs(c) for c in a+b)
        ar.append([float(c/L) for c in a]);br.append([float(c/L) for c in b])
    rr=(np.array(ar),np.array(br))
    rng=np.random.default_rng(2891)
    x=np.column_stack((np.arccos(rng.uniform(-1,1,12)),rng.uniform(-np.pi,np.pi,12)))
    K,p,q=frames(x);avs=list(amps(.25))
    # p=4 positive geometric nodes, fixed highest W; each frequency has common unit amplitude.
    r=node_family(4,F(1,2));a,_,_,_=design(r);aw=np.array(a,float)
    print('nodes',r,'weights',a,'12 random held-out directions, phase margin .25')
    for W in (.1,.4):
        ws=np.array(r,float)*W
        M=np.stack([batch(K,p,q,w) for w in ws],axis=1)
        Y=np.stack([M[i]@avs[i%8] for i in range(len(x))])
        for sigma in (0.,1e-6,1e-4):
            Z=Y+(rng.normal(size=Y.shape)+1j*rng.normal(size=Y.shape))*sigma/np.sqrt(2)
            allstats={name:[] for name in ('highest-static','coherent-static','coherent-marker')}
            for i,y in enumerate(Z):
                ys=y.ravel()
                syn=np.sum((aw*np.exp(12j*ws))[:,None]*y,axis=0)
                seeds=[static_seed(y[-1],products,rr),static_seed(syn,products,rr),marker_seed(y,ws,aw,ys)]
                for name,v in zip(allstats,seeds):
                    sol=least_squares(lambda X:res(X,ws,ys),ang(v),max_nfev=60,ftol=1e-11,gtol=1e-11,xtol=1e-11)
                    fitk=frames(sol.x)[0][0]
                    allstats[name].append((angle(v,K[i]),angle(fitk,K[i]),np.linalg.norm(sol.fun)/np.linalg.norm(ys),sol.nfev))
            for name,stat in allstats.items():
                a=np.array(stat)
                print('W',W,'sigma',sigma,name,'seed median/max',np.median(a[:,0]),a[:,0].max(),
                      'fit angle median/max',np.median(a[:,1]),a[:,1].max(),
                      'relative residual max',a[:,2].max(),'nfev median/max',np.median(a[:,3]),a[:,3].max(),flush=True)
