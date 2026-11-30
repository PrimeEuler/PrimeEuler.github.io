import sympy as s
from math import factorial
# Closed ground-to-n multipole expression from normalized KS moments.
def Y(n,l):
 p=n-l-1; a=2*l+1; beta=s.Rational(n+1,n); lam=s.Rational(2,n)
 # angular-normalized radial result: ground norm 2, excited R normalization
 # u_n=1/n sqrt(p!/(p+a)!) (lambda*r)^(l+1) exp(-r/n) L
 I=s.factorial(p+a)/s.factorial(p)*(beta-lam)**p/beta**(p+a+1)
 return s.simplify(2/s.Integer(n)*s.sqrt(s.factorial(p)/s.factorial(p+a))*lam**(l+1)*I*((p+a+1)/beta-p/(beta-lam)))
for n in range(3,9):
 d,q=Y(n,1),Y(n,2)
 ratio=s.simplify(q*q/d**2)
 expected=s.Rational(16)*n*n*(n*n-4)/(n*n-1)**2 # check below
 print('n',n,'dipole',d,'quadrupole',q,'ratio',ratio,'numeric',float(ratio))
# physical spherical tensor C_lq = sqrt(4pi/(2l+1)) Y_lq, ground row.
# sum_q |<nlm|r^l C_lq|100>|^2 = Y^2/(2l+1) per m, or Y^2 over m,q.
# compare quarter ladder using rationalized similarity basis; rank of commutator unchanged.
for L in range(1,16,2):
 j=s.Rational(L,4); M=s.diag(*[-j+s.Rational(i,2) for i in range(L+1)])
 P=s.zeros(L+1); D=s.zeros(L+1)
 for i in range(L-1):
  P[i+2,i]=1; D[i,i+2]=s.Rational((L-i)*(i+2),4)
 C=M*M+(P*D+D*P)/2; Q=3*M*M-C
 A=Q
 for _ in range(3):A=P*A-A*P
 print('quarter',L,'dimension',L+1,'triple_rank',A.rank(),'casimir_rank',(C*P-P*C).rank())
from sympy.physics.hydrogen import R_nl
r=s.symbols('r',positive=True)
for n in range(3,9):
 d,q=Y(n,1),Y(n,2)
 f=s.Rational(16)*n*n*(n*n-4)/(n*n-1)**2
 assert s.simplify(q*q/d**2-f)==0
 for l in (1,2):
  assert s.simplify(Y(n,l)-s.integrate(R_nl(1,0,r)*R_nl(n,l,r)*r**(l+2),(r,0,s.oo)))==0
 print('tensor',n,'STF/vector',s.simplify(2*f/5),'flat radial ratio',f/4)
n=s.symbols('n',positive=True); f=16*n*n*(n*n-4)/(n*n-1)**2
print('limit',s.limit(f,n,s.oo),'deficit',s.factor(16-f),'derivative',s.factor(s.diff(f,n)))
print('PASS 12 physical radial integrals, 6 exact ratio checks')
