"""Sampled common-amplitude vs independently fitted amplitude angular gain.
The PSD ordering is exact in the ideal linearized model; the numerical minima
are not continuum bounds (finite difference derivatives, quadrature, samples).
"""
import numpy as np
from fractions import Fraction as F
from cone2875_frequency_survey import batch,frames,amps
from cone2890_frequency_design import node_family
def proj(M,J):
    Q=np.linalg.qr(M)[0]
    return J-Q@(Q.conj().transpose(0,2,1)@J)
def realmat(J):
    return np.concatenate([J.real,J.imag],axis=1)
if __name__=='__main__':
    K,p,q,th,ph=frames(300);h=1e-5;c=np.cos(h);s=np.sin(h)
    for n,W in ((4,.1),(4,.4),(8,.319)):
        ws=np.array(node_family(n,F(1,2)),float)*W
        M=[];Dp=[];Dq=[]
        for w in ws:
            M.append(batch(K,p,q,w))
            Dp.append((batch(c*K+s*p,c*p-s*K,q,w)-batch(c*K-s*p,c*p+s*K,q,w))/(2*h))
            Dq.append((batch(c*K+s*q,p,c*q-s*K,w)-batch(c*K-s*q,p,c*q+s*K,w))/(2*h))
        MC=np.concatenate(M,axis=1)
        print('p',n,'W',W,'freqs',ws,'known amplitude singular min',np.linalg.svd(MC,compute_uv=False).min(),flush=True)
        for eta in (0.,.05,.25,.5):
            Common=[];Independent=[];High=[];Rat=[]
            for a in amps(eta):
                js=[np.stack([dp@a,dq@a],axis=-1) for dp,dq in zip(Dp,Dq)]
                jc=realmat(proj(MC,np.concatenate(js,axis=1)))
                ji=realmat(np.concatenate([proj(m,j) for m,j in zip(M,js)],axis=1))
                jh=realmat(proj(M[-1],js[-1]))
                Gc=jc.transpose(0,2,1)@jc;Gi=ji.transpose(0,2,1)@ji
                # Exact model PSD relation from min of sum >= sum of minima.
                assert np.linalg.eigvalsh(Gc-Gi).min()>-1e-11
                sc=np.linalg.svd(jc,compute_uv=False)[:,-1]
                si=np.linalg.svd(ji,compute_uv=False)[:,-1]
                sh=np.linalg.svd(jh,compute_uv=False)[:,-1]
                # Use sqrt(p) normalization to compare equal total signal scale.
                Common.extend(sc/np.sqrt(n));Independent.extend(si/np.sqrt(n));High.extend(sh)
                Rat.extend(sc/np.maximum(si,1e-16))
            print('eta',eta,'min equal-scale common/independent/high',min(Common),min(Independent),min(High),
                  'gain ratio median/max common:independent',np.median(Rat),max(Rat),flush=True)
