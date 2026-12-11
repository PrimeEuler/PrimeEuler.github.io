import numpy as np
from scipy.integrate import solve_ivp
from numba import njit
X=np.array([-5,-3,-2,0,2,3,5]); w=1/(1+2*abs(X)); w/=sum(w)
alpha=np.pi/5; b=.1; r=np.array([1,2,3,4,5,7,11.]); n=np.arange(1,81); I=4.
angles=np.arcsin(X/(1+abs(X))); clocks={'linear':alpha*X/5,'angle':alpha*angles/angles[-1]}
@njit
def f(phi,C):
    F=0.; dF=0.
    for j in range(len(C)):
        v=j+1; F+=C[j]*np.sin(v*phi); dF+=v*C[j]*np.cos(v*phi)
    return F,dF
@njit
def rhs(t,y,C):
    phi,P=y[14:16]; a=1+.5*(P/8-1); F,dF=f(phi,C); Q=0.; dy=np.empty(18)
    for j in range(7):
        x=y[j]; p=y[j+7]; rr=r[j]*r[j]; Q+=rr*x*x; dy[j]=p; dy[j+7]=-rr*a*a*(1+b*F)*x
    pd=-.5*b*a*a*dF*Q; work=-P/I*pd
    dy[14]=P/I+a/16*(1+b*F)*Q;dy[15]=pd;dy[16]=max(work,0.);dy[17]=max(-work,0.)
    return dy

def run(name,phase,sigma,tol):
    S=np.cos(np.outer(n,clocks[name]))@w; C=2*(S-(-1.)**n)/(np.pi*n)*np.exp(-.5*(n*sigma)**2)
    th=np.where(r%2==0,phase,0); y0=np.r_[.1*np.cos(th)/(np.sqrt(7)*r),-.1*np.sin(th)/np.sqrt(7),0.,8.,0.,0.]
    sol=solve_ivp(rhs,(0,40),y0,args=(C,),method='DOP853',rtol=tol,atol=tol*.01,max_step=.06,t_eval=np.linspace(0,40,4001)); assert sol.success
    y=sol.y; x,p=y[:7],y[7:14]; phi,P=y[14:16]; F=np.array([f(v,C)[0] for v in phi]); a=1+.5*(P/8-1); E=.5*(p*p+(r[:,None]*a*x)**2*(1+b*F)); total=E.sum(0); j=total.argmax(); err=max(abs(total+P*P/8-8.005)); bal=max(abs(total-.005-y[16]+y[17])); assert err<1e-7 and bal<1e-7
    return np.r_[total[j],E[[1,3],j],E[[1,3]].max(axis=1),y[16:18,j],err,bal]
if __name__=='__main__':
    np.set_printoptions(precision=12)
    for name in clocks:
        for phase,sigma in [(0,.04),(np.pi/4,.04),(-np.pi/4,.04),(0,.08),(np.pi/4,.08),(-np.pi/4,.08)]:
            a=run(name,phase,sigma,2e-10); z=run(name,phase,sigma,2e-12); diff=max(abs(a[:7]-z[:7])); assert diff<2e-6
            print(name,phase,sigma,z,'convergence',diff,flush=True)
    print('PASS')
