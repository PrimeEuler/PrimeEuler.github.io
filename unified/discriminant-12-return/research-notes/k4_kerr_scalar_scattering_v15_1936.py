import numpy as np
from scipy.integrate import solve_ivp
from scipy.special import obl_cv

def scatter(a,w,l=2,m=2,rmax=300.,eps=1e-6,tol=2e-10):
    rp=1+np.sqrt(1-a*a); rm=2-rp; oh=a/(2*rp); kh=w-m*oh
    A=obl_cv(abs(m),l,a*w); lam=A+a*a*w*w-2*a*m*w
    def rhs(r,y):
        D=(r-rp)*(r-rm); B=r*r+a*a; f=D/B
        fp=(2*(r-1)*B-2*r*D)/B**2
        p=2*r*f/B; dp=2*f/B+2*r*fp/B-4*r*r*f/B**2
        Q=((w*B-a*m)**2-lam*D)/B**2-f*dp/2-p*p/4
        return [y[1]/f,-Q*y[0]/f]
    sol=solve_ivp(rhs,(rp+eps,rmax),[1+0j,-1j*kh],method='DOP853',rtol=tol,atol=tol/10)
    assert sol.success
    u,v=sol.y[:,-1]; inc=(u+1j*v/w)/2; out=(u-1j*v/w)/2
    # phases at outer reference point, irrelevant to power
    P=abs(out/inc)**2; T=1/abs(inc)**2
    residual=P+kh/w*T-1
    assert abs(residual)<2e-7
    return P-1,T,residual
if __name__=='__main__':
    for a in [0,.834,.99]:
        oh=a/(2*(1+np.sqrt(1-a*a)))
        for w in [.2,.4,.551,.8]:
            z,t,e=scatter(a,w); z2,t2,e2=scatter(a,w,rmax=600,eps=1e-7,tol=3e-11)
            assert abs(z-z2)<2e-4
            assert np.sign(z2)==np.sign(2*oh-w)
            print(f'a={a:.3f} w={w:.3f} Z={z2:.10g} T={t2:.10g} flux={e2:.3g} cutoff_delta={abs(z-z2):.3g}')
    a=.99;w=.8;z,t,e=scatter(a,w,rmax=1200,eps=1e-8,tol=1e-11)
    print('refinement a=.99 w=.8',z,t,e)
