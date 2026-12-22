"""Midpoint retarded optical amplitude and frequency-specific support null.
Only nominal reciprocal timing functional, not proof of dynamic ray closure.
"""
import numpy as np
from numpy.polynomial.legendre import leggauss
from cone2833_disk_modes import make,basis,xi,H,R,L,h,roots,oldweights,newweights,qvals
from math import sqrt,cos
T0=2*L+4*h
nodes,gw=leggauss(24)
def retarded(N,w,qs,difference=False):
    rows=[];direct=[]
    cm=(lambda a:-2*np.sin(a/2)**2) if difference else np.cos
    def sc(a):
        if not difference:return np.sinc(a/np.pi)
        if abs(a)<.1:return -a*a/6+a**4/120-a**6/5040+a**8/362880-a**10/39916800
        return np.sinc(a/np.pi)-1
    u=np.array([-1.,0.])
    for q in qs:
        D=sqrt(q);p=h*(q-1);y=2*h*D;r=h*(1+q);a=L-p
        P=np.array([p,y]);Q=-P;S=np.array([L,y])
        v=-P/r;cc=cm(w*(a+2*r))+cm(w*a);cs=cm(w*T0)+(0 if difference else 1)
        bp=basis(P,N)[0];bs=basis(S,N)[0]
        scale=(1+q)/D
        rows.append(scale*(cc*(bp@(u-v))-cs*(bs@u)))
        tau=cc*((u-v)@xi(P))-cs*(u@xi(S))
        for o,k,ll,off in ((S,u,a,0.),(P,v,2*r,a),(Q,u,a,a+2*r)):
            ss=ll*(1+nodes)/2
            xx=o+ss[:,None]*k
            tau-=ll*np.dot(gw,xx[:,0]*xx[:,1]*cm(w*(T0-off-ss)))
        tau+=S[0]*S[1]*T0*sc(w*T0)
        direct.append(scale*tau)
    return np.array(rows),np.array(direct)
def weights(NN,t):
    A=np.column_stack((NN,t));norm=np.linalg.norm(A,axis=0);As=A/norm
    y=np.zeros(A.shape[1]);y[-1]=1/norm[-1]
    w=np.linalg.lstsq(As.T,y,rcond=None)[0]
    assert np.linalg.norm(As.T@w-y)<1e-9
    return w,np.linalg.cond(As)
def delta(sys,Omega,m,Gamma=0):
    K,M,F,C,e,V,a0,O=sys
    z=Omega**2+1j*Gamma*Omega
    return np.linalg.solve(K-z*M,z*(M@(m*a0))+Omega**2*C)
def measure(sys,N,Omega,m,Gamma=0):
    w=Omega/(R*sqrt(m));O,t=retarded(N,w,qvals)
    Oz,tz=retarded(N,0,qvals)
    nn=np.column_stack((np.ones(6),qvals,O[:,0],O[:,1],O[:,N]))
    ww,cond=weights(nn,t)
    da=delta(sys,Omega,m,Gamma);a0=sys[-2]*m
    # exact nulls applied analytically to static support to avoid cancellation
    dO,dt=retarded(N,w,qvals,True)
    fixed_delta=dt+dO@a0+O@da
    a=1+oldweights@fixed_delta
    b=1+newweights@fixed_delta
    adaptive=1+ww@(O@da)
    return a,b,adaptive,np.linalg.norm(ww),cond
if __name__=='__main__':
    N=11;sys=make(N)
    O,t=retarded(N,0,qvals)
    assert np.max(abs(O-sys[-1]))<1e-12
    assert abs(oldweights@t-1)<1e-11 and abs(newweights@t-1)<1e-10
    nn=np.column_stack((np.ones(6),qvals,O[:,0],O[:,1],O[:,N]))
    w,cond=weights(nn,t)
    print('zero-frequency adaptive weights agree',np.max(abs(w-newweights)),'normalized design condition',cond,flush=True)
    assert np.max(abs(w-newweights))<1e-7
    # independent finite-flight omega² verification, fixed material m=100
    for ep in (1e-4,5e-5):
        dO,dt=retarded(N,ep,qvals,True);a0=sys[-2]*100
        v=(dt+dO@a0)/(ep**2)
        print('retarded omega² direct+static deformation control',ep,oldweights@v,newweights@v)
        assert abs(oldweights@v-(-2569/80+207*100/128))<.01
        assert abs(newweights@v-(-159/10+39*100/8))<.01
    for m in (100.,1e6):
        for om in (.001,.002,.01,.05,.1,.5,1.):
            a,b,c,n,k=measure(sys,N,om,m)
            print('retarded m',m,'Omega',om,'old/extended/adaptive errors',abs(a-1),abs(b-1),abs(c-1),'norm/cond',n,k,flush=True)
    # A calibrated modal-shape notch: low-degree timing nuisance, static
    # shape, first two or four eigenmodes. This is not material-independent.
    Om=roots()[0];qs=np.arange(2.,10.);e,V=sys[4:6]
    for Gamma in (.08,.008,.0008):
        m=1e4;w=Om/(R*sqrt(m));O,t=retarded(N,w,qs)
        M=sys[1];C=sys[3];a0=sys[-2]*m
        z=Om**2+1j*Gamma*Om
        amp=(z*(V.T@M@a0)+Om**2*(V.T@C))/(e-z)
        for count in (0,1,2,4):
            nn=np.column_stack((np.ones(len(qs)),qs,O[:,0],O@V[:,:count]))
            wt,cond=weights(nn,t)
            projected=wt@O@V
            assert np.max(np.abs(projected[:count]),initial=0)<1e-7
            # analytically zero known modal residues; report remaining bias
            val=1+projected[count:]@amp[count:]
            print('calibrated notch Gamma',Gamma,'modes nulled',count,'bias',abs(val-1),'weight norm',np.linalg.norm(wt),'condition',cond,flush=True)
