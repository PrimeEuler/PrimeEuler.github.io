"""Exact compact secant state-distance transfer and conditional frequency width."""
import sympy as s
from fractions import Fraction as F
from cone2916_compact_secant import build_symbolic
from pathlib import Path
# Derivation in m,d,q orthonormal frame (standard basis suffices).
m,d,q=[s.eye(3)[:,j] for j in range(3)]
c,z=s.symbols('c z',real=True)
p1=c*d-z*m;p2=c*d+z*m
P=lambda p:p*p.T-q*q.T
Q=lambda p:p*q.T+q*p.T
B0=[(P(p1)+P(p2))/2,(Q(p1)+Q(p2))/2]
B1=[(P(p1)-P(p2))/(2*z),(Q(p1)-Q(p2))/(2*z)]
B1=[X.applyfunc(s.cancel) for X in B1]
dot=lambda X,Y:s.trace(X.T*Y)
reduce=lambda x:s.rem(s.expand(x),z*z+c*c-1,z)
# B0 and B1 have orthogonal columns and <=sqrt2 op norm, exact.
for R in [B0,B1]:
 G=s.Matrix([[reduce(dot(X,Y)) for Y in R] for X in R])
 print('basis Gram',G)
 assert G[0,1]==G[1,0]==0
# B0 = diag(2(c^4+z^4+c^2z^2? no)...) check exact positivity after reduction.
# For real c∈[0,1] substitute c²=t, and use elementary factors.
t=s.symbols('t')
for R in [B0,B1]:
 for X in R:
    p=s.Poly(s.expand(2-reduce(dot(X,X))).subs(c*c,t),t)
    # exact symbolic values from formulas below; each is nonnegative on [0,1].
    print('Gram slack factor',s.factor(p.as_expr()))
assert s.expand(2-reduce(dot(B0[0],B0[0]))+2*c*c*(c-1)*(c+1))==0
assert s.expand(2-reduce(dot(B0[1],B0[1]))+2*(c-1)*(c+1))==0
assert s.expand(2-reduce(dot(B1[0],B1[0]))+2*(c-1)*(c+1))==0
assert s.factor(2-reduce(dot(B1[1],B1[1])))==0
# C0,C1 at endpoints have exact same parity form; derivative in t=2c-1.
args,C=build_symbolic();cv=args[-1]
# Every frame coordinate <=1. Bound derivative entry by rational monomial l1.
bounds=[sum(abs(a) for a in s.Poly(s.diff(f,cv)/2,*args,domain=s.QQ).coeffs()) for f in C]
L=6*max(bounds) # sqrt32 < 6, so Frobenius bound.
print('compact frame t derivative global operator bound',L)
# Static readout row projection gain >17/375 per prior ledger; roll even rescales sqrt2.
# ||unweighted scaled response|| <= 32 ||weighted response||; 
# sigma(C)>=g implies max(md,||E-F||) <= 64/g * epsilon.
def frequency(g):
 K=F(64,1)/g
 A=2*(F('20.236')+F('45.109'))*K
 B=2*(F(7776)+F(24624))*K
 # conservative dyadic widths choose loss <= 1/2.
 w=F(1)
 while A*w+B*w*w>F(1,2):w/=2
 return K,w,A*w+B*w*w
for g in [F(1,10000),F(1,1000),F(1,2000),F(1,100000)]:
 K,w,loss=frequency(g)
 print('conditional gamma',g,'inverse K',K,'dyadic omega',w,'~',float(w),'loss',float(loss))
print('conditional only until global cover; applies on any pair family with certified gamma')
