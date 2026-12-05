import sympy as s
import numpy as np
q=1/(2*s.sqrt(3)); b=1/s.sqrt(3)
a=(-b+1)/2; c=(-b-1)/2
assert s.simplify(a+b+c)==0
assert s.simplify(a*a+b*b+c*c-1)==0
assert s.simplify(a*a-(s.Rational(1,3)-q))==0
assert s.simplify(c*c-(s.Rational(1,3)+q))==0
# magic angle in full matrix Hilbert-Schmidt space, not STF projection
P=s.diag(0,1,0); M=s.diag(a,b,c); E=P-s.eye(3)/3
assert s.simplify(s.trace(M*P)**2-s.Rational(1,3))==0
assert s.simplify(s.trace(M*E)**2/s.trace(E*E)-s.Rational(1,2))==0
# complex diagonal family with one fixed population, trace zero
# a=(-b+exp(i phi))/2, c=(-b-exp(i phi))/2
err=0.; maxq=0.; minq=1.
for phi in np.linspace(0,2*np.pi,721):
 v=np.array([(-1/np.sqrt(3)+np.exp(1j*phi))/2,1/np.sqrt(3),(-1/np.sqrt(3)-np.exp(1j*phi))/2]); p=abs(v)**2
 err=max(err,abs(sum(v)),abs(sum(p)-1),abs((p[2]-p[0])/2-np.cos(phi)/(2*np.sqrt(3))))
 maxq=max(maxq,abs(p[2]-p[0])/2);minq=min(minq,abs(p[2]-p[0])/2)
assert err<1e-12
print('6 exact assertions; 721 complex phase controls; max residual',err,'shear range',minq,maxq)
print('real amplitudes',a,b,c,'populations',s.simplify(a*a),s.simplify(b*b),s.simplify(c*c))
