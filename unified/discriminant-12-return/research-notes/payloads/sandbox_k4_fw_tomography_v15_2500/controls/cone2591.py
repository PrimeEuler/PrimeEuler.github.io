"""Full-ray optical/gyro comparator in the existing synthetic metric."""
from pathlib import Path
from hashlib import sha256
import numpy as np
from scipy.integrate import solve_ivp
from numpy.polynomial.legendre import leggauss
parent=Path(__file__).with_name('cone2587.py')
assert sha256(parent.read_bytes()).hexdigest()=='dca5db173ccf33cacd376f46135961b8e6665ded05ff24a7662f9a6ad45e93c9'
exec(compile(parent.read_text().split('# Algebraic tests')[0],str(parent),'exec'))
M=MB+MR; R0=curvature(M,E)
d2=np.zeros((4,4,4,4))
for k in range(3): d2[k+1]=metric(I[k],M,E)[1]
dH=d2+d2.transpose(0,3,2,1)-d2.transpose(0,2,1,3)

def geom(x):
    g,dg=metric(x,M,E); inv=np.linalg.inv(g); G=connection(g,dg)
    dG=.5*np.einsum('ad,ebdc->eabc',inv,dH)-np.einsum('ap,epq,qbc->eabc',inv,dg,G)
    R=dG.transpose(1,2,0,3)-dG.transpose(1,2,3,0)+np.einsum('ace,edb->abcd',G,G)-np.einsum('ade,ecb->abcd',G,G)
    return g,G,np.einsum('ae,ebcd->abcd',g,R)
assert np.max(abs(geom(np.zeros(3))[2]-R0))<1e-14
# Independent central finite differences of Christoffels away from origin.
x=np.array([.03,-.04,.02]); g,G,R=geom(x); fd=np.zeros((4,4,4,4)); h=1e-5
for k in range(3):
    fd[k+1]=(connection(*metric(x+h*I[k],M,E))-connection(*metric(x-h*I[k],M,E)))/(2*h)
Rf=fd.transpose(1,2,0,3)-fd.transpose(1,2,3,0)+np.einsum('ace,edb->abcd',G,G)-np.einsum('ade,ecb->abcd',G,G)
fd_error=np.max(abs(R-np.einsum('ae,ebcd->abcd',g,Rf)))
assert fd_error<1e-9
checks=[]
def ray(L,k,sg):
    a,b=(k+1)%3,(k+2)%3
    y0=np.r_[np.zeros(4),1.,sg*I[k],np.eye(4)[:,[a+1,b+1]].ravel(),np.zeros(4),np.eye(2).ravel()]
    def rhs(s,y):
        x=y[:4]; l=y[4:8]; S=y[8:16].reshape(4,2); d=y[16:20].reshape(2,2); p=y[20:24].reshape(2,2)
        g,G,R=geom(x[1:]); C=np.einsum('abc,b->ac',G,l)
        O=np.einsum('am bn,aA,bB,m,n->AB',R,S,S,l,l)
        return np.r_[L*l,-L*C@l,(-L*C@S).ravel(),p.ravel(),(-L*L*O@d).ravel()]
    sol=solve_ivp(rhs,[0,1],y0,method='DOP853',rtol=2e-12,atol=2e-14)
    assert sol.success
    y=sol.y[:,-1]; g,G,R=geom(y[1:4]); l=y[4:8]; S=y[8:16].reshape(4,2); d=y[16:20].reshape(2,2)
    checks.append(max(abs(l@g@l),np.max(abs(S.T@g@l)),np.max(abs(S.T@g@S-np.eye(2)))))
    assert np.linalg.det(d)>0
    return np.array([(d[0,0]-d[1,1])/2,(d[0,1]+d[1,0])/2,np.linalg.slogdet(d)[1]/2])
records={}
for L in [.12,.06,.03,.015]:
    obs=np.array([(ray(L,k,1)-ray(L,k,-1))/(2*L*L) for k in range(3)]).T
    O=reconstruct(*obs); records[L]=O
    print('full ray',L,'error',np.linalg.norm(O-M),'raw closure',sum(obs[1]))
print('curvature FD error',fd_error,'ray checks',len(checks),'max null/screen residual',max(checks))
# Under spatial inversion in stationary quadratic jets, odd response is even in affine length: test observed scaling, not assume for generic metric.
for L in [.12,.06,.03]:
    ex=(4*records[L/2]-records[L])/3
    print('optical Richardson',L,'error',np.linalg.norm(ex-M))
G0,_=response(.04,.06,M,E); G1,_=response(.02,.06,M,E); G=(4*G1-G0)/3
O=(4*records[.03]-records[.06])/3
print('full optical vs gyro',np.linalg.norm(O-G),'gyro error',np.linalg.norm(G-M))
assert max(checks)<1e-9 and np.linalg.norm(O-G)<1e-6
# Exact temporal cross-filtering in the Born/time-only model: convolution commutativity.
z,w=leggauss(48); s=(z+1)/2; w=w/2; wo=w*6*s*(1-s); wg=w*2*np.sin(np.pi*s)**2
errs=[]
for D in [.05,.2,.8]:
    for L in [.03,.15,.6]:
        for f in [lambda t:np.cos(3*t),lambda t:np.exp(t/2),lambda t:t**5-2*t**2,lambda t:np.sin(17*t+2*t*t)]:
            t=.4+D*(s[:,None]-.5)+L*(s[None,:]-.5)
            val=wg@f(t)@wo; rev=wo@f(t.T)@wg; errs.append(abs(val-rev))
print('cross-window controls',len(errs),'max difference',max(errs))
print('sha256',sha256(Path(__file__).read_bytes()).hexdigest())
