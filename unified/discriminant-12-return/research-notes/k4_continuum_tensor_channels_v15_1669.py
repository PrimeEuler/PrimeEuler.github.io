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
for n in (3,4,5):
 v=integ(1,0,n,2,1)
 print('s-d',n,m.nstr(v,18),flush=True)
for n in (1,2,3):
 v=integ(n,0,n,0,1)
 print('s-s',n,m.nstr(v,18),'fraction',m.nstr(v/(n*n*(5*n*n+1)/2),12),flush=True)
for n in (2,3):
 a=integ(n,1,n,1,0); b=integ(n,1,n,1,2)
 print('p',n,'s',m.nstr(a,18),'d',m.nstr(b,18),'Czz m0',m.nstr(a/3+4*b/15,18),'Czz m1',m.nstr(b/5,18),'antisymmetric coefficient',m.nstr((a-b)/3,18),flush=True)
