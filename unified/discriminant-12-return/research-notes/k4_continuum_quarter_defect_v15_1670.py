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
for N in (96,192):
 S=gram([(1,0),(2,0),(3,0)],1,N)
 A=gram([(2,1),(3,1)],0,N); B=gram([(2,1),(3,1)],2,N)
 D=(A-B)/3
 print('nodes',N,'scalar gram',S,'eigen',np.linalg.eigvalsh(S),sep='\n',flush=True)
 print('antisymmetric coefficient',D,'eigen',np.linalg.eigvalsh(D),'det',np.linalg.det(D),sep='\n',flush=True)
 print('commutator Hermitian spectrum',np.linalg.eigvalsh(np.kron(D,np.array([[0,1j,0],[-1j,0,0],[0,0,0]]))),flush=True)
import sympy as s
for L in range(1,16,2):
 M=s.diag(*[-s.Rational(L,4)+s.Rational(i,2) for i in range(L+1)])
 P=s.zeros(L+1)
 for i in range(L-1):P[i+2,i]=s.sqrt(s.Rational((L-i)*(i+2),4))
 defect=P*P.T-P.T*P-2*M
 c=s.Rational(L+1,4)
 assert defect.rank()==2 and defect.eigenvals().get(c)==1 and defect.eigenvals().get(-c)==1
 print('quarter',L,'rank',defect.rank(),'nonzero eigenvalues',-c,c)
