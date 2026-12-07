import sympy as s
j,m=s.symbols('j m', real=True)
C=j*(j+1); R=C-m*m
up=R-m; dn=R+m
assert s.expand((up+dn)/2-R)==0
assert s.expand((dn-up)/2-m)==0
# Symmetric and antisymmetric amplitudes: Gram of two weighted transition vectors.
# Normalized off-diagonal correlation is -m/R (choice of relative sign).
G=s.Matrix([[R,-m],[-m,R]])
assert s.simplify(G.det()-up*dn)==0
assert s.simplify((R-m*m/R)/R-(1-(m/R)**2))==0
# Magic-angle condition m^2=C/3 implies R=2m^2.
assert s.simplify((m/R).subs(j*(j+1),3*m*m)-1/(2*m))==0
hits=[]; count=0
for n in range(1,129):
 J=s.Rational(n,2)
 for k in range(-n,n+1,2):
  M=s.Rational(k,2); r=J*(J+1)-M*M
  eta=abs(M)/r
  assert 0<=eta<=1
  assert (eta==1)==(abs(M)==J)
  if eta==s.Rational(1,2): hits.append((n,k))
  count+=1
print('stations',count,'half-correlation hits',hits)
# Prove no half-correlation: n(n+2)-k^2=4|k| => (|k|+2)^2-(n+1)^2=3
# Positive factorization 3=1*3 forces |k|+2=2,n+1=1, excluded j>0.
assert not hits
x,k=s.symbols('x k',integer=True)
assert s.expand((k+2)**2-(x+1)**2-(3-(x*(x+2)-k*k-4*k)))==0
x,k=2,1
for t in range(5):
 J=s.Rational(x-1,2); M=s.Rational(k,2); r=J*(J+1)-M*M
 assert 3*M*M==J*(J+1)
 assert abs(M)/r==s.Rational(1,k)
 print('magic',J,M,'eta',s.Rational(1,k),'reaction',s.Rational(1,k*k))
 x,k=2*x+3*k,x+2*k
print('PASS')
