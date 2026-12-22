"""Independent numerical Galerkin elasticity and deformed-face optical checks."""
import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
from itertools import product
import sympy as S
from cone2828_elastic_spatial import K0,Ed,Et,Eg,sag,h,D,L,Rd
rng=np.random.default_rng(2830)
d,b,j=5/8,5/24,5/4
R=8.;L0=5.;lam=mu=1.;mass=10.
I2=np.eye(2)
def fields(c):
    HH=np.array([[c[0],c[1]],[c[1],c[2]]]);F=np.array(c[3:5])
    return HH,F
def wmat(H):
    tr=np.trace(H);return d*(H-tr/2*I2)+b*tr*I2
def elastic(x,H,F):
    return -(R*R-x@x)*(wmat(H)@x+j*F)
def wjac(x,H,F):return 2*np.outer(wmat(H)@x+j*F,x)-(R*R-x@x)*wmat(H)
def galbasis(x):
    # 20 trial functions: Dirichlet envelope times degree<=3 monomials.
    q=x/R;en=1-q@q;G=-2*q/R
    vals=[];eps=[]
    for n in range(4):
        for a in range(n+1):
            b=n-a;poly=q[0]**a*q[1]**b
            dp=np.array([a*q[0]**(a-1)*q[1]**b if a else 0,
                         b*q[0]**a*q[1]**(b-1) if b else 0])/R
            for e in I2:
                vals.append(e*en*poly)
                J=np.outer(e,G*poly+en*dp)
                eps.append((J+J.T)/2)
    return np.array(vals),np.array(eps)
def galerkin(c):
    H,F=fields(c);K=np.zeros((20,20));rhs=np.zeros(20)
    zs,ws=leggauss(10)
    for z,w in zip(zs,ws):
        r=R*np.sqrt((1+z)/2);weight=np.pi*R*R*w/(2*32)
        for th in np.arange(32)*2*np.pi/32:
            x=r*np.array([np.cos(th),np.sin(th)])
            v,e=galbasis(x);tr=np.trace(e,axis1=1,axis2=2)
            em=-np.trace(H)/6*((x@x)*I2-np.outer(x,x))
            sig=2*mu*em+lam*np.trace(em)*I2
            K+=weight*(2*mu*np.einsum('aij,bij->ab',e,e)+lam*np.outer(tr,tr))
            rhs+=weight*(-mass*v@(H@x+F)-np.einsum('aij,ij->a',e,sig))
    a=np.linalg.solve(K,rhs)
    errors=[]
    for _ in range(24):
        x=rng.normal(size=2);x*=R*rng.random()/(np.linalg.norm(x)+1e-30)
        pred=a@galbasis(x)[0];want=elastic(x,H,F)
        errors.append(np.linalg.norm(pred-want)/max(1.,np.linalg.norm(want)))
    return max(errors),np.linalg.eigvalsh(K)[0]
def sagval(x,a):
    X,Y=x;return np.array([a[0]*X**3+a[1]*X*Y**2+a[2]*X**2*Y,a[3]*X**3])
def sagjac(x,a):
    X,Y=x;return np.array([[3*a[0]*X**2+a[1]*Y**2+2*a[2]*X*Y,2*a[1]*X*Y+a[2]*X**2],[3*a[3]*X**2,0.]])
def dmap(x,H,F,a):
    q=x@H@x;r=x@x
    return x+x*(F@x)-r*F/2+(2*x*q-r*(H@x))/6+elastic(x,H,F)+sagval(x,a)
def jmap(x,H,F,a):
    hx=H@x;q=x@hx;r=x@x
    return I2+I2*(F@x)+np.outer(x,F)-np.outer(F,x)+(2*I2*q+4*np.outer(x,hx)-2*np.outer(hx,x)-r*H)/6+wjac(x,H,F)+sagjac(x,a)
def invmap(z,H,F,a):
    x=z.copy()
    for i in range(12):
        dx=np.linalg.solve(jmap(x,H,F,a),dmap(x,H,F,a)-z);x-=dx
        if np.linalg.norm(dx)<1e-13:break
    assert np.linalg.norm(dmap(x,H,F,a)-z)<1e-10
    return x
def phi(x,H,F):return x@H@x/2+F@x
def shoot(o,ang,H,F,ell,fun):
    def rhs(s,z):
        x=z[:2];th=z[2];p=phi(x,H,F)
        return [np.cos(th),np.sin(th),-2*np.dot([-np.sin(th),np.cos(th)],H@x+F)/(1-4*p*p),np.sqrt((1-2*p)/(1+2*p))]
    margin=min(.2,ell/4)
    sol=solve_ivp(rhs,[0,ell+margin],[*o,ang,0.],rtol=1e-12,atol=1e-13,dense_output=True)
    assert sol.success
    l=brentq(lambda s:fun(sol.sol(s)[:2]),ell-margin,ell+margin,xtol=5e-15)
    return sol.sol(l),sol.sol
def mirror(o,ang,H,F,a,h,sgn,ell):
    z,sol=shoot(o,ang,H,F,ell,lambda z:(lambda x:x[0]-sgn*(x[1]**2/(4*h)-h))(invmap(z,H,F,a)))
    x=invmap(z[:2],H,F,a)
    n=np.linalg.solve(jmap(x,H,F,a).T,[1.,-sgn*x[1]/(2*h)])
    k=np.array([np.cos(z[2]),np.sin(z[2])]);kp=k-2*(k@n)*n/(n@n)
    return z[:2],np.arctan2(kp[1],kp[0]),z[3],sol
def trace(h,D,c):
    H,F=fields(c);sag=c[5:];zero=np.zeros(4)
    ss=np.array([L0,2*h*D]);ee=-ss
    o=dmap(ss,H,F,zero);k=jmap(ss,H,F,zero)@[-1.,0.]
    theta=np.arctan2(k[1],k[0]);p=h*(D*D-1);r=h*(D*D+1)
    pp=np.array([p,2*h*D]);vv=-pp/r;jv=np.array([-vv[1],vv[0]])
    P,th,t1,_=mirror(o,theta,H,F,sag,h,1,L0-p)
    Q,th2,t2,sol=mirror(P,th,H,F,sag,h,-1,2*r)
    margin=min(.2,r/4)
    fr=brentq(lambda s:vv@sol(s)[:2],r-margin,r+margin,xtol=5e-15)
    miss=jv@sol(fr)[:2]
    out,_=shoot(Q,th2,H,F,L0-p,lambda z:invmap(z,H,F,zero)[0]+L0)
    kout=np.array([np.cos(out[2]),np.sin(out[2])])
    axis=jmap(ee,H,F,zero)@[-1.,0.];axis/=np.linalg.norm(axis)
    angle=np.arctan2(axis[0]*kout[1]-axis[1]*kout[0],axis@kout)
    ef=dmap(ee,H,F,zero);yt=jmap(ee,H,F,zero)[:,1];yt/=np.linalg.norm(yt)
    dy=(out[:2]-ef)@yt*np.sqrt(1-2*phi(ef,H,F))
    delay=np.sqrt(1+2*phi(o,H,F))*(t1+t2+out[3])-(2*L0+4*h)
    return np.array([miss,angle,dy,delay])
if __name__=='__main__':
    # Weak-form numerical quadrature & basis solve independent of symbolic polynomial substitution.
    errors=[];mins=[]
    for _ in range(8):
        c=rng.normal(size=5);e,mn=galerkin(c);errors.append(e);mins.append(mn)
    print('Galerkin controls',len(errors),'relative displacement error',max(errors),'min energy eigenvalue',min(mins),flush=True)
    assert max(errors)<1e-10 and min(mins)>0
    K=(K0[:,:3]+S.Rational(5,8)*Ed+S.Rational(5,24)*Et).row_join(K0[:,3:]+S.Rational(5,4)*Eg).row_join(sag)
    fun=S.lambdify((h,D,L,Rd),K,'numpy')
    errors=[0.,0.];rels=[0.,0.];base=0.;count=0
    for fh,di in product((.25,.5),(1.2,-1.2,1.8,-1.8,2.5,-2.5)):
        base=max(base,np.max(abs(trace(fh,di,np.zeros(9)))))
        KK=fun(fh,di,L0,R)
        for _ in range(3):
            c=rng.normal(size=9);c/=np.linalg.norm(c);want=KK@c
            for i,ep in enumerate((1e-6,5e-7)):
                got=(trace(fh,di,ep*c)-trace(fh,di,-ep*c))/(2*ep)
                er=np.max(abs(got-want));errors[i]=max(errors[i],er)
                rels[i]=max(rels[i],er/max(1.,np.max(abs(want))))
            count+=1
    print('optical controls',count,'baseline',base,'absolute derivative errors',errors,'relative errors',rels,flush=True)
    assert base<1e-10 and rels[1]<1e-5
