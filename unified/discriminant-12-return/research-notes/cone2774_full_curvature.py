"""Direct linearized normal-frame Riemann by ADM, independent metric-jet replay.
Conventions: E=R0i0j,H=eps eps spatial/4,M=eps R0ikl/2.
"""
import numpy as np
from itertools import product
from math import sqrt
from scipy.linalg import norm
rng=np.random.default_rng(2774)
I=np.eye(3);eps=np.zeros((3,3,3))
for i,j,k in product(range(3),repeat=3):
    eps[i,j,k]=((i-j)*(j-k)*(k-i))/2
def stf(X):return X-I*np.trace(X)/3
def blocks(t,phi,psi,B,h,q):
    # inputs triples amplitude and first/second s derivative, Fourier derivatives i q.
    k2=q@q;Q=psi[1]+phi[0];Qs=psi[2]+phi[1]
    D=lambda v:1j*(np.outer(q,v)+np.outer(v,q))
    sig=-Q*I+h[1]/2+sqrt(3)*D(B[0])/2
    sigs=-Qs*I+h[2]/2+sqrt(3)*D(B[1])/2
    E=(-sigs-sig-phi[0]*I-3*np.outer(q,q)*phi[0])/t**2
    H=(np.trace(sig)*I-sig+3*((np.outer(q,q)-k2*I)*psi[0]-k2*h[0]/2))/t**2
    M=-sqrt(3)/t**2*np.einsum('jkl,k,il->ij',eps,1j*q,sig)
    return E,H,M
def metric_curv(t,phi,psi,B,h,q):
    # independent exact metric Riemann formula evaluated by complex-step amplitude
    # Fourier jets may be complex: replay real and imaginary physical jets separately.
    a=t/sqrt(3)
    G=np.zeros((3,4,4),complex)
    G[:,0,0]=-2*np.array(phi)
    # cosmic time jet from s derivatives
    def tjet(x):return np.array([x[0],x[1]/t,(x[2]-x[1])/t**2])
    ph=tjet(phi);b=tjet(B);w=tjet(h-2*np.array(psi)[:,None,None]*I)
    G[:,0,0]=-2*ph
    G[0,0,1:]=-a*b[0];G[1,0,1:]=-a*(b[1]+b[0]/t);G[2,0,1:]=-a*(b[2]+2*b[1]/t)
    G[:,1:,0]=G[:,0,1:]
    G[0,1:,1:]=a*a*w[0];G[1,1:,1:]=a*a*(w[1]+2*w[0]/t);G[2,1:,1:]=a*a*(w[2]+4*w[1]/t+2*w[0]/t**2)
    d=np.zeros((4,4,4),complex);dd=np.zeros((4,4,4,4),complex)
    d[0]=G[1];dd[0,0]=G[2]
    for i in range(3):
        d[i+1]=1j*q[i]*G[0];dd[0,i+1]=dd[i+1,0]=1j*q[i]*G[1]
        for j in range(3):dd[i+1,j+1]=-q[i]*q[j]*G[0]
    g0=np.diag([-1,a*a,a*a,a*a]);d0=np.zeros_like(d);dd0=np.zeros_like(dd)
    d0[0,1:,1:]=2*a*a/t*I;dd0[0,0,1:,1:]=2*a*a/t**2*I
    def evalR(g,d,dd):
        iv=np.linalg.inv(g)
        C=np.array([[[sum(iv[A,D]*(d[B,D,C]+d[C,D,B]-d[D,B,C])/2 for D in range(4)) for C in range(4)] for B in range(4)] for A in range(4)])
        return np.array([[[[(dd[A,D,B,Cc]+dd[B,Cc,A,D]-dd[A,Cc,B,D]-dd[B,D,A,Cc])/2+np.einsum('ef,e,f',g,C[:,A,D],C[:,B,Cc])-np.einsum('ef,e,f',g,C[:,A,Cc],C[:,B,D]) for D in range(4)] for Cc in range(4)] for B in range(4)] for A in range(4)])
    ans=0
    for comp,mult in [(np.real,1),(np.imag,1j)]:
        z=1j*1e-25
        R=evalR(g0+z*comp(G[0]),d0+z*comp(d),dd0+z*comp(dd))
        F=np.diag([1,1/a,1/a,1/a]).astype(complex) # coordinate index first, tetrad second
        F[0,0]-=z*comp(phi[0]);F[1:,0]+=z*comp(B[0])/a;F[1:,1:]+=z*comp(psi[0]*I-h[0]/2)/a
        Rf=np.einsum('abcd,ai,bj,ck,dl->ijkl',R,F,F,F,F,optimize=True)
        ans=ans+mult*Rf.imag/1e-25
    return ans[0,1:,0,1:],np.einsum('ikl,jmn,klmn->ij',eps,eps,ans[1:,1:,1:,1:])/4,np.einsum('jkl,ikl->ij',eps,ans[0,1:,1:,1:])/2
def controls():
    err=0.;wc=0.;pc=0.
    for j in range(36):
        t=1+rng.uniform(0,.1);q=rng.normal(size=3);k=np.linalg.norm(q);n=q/k;L=k*k;Q=I-np.outer(n,n)
        phi=rng.normal(size=3)+1j*rng.normal(size=3);psi=rng.normal(size=3)+1j*rng.normal(size=3)
        B=np.array([Q@z for z in rng.normal(size=(3,3))+1j*rng.normal(size=(3,3))])
        h=np.array([Q@z@Q-Q*np.trace(Q@z@Q)/2 for z in (rng.normal(size=(3,3,3))+1j*rng.normal(size=(3,3,3)))])
        h=(h+h.swapaxes(1,2))/2
        got=blocks(t,phi,psi,B,h,q);ref=metric_curv(t,phi,psi,B,h,q)
        err=max(err,max(np.max(abs(a-b)) for a,b in zip(got,ref)))
        E,H,M=got;we=stf(E-H)/2
        expected=3/(2*t*t)*stf(-np.outer(q,q)*(phi[0]+psi[0])-(h[2]-L*3*h[0])/6-1j*(np.outer(q,B[1])+np.outer(B[1],q))/(2*sqrt(3)))
        wc=max(wc,np.max(abs(we-expected)))
    print('36 complex SVT metric jets (72 real metric jets) max ADM vs direct Riemann error',err)
    print('corrected Weyl control max',wc)
    assert max(err,wc)<1e-11
if __name__=='__main__':controls()
