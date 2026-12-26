"""Finite-frequency odd marker diagnostic; no continuum or noise certificate."""
import numpy as np
from cone2875_frequency_survey import batch,frames,amps,Q0
from cone2843_frame_frequency import ds,noise
from cone2883_jet_bounds import contrast
from cone2870_retarded_inverse import dynamic

def dual(deg,order,factor):
    _,_,a=contrast(deg,order)
    a=np.array(a,dtype=float).ravel()
    row=factor*np.r_[a,a]/(2*ds)
    W=np.sqrt(3)*(row*noise)@Q0.T
    assert np.max(np.abs(W@Q0/np.sqrt(3)-row*noise))<1e-10
    return W
brow=dual(2,2,12);jrow=dual(3,3,96)
assert np.linalg.norm(brow)<11 and np.linalg.norm(jrow)<66

def marker(Y,w):
    Z=Y.reshape(-1,3,Q0.shape[0])*np.exp(12j*w)
    return Z@brow,1j/w*(Z@jrow)

def seed_candidates(B,J):
    good=np.argsort(np.abs(B))[-2:]
    bad=np.setdiff1d(np.arange(3),good)[0]
    v=np.zeros(3);v[good]=np.clip((J[good]/B[good]).real-1,-1,1)
    if np.linalg.norm(v)>1:v/=np.linalg.norm(v)
    v[bad]=np.sqrt(max(0.,1-np.dot(v,v)))
    v2=v.copy();v2[bad]*=-1
    return [v,v2]

def fit(v,y,w):
    th=np.arccos(np.clip(v[2],-1,1));ph=np.arctan2(v[1],v[0])
    M=dynamic(th,ph,w)
    a=np.linalg.lstsq(M,y,rcond=None)[0]
    return np.linalg.norm(M@a-y)

if __name__=='__main__':
    K,p,q,th,ph=frames(300)
    print('dual norms',np.linalg.norm(brow),np.linalg.norm(jrow))
    print('306 directions, 8 amplitude states per eta, 3 phase margins per frequency')
    for w in (1e-6,1e-4,.002,.01,.03,.1,.2,.4):
        M=batch(K,p,q,w)
        assert np.max(np.abs(M[7]-dynamic(th[7],ph[7],w)))<1e-12
        allr=[];aller=[]
        for eta in (.05,.25,.5):
            rr=[];ee=[]
            for av in amps(eta):
                Y=M@av;B,J=marker(Y,w)
                rr.extend(np.linalg.norm(J-(1+K)*B,axis=1)/np.linalg.norm(B,axis=1))
                # Oracle-selected coordinates away from the static zero:
                good=K>=-5/7
                ee.extend(np.abs((J[good]/B[good]).real-1-K[good]))
            print('w',w,'eta',eta,'residual median/max',np.median(rr),max(rr),
                  'good-coordinate real ratio error median/max',np.median(ee),max(ee),flush=True)
            allr+=rr;aller+=ee
        # Illustrative six common-direction seeds, use full transfer residual
        # to select +/- missing coordinate, not true direction.
        errs=[];res=[]
        for i in (7,29,67,121,201,275):
            av=next(amps(.25));y=M[i]@av;B,J=marker(y[None,:],w)
            vs=seed_candidates(B[0],J[0]);cost=[fit(v,y,w) for v in vs];j=np.argmin(cost)
            errs.append(np.degrees(np.arccos(np.clip(vs[j]@K[i],-1,1))))
            res.append(cost[j]/np.linalg.norm(y))
        print('six eta=.25 seeds: angular errors deg',np.array(errs),
              'selected residual median',np.median(res),flush=True)
