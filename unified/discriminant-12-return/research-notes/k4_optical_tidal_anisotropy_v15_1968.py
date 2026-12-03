import sympy as s
import numpy as np
from scipy.integrate import solve_ivp
r,m,L=s.symbols('r m L',positive=True)
f=1-2*m/r-r*r/L**2
w=r/s.sqrt(f)
D=lambda a:f*s.diff(a,r)
kr=s.simplify(-D(D(w))/w);kt=s.simplify((1-D(w)**2)/w**2)
assert s.simplify(kt-kr-6*m*f/r**3)==0
assert s.simplify(D(w)-(1-3*m/r)/s.sqrt(f))==0
assert s.simplify(kr.subs(m,0)+1/L**2)==0
assert s.simplify(kt.subs(m,0)+1/L**2)==0
assert s.simplify((w**2*(kt-kr)).subs(r,3*m)-2)==0
assert s.simplify((w**2*kr).subs(r,3*m)+1)==0
assert s.simplify((w**2*kt).subs(r,3*m)-1)==0
print('7 symbolic checks PASS')
print('Kr=',s.expand(kr),'Kt=',s.expand(kt))
# independently integrate optical radius coordinate dr/ds=f, finite-difference w in s
err=0; count=0
for M in [0.,.1,.5,1.]:
 for R in [8.,20.,100.]:
  for x in [3.2,4.,5.,6.]:
   ff=lambda y:1-2*M/y-y*y/R**2
   if ff(x)<=.05:continue
   h=.001
   sol=solve_ivp(lambda t,y:[ff(y[0])],(-0.,2*h),[x],rtol=1e-12,atol=1e-14,dense_output=True)
   neg=solve_ivp(lambda t,y:[ff(y[0])],(0,-2*h),[x],rtol=1e-12,atol=1e-14,dense_output=True)
   vals=[y/np.sqrt(ff(y)) for y in [neg.sol(-2*h)[0],neg.sol(-h)[0],x,sol.sol(h)[0],sol.sol(2*h)[0]]]
   a,b,c,d,e=vals; wp=(a-8*b+8*d-e)/(12*h); wpp=(-a+16*b-30*c+16*d-e)/(12*h*h)
   obs=(1-wp*wp)/c**2+wpp/c
   exact=6*M*ff(x)/x**3
   err=max(err,abs(obs-exact)); count+=1
   assert abs(obs-exact)<1e-7
print('numerical checks',count,'max abs error',err)
for M,R,x in [(0,20,4),(.5,20,4),(1,20,3),(1,20,4),(1,100,4)]:
 F=1-2*M/x-x*x/R**2
 print(M,R,x,'N',np.sqrt(F),'dimensionless optical split',6*M/x,'curvature split',6*M*F/x**3)
