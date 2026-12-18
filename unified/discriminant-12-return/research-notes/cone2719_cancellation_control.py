"""Independent full-tensor ODE check of G2718 exact conservation cancellation."""
import numpy as np
from scipy.integrate import solve_ivp,quad_vec
rng=np.random.default_rng(2719)
def stf(X):return X-np.trace(X)/3*np.eye(3)
def check(q,t):
    s=np.log(t);L=q@q;k=np.sqrt(L);n=q/k;H=stf(np.outer(q,q))
    B=stf(rng.normal(size=(3,3)));B=(B+B.T)/2
    C=stf(rng.normal(size=(3,3)));C=(C+C.T)/2
    def S(u):return B*(1-np.cos(7*u))+C*(1-np.cos(43*u))
    def D(X):return stf(np.outer(q,X@q)+np.outer(X@q,q))
    def rhs(u,y):
        U=y[:9].reshape(3,3);Ud=y[9:18].reshape(3,3);r=y[18];J=y[19:]
        return np.r_[Ud.ravel(),(-2*Ud-(2+3*L)*U+1.5*D(U)-18*np.exp(-2*u)*S(u)).ravel(),-q@J,3*S(u)@q+r*q]
    z=solve_ivp(rhs,[0,s],np.zeros(22),dense_output=True,method='DOP853',rtol=2.3e-14,atol=1e-16)
    U=z.y[:9,-1].reshape(3,3);Ud=z.y[9:18,-1].reshape(3,3);r=z.y[18,-1];J=z.y[19:,-1]
    R=H*(3/t**2*r-q@U@q/2)/(1+L)+(D(Ud)+6/t**2*stf(np.outer(q,J)+np.outer(J,q)))/(4+3*L)-H*(q@Ud@q/2+3/t**2*q@J)/((1+L)*(4+3*L))
    def integrand(u):
        d=s-u;X=S(u);r=z.sol(u)[18];xs=1.5*(n@X@n)*stf(np.outer(n,n));v=X@n-n*(n@X@n);xv=np.outer(n,v)+np.outer(v,n)
        def K(c):
            w=np.sqrt(1+c*L)
            return np.exp(-2*s)-np.exp(-s-u)*(np.cos(w*d)-np.sin(w*d)/w)
        return 18*(L/(3*(1+L))*K(1)*xs+L/(4+3*L)*K(1.5)*xv)+3*H/(1+L)*(np.exp(-2*s)-2*np.exp(-s-u)*np.cos(np.sqrt(1+L)*d))*r
    out,e=quad_vec(integrand,0,s,epsabs=1e-13,epsrel=1e-12)
    return np.max(abs(out-R))
err=max(check(rng.normal(size=3)*rng.uniform(.1,35),rng.uniform(1.001,1.06)) for i in range(100))
assert err<1e-12
print('100 full-tensor ODE cancellation max absolute discrepancy',err)
# Polarized pair stress conservation exact on each ordered symmetrized pair.
def pair(p,k,e,f,s):
    def fields(q,v):
        w=np.sqrt(3)*np.linalg.norm(q);E=np.cos(w*s)*v
        B=-1j*np.cross(q,v)*np.sin(w*s)/np.linalg.norm(q)
        Ed=-w*np.sin(w*s)*v;Bd=-1j*np.sqrt(3)*np.cross(q,v)*np.cos(w*s)
        return E,B,Ed,Bd
    A,B,Ad,Bd=fields(p,e);C,D,Cd,Dd=fields(k,f)
    r=(A@C+B@D)/2;rd=(Ad@C+A@Cd+Bd@D+B@Dd)/2
    J=1j*np.sqrt(3)/2*(np.cross(A,D)+np.cross(C,B))
    Jd=1j*np.sqrt(3)/2*(np.cross(Ad,D)+np.cross(A,Dd)+np.cross(Cd,B)+np.cross(C,Bd))
    T=r*np.eye(3)-(np.outer(A,C)+np.outer(C,A)+np.outer(B,D)+np.outer(D,B))/2
    return max(abs(rd+(p+k)@J),np.max(abs(Jd-3*T@(p+k))))
err=0.
for _ in range(100):
    p,k=rng.normal(size=(2,3));e,f=rng.normal(size=(2,3));e-=p*(p@e)/(p@p);f-=k*(k@f)/(k@k)
    err=max(err,pair(p,k,e,f,rng.uniform(0,.06)))
assert err<1e-12
print('100 polarized pair conservation checks max',err)
