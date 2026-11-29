import sympy as S
from scipy.optimize import minimize_scalar
from scipy.integrate import quad
import numpy as np
r,t,d=S.symbols('r t d', real=True); h=S.Rational(1,2); edges=[0,h-d,h,h+d,1]; signs=[1,-1,1,-1]; w=t*(1-t)*(2*t-1)/12
I=S.factor(sum(v*S.integrate(w,(t,l,u)) for l,u,v in zip(edges,edges[1:],signs)))
H=0
for i,(l,u,v) in enumerate(zip(edges,edges[1:],signs)):
 H+=2*S.integrate(S.integrate(t*t*(1-r)**2/2,(t,l,r)),(r,l,u))
 for j in range(i+1,4):H+=v*signs[j]*S.integrate(t*t,(t,l,u))*S.integrate((1-r)**2,(r,edges[j],edges[j+1]))
H=S.factor(H);print('I',I,'H',H,'diffH',S.factor(H-H.subs(d,0)))
fn=S.lambdify(d,[I,H],'numpy'); b=.003; h0=1/180
def opt(d):
 i,h=fn(d); zz=[0,1,.5,h/(h+h0),np.clip((b-h)/(h0-h),0,1)]
 def val(z):
  cost=z*h0+(1-z)*h; scale=min(1,b/cost);return -2*np.sqrt(z*(1-z))*i*scale
 z=max(zz,key=val);return val(z),z,min(1,b/(z*h0+(1-z)*h)),h
res=minimize_scalar(lambda d:-opt(d)[0],bounds=(0,.24),method='bounded',options={'xatol':1e-14});print('opt',res.x,opt(res.x),'base',opt(0));print('fixed angle')
z=3/11
for dd in [0,.005,.01,.02,.04,.08]:
 i,h=fn(dd);cost=z*h0+(1-z)*h; print(dd,-2*np.sqrt(z*(1-z))*i*min(1,b/cost),cost)
assert S.simplify(I+(1-16*d*d+32*d**4)/192)==0
assert S.simplify(H-S.Rational(1,480)-d*d*(2*d-1)**3/6)==0
D=S.Rational(1,22); h=H.subs(d,D); z=(S.Rational(3,1000)-h)/(S.Rational(1,180)-h)
P2=4*z*(1-z)*I.subs(d,D)**2
assert 0<z<1 and P2>S.Rational(54,2560000)
print('exact witness',h,z,P2-S.Rational(54,2560000),float(S.sqrt(P2)))

t,c=S.symbols('t c',positive=True);p=t*(1-t);v=p*(1-2*t)/12;k=4*c*c*(1-c)/(1-2*c*c);A=(2*c**4-6*c**3+9*c*c-4*c)/(12*c*c-6);U=A*t*t+t**4/6-t**3/3
L=lambda z:S.factor(-S.diff(S.diff(z,t)/p,t)+2*z/p**2)
sig=L(v);assert S.simplify(L(U)-1)==0;assert S.simplify((U-k*v).subs(t,c))==0;assert S.simplify(S.diff(U-k*v,t).subs(t,c))==0
print('k',k,'sig',sig,'gap',S.factor(k*v-U),'cap slack',S.factor(1-k*sig.subs(t,c)))
vf=S.lambdify(t,v,'numpy');sf=S.lambdify(t,sig,'numpy');uf=S.lambdify((t,c),U,'numpy');kf=S.lambdify(c,k,'numpy')
b=.003; h0=1/180
def coeff(c):
 k=kf(c); j=2*(quad(vf,0,c,epsabs=1e-13)[0]+quad(lambda t:k*vf(t)*sf(t),c,.5,epsabs=1e-13)[0]);h=2*(quad(lambda t:uf(t,c),0,c,epsabs=1e-13)[0]+quad(lambda t:k*k*vf(t)*sf(t),c,.5,epsabs=1e-13)[0]);return j,h
def opt(c):
 j,h=coeff(c);zz=[0,1,.5,h/(h+h0),np.clip((b-h)/(h0-h),0,1)];val=lambda z:2*np.sqrt(z*(1-z))*j*min(1,b/(z*h0+(1-z)*h));z=max(zz,key=val);return val(z),z,min(1,b/(z*h0+(1-z)*h)),j,h
r=minimize_scalar(lambda c:-opt(c)[0],bounds=(.01,.499999),method='bounded',options={'xatol':1e-13});print('relaxed',r.x,opt(r.x),'k',kf(r.x),'sigma edge',kf(r.x)*sf(r.x))
