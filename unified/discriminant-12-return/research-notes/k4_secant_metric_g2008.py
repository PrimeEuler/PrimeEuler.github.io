import sympy as s
from fractions import Fraction as Q
n,N,R,rho,x,h=s.symbols('n N R rho x h',positive=True)
chi=s.symbols('chi',real=True)
X=n/2-N/(2*n); D=n/2+N/(2*n)
checks=[s.simplify(D**2-X**2-N),s.simplify(X.subs(n,n+1)-X-s.Rational(1,2)-N/(2*n*(n+1))),s.simplify(2*s.diff(X,n)-1-N/n**2),s.simplify((N+1)**2-4*N-(N-1)**2),s.simplify(s.diff(rho*s.sinh(chi),chi)-rho*s.cosh(chi)),s.simplify(s.diff(s.atan(s.sinh(chi)),chi)-1/s.cosh(chi))]
assert all(v==0 for v in checks),checks
count=0
for N0 in range(2,129):
 for j in range(1,N0+1):
  p=Q(j); k=Q(N0,j); d=(p+k)/2; xx=(p-k)/2
  assert d*d-xx*xx==N0
  assert xx==p/2-Q(N0,2*j)
  if j<N0: assert Q(j+1,2)-Q(N0,2*(j+1))-xx==Q(1,2)+Q(N0,2*j*(j+1))
  count+=1
F=1+x*x/rho**2; a=s.symbols('a',real=True); A=F**a
Phi=s.diff(A,x)/(2*A)
rad=s.simplify(F*Phi/x-s.diff(F,x)/(2*x))
assert s.simplify(rad-(a-1)/rho**2)==0
P=s.simplify(F*(s.diff(Phi,x)+Phi**2)+s.diff(F,x)*Phi/2)
Q0=s.simplify(F*Phi/x); S0=-s.diff(F,x)/(2*x); U=(1-F)/x**2
assert all(s.simplify(v)==0 for v in [(P+S0).subs(a,1),(Q0+U).subs(a,1),rad.subs(a,1)])
assert s.simplify(rad.subs(a,-1)+2/rho**2)==0
print('6 map symbolic checks; exact mesh cases:',count)
print('5 metric symbolic checks; radial stiffness:',rad)
for aa in [-1,0,1]:
 print('exponent',aa,'A at x/rho=2:',5.**aa,'F=5, AB=',5.**(aa-1),'radial stiffness*rho^2=',aa-1)
