"""Noiseless and synthetic-noise tests of coherent multi-frequency extrapolation.
Equal highest frequency W, p equally spaced positive frequencies, common amplitude.
Absolute independent complex RMS noise per whitened projected readout at each frequency.
"""
import numpy as np
from cone2875_frequency_survey import batch,frames,amps,Q0
from cone2885_direct_marker_survey import brow,jrow
from cone2886_coherent_extrapolation import weights
def marker_matrix(M,w):
    Z=M.reshape(-1,3,Q0.shape[0],2)*np.exp(12j*w)
    return np.einsum('nirc,r->nic',Z,brow),1j/w*np.einsum('nirc,r->nic',Z,jrow)
def combine(K,pframe,qframe,p,W,cache,noise=None):
    a=np.array(weights(p))
    b=j=t=0
    for l,v in enumerate(a,1):
        w=W*l/p;key=round(w,14)
        if key not in cache:cache[key]=batch(K,pframe,qframe,w)
        M=cache[key];bb,jj=marker_matrix(M,w)
        b+=v*bb;j+=v*jj;t+=v*np.exp(12j*w)*M
    return b,j,t
def metric(K,B,J):
    good=K>=-5/7
    R=np.linalg.norm(J-(1+K)*B,axis=-1)/np.linalg.norm(B,axis=-1)
    err=np.abs((J[good]/B[good]).real-1-K[good])
    return R,err
def noise_pair(rng,n,p,W,sigma):
    B=np.zeros((n,3),complex);J=B.copy()
    for l,v in enumerate(weights(p),1):
        w=W*l/p
        Z=(rng.normal(size=(n,3,8))+1j*rng.normal(size=(n,3,8)))*(sigma/np.sqrt(2))
        B+=v*(Z@brow);J+=v*1j/w*(Z@jrow)
    return B,J
if __name__=='__main__':
    K,pframe,qframe,th,ph=frames(300)
    # all eta states noiseless; synthetic noise at eta=.25 only, all eight amplitudes
    rng=np.random.default_rng(2889);cache={}
    B0,_=marker_matrix(batch(K,pframe,qframe,0),1.) # phase factor only; not used
    for W in (.002,.01,.03,.061,.1,.2,.4):
        for p in (1,2,3,4,6,8):
            b,j,t=combine(K,pframe,qframe,p,W,cache)
            for eta in (.05,.25,.5):
                rr=[];ee=[];noisy={s:[] for s in (1e-8,1e-6,1e-4)} if eta==.25 else {}
                for av in amps(eta):
                    B=b@av;J=j@av;r,e=metric(K,B,J);rr.extend(r);ee.extend(e)
                    for sigma in noisy:
                        db,dj=noise_pair(rng,len(K),p,W,sigma)
                        _,en=metric(K,B+db,J+dj);noisy[sigma].extend(en)
                print('W',W,'p',p,'eta',eta,'defect median/max',np.median(rr),max(rr),
                      'ratio median/p95/max',np.median(ee),np.quantile(ee,.95),max(ee),flush=True)
                if noisy: print('  noise absolute sigma; ratio median,p95',[(s,float(np.median(v)),float(np.quantile(v,.95))) for s,v in noisy.items()],flush=True)
