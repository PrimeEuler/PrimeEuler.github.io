import sympy as s
import numpy as np
x,R,h,L,c=s.symbols('x R h L c',positive=True)
N=1/s.cosh(x/R)
Ng=1/s.cosh(2*x/R)
assert s.simplify(Ng.rewrite(s.exp)-(N**2/(2-N**2)).rewrite(s.exp))==0
assert s.simplify(s.diff(N,x,2).subs(x,0)+1/R**2)==0
assert s.simplify(s.diff(Ng,x,2).subs(x,0)+4/R**2)==0
# conditional static radial metric: signed Riemann component N''/N
K=s.simplify(s.diff(N,x,2)/N)
assert s.simplify(K-(2*s.tanh(x/R)**2-1)/R**2)==0
assert s.simplify(s.diff(Ng,x,2)/Ng-(2*s.tanh(2*x/R)**2-1)*4/R**2)==0
# Physical matched radius when h=1/2 and label 4n
n=s.symbols('n',positive=True)
assert s.simplify(L*s.sqrt(4*n)/2-L*s.sqrt(n))==0
# matched physical radius and matched factor station require scaling both labels
A,B=s.symbols('A B',positive=True)
assert s.simplify(h*A*B*h-(h/2*2*A)*(h/2*2*B))==0
# finite distance ratio of the coasting boosted tidal comparator
assert s.simplify(s.sinh(2*x)**2/s.sinh(x)**2-4*s.cosh(x)**2)==0
xs=np.linspace(.001,2,2000)
ns=1/np.cosh(xs); ng=1/np.cosh(2*xs)
err=np.max(np.abs(ng-ns**2/(2-ns**2)))
assert err<1e-12
print('PASS: 8 symbolic identities; 2000 clock-ratio numerical controls; max residual',err)
for z in [.1,.25,.5,1.]:
 print(z,1/np.cosh(z),1/np.cosh(2*z),4*np.cosh(z)**2)
