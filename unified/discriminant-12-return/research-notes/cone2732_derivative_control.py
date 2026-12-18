"""Independent full-tensor ODE control of differentiated screen identity."""
import numpy as np
from scipy.integrate import solve_ivp,quad_vec,quad
from fractions import Fraction as F
from cone2728_derivative_tail import moments
from cone2723_piecewise_remainder import sup_log
def stf(X):return X-np.trace(X)/3*np.eye(3)
rng=np.random.default_rng(2732)
def check(q,t):
    s=np.log(t);L=q@q;k=np.sqrt(L);n=q/k;H=stf(np.outer(q,q))
    A=stf(rng.normal(size=(3,3)));A=(A+A.T)/2
    B=stf(rng.normal(size=(3,3)));B=(B+B.T)/2
    def S(u):return A*(1-np.cos(7*u))+B*(1-np.cos(43*u))
    def D(X):return stf(np.outer(q,X@q)+np.outer(X@q,q))
    def rhs(u,y):
        U=y[:9].reshape(3,3);Ud=y[9:18].reshape(3,3);r=y[18];J=y[19:]
        return np.r_[Ud.ravel(),(-2*Ud-(2+3*L)*U+1.5*D(U)-18*np.exp(-2*u)*S(u)).ravel(),-q@J,3*S(u)@q+r*q]
    z=solve_ivp(rhs,[0,s],np.zeros(22),dense_output=True,method='DOP853',rtol=2.3e-14,atol=1e-16)
    U=z.y[:9,-1].reshape(3,3);Ud=z.y[9:18,-1].reshape(3,3);r=z.y[18,-1];J=z.y[19:,-1]
    v=rhs(s,z.y[:,-1]);Udd=v[9:18].reshape(3,3);rd=v[18];Jd=v[19:]
    A1=Ud-2*U;A2=Udd-2*Ud;B1=Jd-4*J
    X=H*(3/t**2*(rd-4*r)-q@A1@q/2)/(1+L)+(D(A2)+6/t**2*stf(np.outer(q,B1)+np.outer(B1,q)))/(4+3*L)-H*(q@A2@q/2+3/t**2*q@B1)/((1+L)*(4+3*L))
    def integrand(u):
        d=s-u;X=S(u);r=z.sol(u)[18];xs=1.5*(n@X@n)*stf(np.outer(n,n));v=X@n-n*(n@X@n);xv=np.outer(n,v)+np.outer(v,n)
        def Kd(c):
            w=np.sqrt(1+c*L)
            K=np.exp(-2*s)-np.exp(-s-u)*(np.cos(w*d)-np.sin(w*d)/w)
            return -4*K+np.exp(-s-u)*(2+c*L)*np.sin(w*d)/w
        w=np.sqrt(1+L)
        return 18*(L/(3*(1+L))*Kd(1)*xs+L/(4+3*L)*Kd(1.5)*xv)+3*H/(1+L)*np.exp(-s-u)*(-4*np.exp(-d)+6*np.cos(w*d)+2*w*np.sin(w*d))*r
    out,e=quad_vec(integrand,0,s,epsabs=1e-13,epsrel=1e-12)
    out-=3*H/(1+L)*np.exp(-2*s)*r
    return np.max(abs(out-X))*1.5/t**2
def check_majorants():
    err=0.
    for _ in range(100):
        j=int(rng.integers(1,600));t=1+F(int(rng.integers(1,61)),1000)
        s=sup_log(t);k=F(j,2);k2=k*k;o2=3*k2;g2=2+F(3,2)*k2;w2=1+k2
        S=F(0);R=F(0)
        C=2+F(5,4)*k;A=12+2*k;B=4+2*w2;G=3*w2
        for a,b,c,d,e,f,g,h,i in moments(8):
            a,b,c,d,e,f,g,h,i=a*s,b*s**3,c*s**3,d*s**5,e*s**5,f*s*s,g*s**6,h*s**7,i*s**4
            S+=4*min(4*a,o2*b,g2*c,o2*g2*d/4)
            S+=min(2*C*a,C*o2*b/2,2*g2*f,g2*o2*i/2)
            R+=min(4*A*a,A*o2**2*e/24,4*(2*a+B*f+G*c),o2**2*(2*e+B*g+G*h)/24)
        sf=float(s);gf=float(g2);of=float(o2)
        S0=quad(lambda u:(4*min(2,gf*(sf-u)**2/2)+min(float(C),gf*(sf-u)))*min(2,of*u*u/2),0,sf,epsabs=1e-10,limit=150)[0]
        R0=quad(lambda u:min(float(A),2+float(B)*(sf-u)+float(G)*(sf-u)**2)*min(4,of**2*u**4/24),0,sf,epsabs=1e-10,limit=150)[0]
        assert S0<=float(S)+1e-8 and R0<=float(R)+1e-8
        err=max(err,S0-float(S),R0-float(R))
    return err
if __name__=='__main__':
    errs=[check(rng.normal(size=3)*rng.uniform(.1,35),rng.uniform(1.001,1.06)) for _ in range(100)]
    assert max(errs)<2e-12
    print('100 full-tensor differentiated ODE controls max absolute',max(errs),flush=True)
    print('100 positive derivative-envelope integration controls max excess',check_majorants(),flush=True)
