import numpy as np
import sympy as s
from scipy.integrate import quad
# static Weyl rod: U=1/2 log((x-1)/(x+1)), gamma=1/2 log((x²-1)/(x²-y²))
x,y,m,d=s.symbols('x y m d',positive=True)
# use x=cosh eta, y=cos theta; inverse Jacobian for prolate coords
rho=m*s.sqrt((x*x-1)*(1-y*y)); z=m*x*y
J=s.Matrix([rho,z]).jacobian([x,y]); inv=J.inv()
U=s.log((x-1)/(x+1))/2; g=s.log((x*x-1)/(x*x-y*y))/2
p,q=(s.Matrix([[s.diff(U,x),s.diff(U,y)]])*inv)
gp,gq=(s.Matrix([[s.diff(g,x),s.diff(g,y)]])*inv)
assert s.simplify(gp-rho*(p*p-q*q))==0
assert s.simplify(gq-2*rho*p*q)==0
# determinant block fixed: orbit conformal shift delta changes trace of base Ricci by -2 laplacian delta, in flat Weyl coordinates
# trace g^{ij}Rij for fixed Killing block = -2 exp(-2delta)/F * Laplacian(delta) relative to vacuum
r,a,t,al=s.symbols('r a t al',real=True)
D=r*r-2*r+a*a; Sig=r*r+a*a*s.cos(t)**2
chi=s.log(1+al/r**2)/2
# base Laplacian in eta,theta: d_eta r=sqrt Delta, d_eta²r=r-1
L=s.simplify(D*s.diff(chi,r,2)+(r-1)*s.diff(chi,r))
trace=s.factor(-2*L/(Sig*(1+al/r**2)))
print('trace formula:',trace)
fn=s.lambdify((r,a,t,al),trace,'numpy')
A=.575; eta=1.11; th=np.deg2rad(145); alpha=.05
R=1+np.sqrt(1-A*A)*np.cosh(eta); H=(1-A*A)*(np.sinh(eta)**2+np.sin(th)**2); S=R*R+A*A*np.cos(th)**2
print('selected r, A_GR, A_mod, fractional residual, base Ricci trace',R,H/S,H/S/(1+alpha/R**2),1/(1+alpha/R**2)-1,fn(R,A,th,alpha))
# compare numerical line integral of static quadrature along x,y paths, normalized at reference x=20
P=s.lambdify((x,y,m),p,'numpy'); Q=s.lambdify((x,y,m),q,'numpy'); JJ=s.lambdify((x,y,m),J,'numpy'); GG=s.lambdify((x,y),g,'numpy')
def integrand(x,y,M,i):
 rr=M*np.sqrt((x*x-1)*(1-y*y)); pp=P(x,y,M); qq=Q(x,y,M)
 return np.array([rr*(pp*pp-qq*qq),2*rr*pp*qq])@JJ(x,y,M)[:,i]
err=0
for M in [.5,1,2]:
 for X in [1.1,1.5,2,5]:
  for Y in [-.8,0,.7]:
   base=GG(20,0)
   g1=base+quad(lambda v:integrand(v,0,M,0),20,X)[0]+quad(lambda v:integrand(X,v,M,1),0,Y)[0]
   g2=base+quad(lambda v:integrand(20,v,M,1),0,Y)[0]+quad(lambda v:integrand(v,Y,M,0),20,X)[0]
   err=max(err,abs(g1-GG(X,Y)),abs(g2-GG(X,Y)))
assert err<1e-10
print('PASS 36 two-path Weyl quadratures, max error',err)
print('PASS two symbolic static constraints')
