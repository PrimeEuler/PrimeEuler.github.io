"""Manufactured characteristic resonance: modewise value/derivative envelopes alone
need not give derivative of the folded continuum. Not the frozen K4 solution.
"""
import sympy as S
import numpy as np
from math import sqrt
z,a=S.symbols('z a',real=True,nonzero=True)
# characteristic sine phase: x(v)=sqrt(3)v, omega=sqrt(3)j.
# normalized beta over v=H z, |z|<=1/2.
kernel=6*(S.Rational(1,4)-z*z)
I=S.simplify(S.integrate(kernel*S.sin(a*z)**2,(z,-S.Rational(1,2),S.Rational(1,2))))
expect=S.Rational(1,2)+3*(a*S.cos(a)-S.sin(a))/(2*a**3)
assert S.simplify(I-expect)==0
# For a>=4, |I-1/2| <= 3(a+1)/(2a³) <1/4, thus I>=1/4.
assert S.Rational(3,2)*(4+1)/4**3<S.Rational(1,4)
print('exact beta sine-square integral PASS: 1/2+3(a cos a-sin a)/(2a³), >=1/4 for a>=4')
# Mtilde_j(s,x)=j^-2 cos(sqrt(3)j(s-s0)) sin(jx); all mode caps allowed
# c_j=j^-3, k=j: amplitude j c_j, derivative sqrt(3)j² c_j.
# Folded center-tag response equals -sum j^-2 sin(sqrt(3)j tau) I(sqrt(3)jH)
# up to smooth positive factors. Divergent difference quotient at tau=0: for
# J0<=j<=floor(1/(sqrt(3)|tau|)), sin>=sqrt(3)j|tau|/2, I>=1/4;
# tail after N bounded by 1/N <=2sqrt(3)|tau|. Finite low modes harmless.
H=.01
for tau in (1e-3,1e-4,1e-5,1e-6):
    j=np.arange(1, max(100000,int(2/tau))+1,dtype=float)
    a=sqrt(3)*H*j;I=.5+1.5*(a*np.cos(a)-np.sin(a))/a**3
    v=np.sum(np.sin(sqrt(3)*j*tau)*I/j**2)/tau
    print('tau',tau,'manufactured positive quotient (sign reversed)',v,flush=True)
