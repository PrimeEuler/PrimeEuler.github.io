import sympy as s
import mpmath as m
x=s.symbols('x',positive=True)
z=s.sqrt(x*x-1)
P=(x-z)/2
assert s.simplify(s.diff(P,x)+P/z)==0
assert s.simplify(s.diff(P,x,2)-P*(x+z)/z**3)==0
# B/P = P/(sqrt(x P)+1/2); Q/P=(B/P)^2
# normalized derivative tests, high precision
m.mp.dps=60
for N in [2,3,4,8,16,32,128,1024]:
 X=m.mpf(N)**2; Z=m.sqrt(X*X-1); p=1/(2*(X+Z)); w=p/(m.sqrt(X*p)+m.mpf('.5')); b=p*w; q=p*w*w
 f=p/Z; t=p*(X+Z)/Z**3
 print(N, 'force',m.nstr(f/(4*b),16),'tide',m.nstr(t/(32*q),16),'closure',m.nstr(p*t/(2*f*f),16))
 assert abs(b*b-p*q)<m.mpf('1e-58')
# effective inverse-radius coordinate rho=1/(4P)
assert s.simplify((x+z)/2-1/(4*P))==0
print('3 symbolic assertions, 8 high precision rank-one checks')
# An exact derivative coordinate selected by the mixed term.
w=P/(s.sqrt(x*P)+s.Rational(1,2))
# use P as independent coordinate: x=P+1/(4P)
p=s.symbols('p',positive=True)
w0=p/(s.sqrt(p*p+s.Rational(1,4))+s.Rational(1,2))
# force-matched coordinate y: dp/dy=-4 p*w0
# exact tide d²p/dy²=16 (p*w0)' (p*w0), normalized to 32 p*w0²
ratio=s.simplify((w0+p*s.diff(w0,p))/(2*w0))
assert s.simplify(ratio-(s.Rational(1,2)+1/(4*s.sqrt(p*p+s.Rational(1,4)))))==0
# inverse P coordinate gives exact derivative closure but not B/Q
print('force-matched tidal ratio:',ratio)
for N in [2,4,16]:
 X=m.mpf(N)**2; p0=1/(2*(X+m.sqrt(X*X-1)))
 print('force-coordinate',N,m.nstr(m.mpf('.5')+1/(4*m.sqrt(p0*p0+m.mpf('.25'))),16))
