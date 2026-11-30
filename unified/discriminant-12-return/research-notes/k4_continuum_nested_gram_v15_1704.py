import mpmath as m
m.mp.dps=25
# u_nl polynomial coefficients in r, a0=1
def overlap(n,l,L,k):
 p=n-l-1; a=2*l+1; beta=1/m.mpf(n); eta=-1/k
 C=2**L*m.exp(-m.pi*eta/2)*abs(m.gamma(L+1+1j*eta))/m.factorial(2*L+1)
 norm=2/m.mpf(n)**2*m.sqrt(m.factorial(p)/m.factorial(n+l))*(2*beta)**l
 z=2j*k/(beta+1j*k); aa=L+1-1j*eta; c=2*L+2
 total=0
 for t in range(p+1):
  j=l+L+3+t
  coeff=(-1)**t*m.binomial(p+a,p-t)*(2*beta)**t/m.factorial(t)
  total+=coeff*m.re(m.factorial(j)/(beta+1j*k)**(j+1)*(1-z)**(-aa)*m.hyp2f1(aa,c-j-1,c,z/(z-1)))
 return norm*m.sqrt(2/m.pi)*C*k**(L+1)*total

def integ(n,l,N,J,L):
 return m.quad(lambda k:overlap(n,l,L,k)*overlap(N,J,L,k),[0,.01,.1,.3,1,3,10,30,m.inf])
import numpy as np
from scipy.special import roots_legendre

def gram(states,L,N):
 x,w=roots_legendre(N); t=(x+1)/2; k=t/(1-t); w=w/2/(1-t)**2
 V=np.array([[float(overlap(n,l,L,m.mpf(float(v)))) for v in k] for n,l in states]);return (V*w)@V.T
np.set_printoptions(precision=10)
states=[(1,0),(2,0),(3,0),(3,2)]
G=gram(states,1,192); G0=gram(states,1,96)
print('G',G,'resolution',np.max(abs(G-G0)),sep='\n')
e,U=np.linalg.eigh(G); S=(U*np.sqrt(e))@U.T
print('eigenvalues',e,'sqrt',S,'sqrt residual',np.max(abs(S@S-G)),sep='\n')
mask=np.array([n for n,l in states]); local=G*(mask[:,None]==mask[None,:]); print('local relative error',np.linalg.norm(G-local)/np.linalg.norm(G))
C=G/np.sqrt(np.outer(G.diagonal(),G.diagonal())); print('correlation',C)
E=np.diag([-1/(2*n*n) for n,l in states]); print('energy commutator norm',np.linalg.norm(E@G-G@E))
# Exact geometric ambiguity even under fixed diagonal and positive definiteness: normalize then convex blend with identity.
for t in (0,.5,1):
 H=(1-t)*np.diag(G.diagonal())+t*G
 print('t',t,'min eig',np.linalg.eigvalsh(H)[0],'offdiag 1s3d',H[0,3])
assert e[0]>0 and np.max(abs(S@S-G))<1e-12
R=np.linalg.cholesky(G).T
print('nested factor R',R,'residual',np.max(abs(R.T@R-G)),sep='\n')
print('innovation norm squared',R.diagonal()**2,'innovation fraction',R.diagonal()**2/G.diagonal())
