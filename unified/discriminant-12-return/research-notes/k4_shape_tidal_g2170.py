import sympy as s
import mpmath as m
u,v,x=s.symbols('u v x',positive=True)
E=s.Matrix([[s.Rational(1,2),1/s.sqrt(2),0],[-s.Rational(1,2),0,1/s.sqrt(2)],[s.Rational(1,2),-1/s.sqrt(2),0],[-s.Rational(1,2),0,-1/s.sqrt(2)]])
assert E.T*E==s.eye(3) and E.T*s.ones(4,1)==s.zeros(3,1)
H=s.simplify(E.T*s.diag(u,v,u,v)*E/4)
assert H==s.diag((u+v)/8,u/4,v/4)
assert s.simplify(H-s.trace(H)*s.eye(3)/3)==s.diag(0,(u-v)/8,(v-u)/8)
J=s.Matrix([[3/s.sqrt(12),0,0],[-1/s.sqrt(12),1/s.sqrt(2),1/s.sqrt(6)],[-1/s.sqrt(12),-1/s.sqrt(2),1/s.sqrt(6)],[-1/s.sqrt(12),0,-2/s.sqrt(6)]])
assert s.simplify(J.T*J)==s.eye(3)
H1=s.simplify(J.T*s.diag(u,v,v,v)*J/4)
assert s.simplify(H1-s.trace(H1)*s.eye(3)/3)==(u-v)*s.diag(2,-1,-1)/16
z=s.sqrt(x*x-1); P=(x-z)/2
L=s.diff(P,x,2)+2*s.diff(P,x)/x
assert s.simplify(L-1/(2*z**3)+(x-z)/(x*z))==0
assert s.simplify(s.diff(P,x,2)/(-s.diff(P,x)/x)-x*(x+z)/z**2)==0
m.mp.dps=60
for N in [2,3,4,8,16,32,128]:
 X=m.mpf(N)**2; Z=m.sqrt(X*X-1); p=1/(2*(X+Z)); f=p/Z; t=1/(2*Z**3); trace=t-2*f/X
 assert trace>0
 print(N,'radial/transverse',m.nstr(t*X/f,16),'trace/radial',m.nstr(trace/t,16),'x^5 trace',m.nstr(X**5*trace,16))
print('7 symbolic assertions, 7 positive trace controls')
