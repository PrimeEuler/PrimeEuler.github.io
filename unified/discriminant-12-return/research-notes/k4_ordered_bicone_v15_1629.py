import numpy as np
from scipy.linalg import expm
from fractions import Fraction as F
from scipy.integrate import quad
A=F(11,2880); B=F(1,576); b=F(3,1000); cstar=-B/A; cjoin=(b-A)/B
print('A B cstar cjoin',A,B,cstar,cjoin)
for c in [float(cjoin),float(cstar),0.]:
 h=float(A)+float(B)*c;p=np.sqrt(1-c*c)/192;scale=min(1,float(b)/h);print('candidate',c,'x',np.sqrt((1-np.sqrt((1+c)/2))/2),'P',p*scale,'H',h*scale,'amp',np.sqrt(scale))
c=float(cstar); x=np.sqrt((1-np.sqrt((1+c)/2))/2); e=complex(2*x*x-1,2*x*np.sqrt(1-x*x)); amp=np.sqrt(min(1,float(b)/(float(A)+float(B)*c)))
def replay(es,eta):
 D=np.vstack((np.zeros((2,2)),np.eye(2)))
 for e in es:
  R=np.array([[e.real,e.imag],[e.imag,-e.real]])
  M=np.block([[np.zeros((2,2)),np.eye(2)],[-eta*R,np.zeros((2,2))]])
  D=expm(M/len(es))@D
 return D[:2]
def obs(D):return np.arctan2(D[1,0]-D[0,1],np.trace(D)),1-np.sqrt(np.linalg.det(D))
for n in [1,2,4,8,16,32,64,128]:
 es=[amp*e,amp*e.conjugate()]*n
 d=replay(es,.1); rev=replay(es[::-1],.1); p,h=obs(d); print('pulses',2*n,'P',p/.01,'H',h/.01,'transpose err',np.max(abs(rev-d.T)))
print('reference gap',1-(np.sqrt(1-c*c)/192*amp**2)/.004982805057208081)
# Exact continuum weak-kernel integrals and repeated-pair law.
import sympy as sy
r,t=sy.symbols('r t',real=True)
half=sy.Rational(1,2)
k=t*(r-t)*(1-r)/2
hk=t*t*(1-r)**2/2
assert sy.integrate(sy.integrate(k,(t,0,half)),(r,half,1))==sy.Rational(1,384)
assert sy.integrate(sy.integrate(hk,(t,0,half)),(r,half,1))==sy.Rational(1,1152)
assert 4*sy.integrate(sy.integrate(hk,(t,0,r)),(r,0,half))==sy.Rational(11,2880)
w=sy.integrate(k,(t,0,r))+sy.integrate(r*(r-t)*(1-t)/2,(t,r,1))
assert sy.simplify(w-r*(1-r)*(2*r-1)/12)==0
j,n=sy.symbols('j n',integer=True,positive=True)
u,h=sy.symbols('u h',real=True)
I=sy.integrate(w,(r,u,u+h))-sy.integrate(w,(r,u+h,u+2*h))
assert sy.simplify(sy.summation(I.subs({u:j/n,h:1/(2*n)}),(j,0,n-1))+1/(192*n**3))==0
assert cstar==F(-5,11) and cjoin==F(-59,125)
assert b/(A+B*cstar)==F(99,100)
assert sy.simplify(sy.Rational(99,100)*sy.sqrt(1-sy.Rational(5,11)**2)/192-3*sy.sqrt(6)/1600)==0
print('Exact weak-kernel integrals, optimal constants, and alternating-pair law PASS')
