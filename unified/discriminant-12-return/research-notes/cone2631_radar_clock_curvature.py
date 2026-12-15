import numpy as np
from scipy.integrate import quad, solve_ivp
from itertools import product
from pathlib import Path
from hashlib import sha256
I=np.eye(3)
# c=1; static metric g=-N²dt²+L² N^(2b)(deta²+sinh²eta dOmega²).
# Regular Cartesian optical coordinates x=L sinh(eta) n.
def metric(x,L,b):
    r2=x@x; N2=1/(1+r2/L**2)
    g=np.zeros((4,4),dtype=x.dtype); g[0,0]=-N2
    g[1:,1:]=N2**b*(I-np.outer(x,x)/(L**2+r2))
    return g

def conn(x,L,b):
    g=metric(x,L,b); dg=np.zeros((4,4,4))
    for k in range(3): dg[k+1]=metric(x.astype(complex)+1j*1e-25*I[k],L,b).imag/1e-25
    return .5*np.einsum('ad,bdc->abc',np.linalg.inv(g),dg+dg.transpose(2,1,0)-dg.transpose(1,0,2))

def curvature(x,L,b):
    g=metric(x,L,b); G=conn(x,L,b); dG=np.zeros((4,4,4,4)); h=L*1e-5
    for k in range(3): dG[k+1]=(conn(x+h*I[k],L,b)-conn(x-h*I[k],L,b))/(2*h)
    R=dG.transpose(1,2,0,3)-dG.transpose(1,2,3,0)+np.einsum('ace,edb->abcd',G,G)-np.einsum('ade,ecb->abcd',G,G)
    # x along first axis, so normalized coordinate tetrad diagonal.
    e=np.diag(1/np.sqrt(abs(np.diag(g))))
    return np.einsum('ae,ebcd,ai,bj,ck,dl->ijkl',g,R,e,e,e,e)

worst=0.; raderr=0.; accerr=0.; nullerr=0.; count=0
for L,b,beta in product([.5,1.,3.],[0.,.25,.5,.75,1.],[0.,.1,.25,.5,.75,.9]):
    N=np.sqrt(1-beta**2); eta=np.arctanh(beta); den=L**2*N**(2*b); x=np.array([L*np.sinh(eta),0.,0.]); R=curvature(x,L,b)
    E=np.diag([((2-b)*beta**2-1)/den,-(1-b*beta**2)/den,-(1-b*beta**2)/den]); kr=(b*(1+N*N)-1)/den; kt=(-1+2*b-b*b*beta**2)/den
    target=np.zeros((4,4,4,4))
    for i in range(1,4):
        target[i,0,i,0]=target[0,i,0,i]=E[i-1,i-1]; target[0,i,i,0]=target[i,0,0,i]=-E[i-1,i-1]
        for j in range(i+1,4):
            v=kr if i==1 else kt
            target[i,j,i,j]=target[j,i,j,i]=v; target[i,j,j,i]=target[j,i,i,j]=-v
    worst=max(worst,L*L*np.max(abs(R-target))); count+=1
    if beta==0: continue
    # Independently integrate coordinate radial null geodesic, affine parameter.
    def rhs(s,y):
        X=np.array([y[1],0.,0.]); G=conn(X,L,b); V=np.array([y[2],y[3],0.,0.]); A=-np.einsum('abc,b,c->a',G,V,V)
        return [y[2],y[3],A[0],A[1]]
    def hit(s,y): return y[1]-x[0]
    hit.terminal=True; hit.direction=1
    sol=solve_ivp(rhs,[0,20*L],[0.,0.,1.,1.],events=hit,rtol=2e-11,atol=2e-12,method='DOP853'); assert sol.success and len(sol.t_events[0])==1
    y=sol.y_events[0][0]; d=L*quad(lambda z: np.cosh(z)**(1-b),0,eta,epsabs=1e-12)[0]
    raderr=max(raderr,abs(y[0]-d)/L)
    v=np.array([y[2],y[3],0.,0.]); g=metric(x,L,b); nullerr=max(nullerr,abs(v@g@v))
    G=conn(x,L,b); a=np.sqrt(g[1,1])*G[1,0,0]/N**2
    accerr=max(accerr,L*abs(a+beta/(L*N**b)))
    if b==0: assert abs(abs(a)*d-beta**2/N)<1e-11
    if b==1: assert abs(abs(a)*d-beta*eta/N)<1e-11
assert max(worst,raderr,accerr,nullerr)<1e-7
print('curvature controls',count,'max dimensionless component error',worst)
print('null rays',count*5//6,'radar error',raderr,'null error',nullerr,'acceleration error',accerr)
for beta in [.1,.25,.5,.75,.9,.95]:
    N=np.sqrt(1-beta**2); eta=np.arctanh(beta)
    print('beta',beta,'N',N,'hyperbolic',beta**2/N,'deSitter',beta*eta/N,'flat orbit',beta**2/N**2,'Rindler',-np.log(N)/N)
# Same-clock nodes, normalized observables. b=0 and b=1 differ monotonically.
for beta in np.linspace(.001,.999,999):
    N=np.sqrt(1-beta**2); eta=np.arctanh(beta)
    assert beta**2/N < beta*eta/N < beta**2/N**2
print('999 strict ordering checks passed')
print('sha256',sha256(Path(__file__).read_bytes()).hexdigest())
