"""Screened/local exact decomposition for frozen linear K4 electric Weyl.
Use unchanged cone2667_streaming_green.py and cone2671_local_solid.py.
Modes are diagonal at center; local correction replaces only local expression.
Analytic source variant uses exact continuous initial transform (GL approx).
"""
import numpy as np
from numpy.polynomial.legendre import leggauss
from cone2667_streaming_green import Source,stf
import cone2671_local_solid as poly
import sys,json,time
from math import pi,sqrt
class AnalyticSource(Source):
    def __init__(self,N,J=160):
        super().__init__(N)
        q=self.j/2
        z,w=leggauss(J)
        def fhat(a):return a/(4*pi)*(np.cos(q[:,None]*a*z)@(w*(1-z*z)**3))
        f,g=fhat(1),fhat(2)
        chi=f[:,None,None]*g[None,:,None]*f[None,None,:]
        self.H=.1j*N**3*self.phase*chi*np.array([self.q[1],-self.q[0],np.zeros_like(self.k)])
        self.curl=1j*np.cross(self.q,self.H,axis=0)

def local_exact(ts):
    R,x,y,z,s=poly.R,poly.x,poly.y,poly.z,poly.s
    chi=(1-x*x)**3*(1-y*y/4)**3*(1-z*z)**3
    E0=[poly.diff(chi,1)/10,-poly.diff(chi,0)/10,R.zero]
    E=[poly.evolve(p) for p in E0];B=[-poly.evolve(p,1) for p in poly.curl(E0)]
    M=poly.stf([[-E[i]*E[j]-3*B[i]*B[j] for j in range(3)] for i in range(3)])
    mom=[];momL=[]
    while any(p for row in M for p in row):
        mom.append([poly.center(M[i][i]) for i in range(3)])
        momL.append([poly.center(-poly.lap(M[i][i])) for i in range(3)])
        M=poly.A(M)
    V=poly.coeffs(mom,60);VL=poly.coeffs(momL,60);VA=poly.coeffs(mom[1:],60)
    Vd=[[v[j]*j for j in range(1,len(v))] for v in V]
    b=poly.center(B[2]);poly.mp.mp.dps=60
    out={}
    for t in ts:
        tm=poly.mp.mpf(str(t));u=poly.mp.log(tm)
        bval=poly.mp.sqrt(3)*sum(poly.mp.mpf(int(c.numerator))/int(c.denominator)*u**m for m,c in b.items())
        S=np.array([float(bval*bval/3)]*2+[float(-2*bval*bval/3)])
        U=np.array([float(poly.mp.exp(-u)*poly.ev(v,u)) for v in V])
        UpU=np.array([float(poly.mp.exp(-u)*poly.ev(v,u)) for v in Vd])
        LU=np.array([float(poly.mp.exp(-u)*poly.ev(v,u)) for v in VL])
        AU=np.array([float(poly.mp.exp(-u)*poly.ev(v,u)) for v in VA])
        local=-3/t**2*S-UpU/3+LU-2*AU/3
        out[t]=(local,U/t**2,9/t**4*S)
    return out

def evaluate(src,t,m):
    s=np.log(t);L=src.k2;q=src.q;n=src.n;sn=n*n-1/3;sn[:,~src.active]=0
    scalar=np.zeros_like(src.H[0]);scalar_d=scalar.copy();vec=np.zeros_like(src.H);vec_d=vec.copy();tt=vec.copy();tt_d=vec.copy();mean=np.zeros(3);mean_d=mean.copy()
    ws=[np.sqrt(1+c*L) for c in (1,1.5,3)]+[1.]
    nodes,weights=leggauss(m)
    for u,w in zip((nodes+1)*s/2,weights*s/2):
        r,tn,tp,Ttt,Pi,_,_=src.src(u);d=s-u;fac=-18*w*np.exp(-d-2*u)
        for A,Ad,om,F in zip([scalar,vec,tt,mean],[scalar_d,vec_d,tt_d,mean_d],ws,[(3*tn-r)/2,2*n*tp,Ttt,Pi]):
            g=np.sin(om*d)/om;A+=fac*g*F;Ad+=fac*(np.cos(om*d)-g)*F
    r,tn,tp,Ttt,Pi,Td,F=src.src(s,True)
    def at(a):return np.sum(a*src.phase,axis=(-3,-2,-1)).real
    U=scalar*sn+vec+tt;Ud=scalar_d*sn+vec_d+tt_d
    AU=L*(scalar*sn+1.5*vec+3*tt)
    loc=stf(-3/t**2*at(Td)-((at(U+Ud)+mean+mean_d)/3)+at(L*U-2*AU/3))
    H=stf(q*q);qUq=2/3*L*scalar;qUdq=2/3*L*scalar_d;qF=np.sum(q*F,axis=0)
    R1=at(H*(3/t**2*r-qUq/2)/(1+L))
    R2=at(((4/3)*L*scalar_d*sn+L*vec_d+6j*sqrt(3)/t**2*stf(2*q*F))/(4+3*L))
    R3=at(-H*(qUdq/2+3j*sqrt(3)/t**2*qF)/((1+L)*(4+3*L)))
    residual=stf(R1+R2+R3)
    W=1.5/t**2*stf(loc+residual)
    # Separate original sector formula, independently assembled using
    # scalar/vector/TT expressions after the mode ODE substitution.
    Fp=F-n*np.sum(n*F,axis=0)
    Wsec=-3/t**2*at(stf(Td))+at(
        -(scalar+scalar_d)*sn/(3*(1+L))
        +3/t**2*(L*r+1j*sqrt(3)*qF)*sn/(1+L)
        -vec/3-(4/3)*vec_d/(4+3*L)
        +6j*sqrt(3)/t**2*stf(2*q*Fp)/(4+3*L)
        -(tt+tt_d)/3-L*tt)-(mean+mean_d)/3
    e=np.max(abs(W-1.5/t**2*stf(Wsec)))
    assert e<1e-12
    return W,loc,residual,at(U)+mean,e
def main():
    N,m,mode=int(sys.argv[1]),int(sys.argv[2]),sys.argv[3];ts=list(map(float,sys.argv[4:]))
    src=AnalyticSource(N) if mode=='analytic' else Source(N)
    lx=local_exact(ts)
    for t in ts:
        start=time.time();W,loc,R,U,e=evaluate(src,t,m)
        l,solid,em=lx[t];Wc=1.5/t**2*stf(l+R)
        rawcheck=None
        if mode=='control':
            rawcheck=float(np.max(abs(W-np.array(src.evaluate(t,m)['W']))))
            assert rawcheck<1e-12
        P=solid+em
        print(json.dumps(dict(N=N,m=m,mode=mode,t=t,raw=W.tolist(),corrected=Wc.tolist(),
            local_ret=loc.tolist(),local_exact=l.tolist(),residual=R.tolist(),norm=float(np.linalg.norm(Wc)),
            D=float(np.linalg.norm(P)/(2*np.linalg.norm(Wc))),solid_error=float(np.max(abs(U/t**2-solid))),
            sector_err=float(e),rawcheck=rawcheck,seconds=time.time()-start)),flush=True)
if __name__=='__main__':main()
