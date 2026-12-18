"""Conserved initial-source anchor for screened Weyl (frozen model).
S(s)=S0; r,F solve exact conformal Maxwell stress conservation.
This is a linear-source reference, not a Maxwell field solution.
No changes to old scripts. Center diagonal only.
"""
import numpy as np
from math import sqrt
import json,sys
from pathlib import Path
from cone2684_screened_weyl import AnalyticSource,stf
from cone2685_initial_screened import fhat,initial

def mode(q,L,r0,Sq,Sd,t):
    # input Sq=S0 q, Sd=diagonal(S0) [not used except shape check]
    s=np.log(t);safe=np.where(L>0,L,1.);k=np.sqrt(safe);n=q/k
    sn=n*n-1/3;H=stf(q*q);nn=np.sum(n*Sq,axis=0)/k
    scalar=1.5*nn;vec=2*n*(Sq/k-n*nn)
    a=3*nn;arg=np.sqrt(L)*s
    co=np.cos(arg); sinc=np.sinc(arg/np.pi)*s
    r=r0*co-a*(1-co)
    J=3*s*Sq+q*((r0+a)*sinc-a*s)
    def u(c):
        om=np.sqrt(1+c*L);d=om*s
        co=np.cos(d);si=np.sin(d)
        g=-18/(2+c*L)
        return g*(np.exp(-2*s)-np.exp(-s)*(co-si/om)),g*(-2*np.exp(-2*s)+np.exp(-s)*(2*co+(om-1/om)*si))
    ul,uld=u(1);_,uvd=u(1.5)
    Uq=2/3*L*scalar*ul;Udq=2/3*L*scalar*uld
    R1=H*(3/t**2*r-Uq/2)/(1+L)
    R2=((4/3)*L*scalar*uld*sn+L*vec*uvd+6/t**2*stf(2*q*J))/(4+3*L)
    R3=-H*(Udq/2+3/t**2*np.sum(q*J,axis=0))/((1+L)*(4+3*L))
    return stf(R1+R2+R3)

def exact(J,ts):
    q=np.arange(J+1,dtype=float)/2;w=np.ones(J+1)*2;w[0]=1
    F=fhat(6,1,q)*w;G=fhat(6,2,q)*w
    Dx=36*(fhat(4,1,q)-fhat(5,1,q))*w
    Dy=9*(fhat(4,2,q)-fhat(5,2,q))*w
    y,z=np.meshgrid(q,q,indexing='ij')
    gyfz=G[:,None]*F[None,:];dyfz=Dy[:,None]*F[None,:]
    out={t:np.zeros(3) for t in ts}
    for i,x in enumerate(q):
        xx=np.full_like(y,x);qq=np.array([xx,y,z]);L=xx*xx+y*y+z*z
        ex=.01*F[i]*dyfz;ey=.01*Dx[i]*gyfz
        r=(ex+ey)/2
        Sd=2/3*r-np.array([ex,ey,np.zeros_like(ex)])
        # Fourier Ex Ey = +.0025 qx qy F G F; stress off-diagonal negative.
        sxy=-.0025*xx*y*F[i]*gyfz
        Sq=Sd*qq;Sq[0]+=sxy*y;Sq[1]+=sxy*xx
        for t in ts:
            out[t]+=np.sum(mode(qq,L,r,Sq,Sd,t),axis=(1,2))
    return {t:stf(v) for t,v in out.items()}

def retained(N,ts):
    src=AnalyticSource(N)
    r,tn,tp,tt,Pi,Td,F=src.src(0,True)
    Sq=src.k*(tp+src.n*(tn-r/3))
    # FFT phases for coefficients to evaluate at origin.
    return {t:stf(np.sum(mode(src.q,src.k2,r,Sq,stf(Td),t)*src.phase,axis=(1,2,3)).real) for t in ts}

def main():
    ts=[1.,1.02,1.04,1.06]
    for J in (32,64,128,256):
        ref=exact(J,ts);v,_=initial(J)
        assert np.max(abs(1.5*ref[1.]-v))<1e-12
        print('exact-ref validation J',J,'W0 err',np.max(abs(1.5*ref[1.]-v)),flush=True)
        for t,r in ref.items():print(json.dumps(dict(J=J,t=t,R=r.tolist())),flush=True)
    for N in (48,64,96):
        rs=retained(N,ts)
        log=Path(f'wey_an{N}.log')
        if log.exists(): content=log.read_text()
        else: content=Path('cone2684_2689_results.txt').read_text().split(f'=== {log.name} ===\n',1)[1].split('=== ',1)[0]
        rows=[json.loads(x) for x in content.splitlines() if x.startswith('{')]
        for row in rows:
            t=row['t'];r0=np.array(row['residual']);rl=np.array(row['local_exact'])
            if t==1:assert max(abs(rs[t]-r0))<1e-12
            rc=ref[t]+r0-rs[t];W=1.5/t**2*stf(rl+rc)
            P=2*row['D']*row['norm'];D=P/(2*np.linalg.norm(W))
            print(json.dumps(dict(N=N,t=t,ref_ret=rs[t].tolist(),W=W.tolist(),D=float(D))),flush=True)
if __name__=='__main__':main()
