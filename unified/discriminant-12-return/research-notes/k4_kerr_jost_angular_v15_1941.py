import numpy as np
from scipy.special import obl_cv
from scipy.linalg import eigh
from scipy.integrate import solve_ivp

def angular(c,m=2,l=2,N=24):
    ls=np.arange(abs(m),abs(m)+N+1,dtype=float)
    q=np.sqrt(((ls+1)**2-m*m)/((2*ls+1)*(2*ls+3)))
    X=np.diag(q[:-1],1)+np.diag(q[:-1],-1)
    return eigh((np.diag(ls*(ls+1))-c*c*(X@X))[:-1,:-1],eigvals_only=True)[l-abs(m)]

def scatter(a,w,rmax=600,eps=1e-7,tol=3e-11,match=25):
    rp=1+np.sqrt(1-a*a); rm=2-rp; kh=w-2*a/(2*rp)
    lam=angular(a*w)+a*a*w*w-4*a*w
    def rhs(r,y):
        D=(r-rp)*(r-rm); B=r*r+a*a; f=D/B
        fp=(2*(r-1)*B-2*r*D)/B**2
        p=2*r*f/B; dp=2*f/B+2*r*fp/B-4*r*r*f/B**2
        Q=((w*B-2*a)**2-lam*D)/B**2-f*dp/2-p*p/4
        return [y[1]/f,-Q*y[0]/f]
    def integ(a,b,y):
        sol=solve_ivp(rhs,(a,b),y,method='DOP853',rtol=tol,atol=tol/10); assert sol.success
        return sol.y[:,-1]
    H=integ(rp+eps,match,[1+0j,-1j*kh])
    # outgoing asymptotic u=e^(i w r*) (1+i L/(2 w r)+O(r^-2)); normalize current exactly
    L=lam+4*a*w # Q=w²-L/r²+O(r^-3)
    B=rmax*rmax+a*a; f=(rmax-rp)*(rmax-rm)/B
    v=1+1j*L/(2*w*rmax); dv=1j*w*v-f*1j*L/(2*w*rmax*rmax)
    scale=np.sqrt(w/np.imag(v.conjugate()*dv)); O=integ(rmax,match,[v*scale,dv*scale])
    inc,out=np.linalg.solve(np.column_stack([O.conjugate(),O]),H)
    Z=abs(out/inc)**2-1; T=1/abs(inc)**2
    return Z,T,Z+kh/w*T
if __name__=='__main__':
    errs=[]
    for c in np.linspace(0,1,11):
        for l in [2,3,4]: errs.append(abs(angular(c,l=l)-obl_cv(2,l,c)))
    print('angular checks',len(errs),'max error',max(errs)); assert max(errs)<1e-10
    for a,w in [(0,.4),(.834,.4),(.834,.551),(.99,.8)]:
        x=scatter(a,w,300); y=scatter(a,w,600); z=scatter(a,w,1200)
        assert abs(z[2])<1e-7
        print(a,w,'gain',z[0],'flux',z[2],'cutoff changes',abs(x[0]-y[0]),abs(y[0]-z[0]))
