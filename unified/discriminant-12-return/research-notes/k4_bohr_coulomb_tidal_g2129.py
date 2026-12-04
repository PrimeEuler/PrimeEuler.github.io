import numpy as np
from scipy.special import roots_genlaguerre, eval_genlaguerre, gammaln, sph_harm_y
from numpy.polynomial.legendre import leggauss
# a0=1; dimensionless potential V/(mu e a0^2)=r^2 P2(cos theta)/2
x,w=leggauss(48); th=np.arccos(x); pol=(3*x*x-1)/2
for N in range(1,7):
    rho,wr=roots_genlaguerre(64,4)
    l=np.arange(N)
    f=np.array([np.exp(.5*(3*np.log(2/N)+gammaln(N-k)-np.log(2*N)-gammaln(N+k+1)))*rho**k*eval_genlaguerre(N-k-1,2*k+1,rho) for k in l])
    radial=(N/2)**5*(f*wr)@f.T
    target=N*N*(5*N*N+1-3*l*(l+1))/2
    assert np.max(abs(radial.diagonal()-target))<1e-8
    maxerr=0.; off=0.; allspec=[]
    for m in range(-N+1,N):
        ls=np.arange(abs(m),N); Y=np.array([sph_harm_y(int(k),m,th,0).real for k in ls]); angular=2*np.pi*(Y*(w*pol))@Y.T
        H=radial[np.ix_(ls,ls)]*angular/2
        pred=target[ls]*(ls*(ls+1)-3*m*m)/(2*(4*ls*(ls+1)-3))
        err=np.max(abs(H.diagonal()-pred));maxerr=max(err,maxerr); assert err<1e-8
        off=max(off,np.max(abs(H-np.diag(H.diagonal())))); allspec.extend(np.linalg.eigvalsh(H))
        if N==3 and m==0: print('N3 m0 block',H.tolist(),'eigenvalues',np.linalg.eigvalsh(H).tolist())
        if N==3 and m==2: print('N3 m2',H.tolist())
    print('N',N,'dimension',N*N,'diagonal_error',maxerr,'max_offdiag',off,'spectrum extrema',min(allspec),max(allspec))
