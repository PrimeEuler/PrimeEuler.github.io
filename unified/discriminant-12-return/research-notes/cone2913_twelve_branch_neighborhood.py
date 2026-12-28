"""Exact all-12 real odd branches and full static uniqueness on an open target rectangle."""
import itertools as it
import sympy as s
from cone2899_static_quartic import static_reduced,u,v,D
a,b=-7,-24
M=static_reduced(); E=M*s.Matrix([a,b]); odd=[E[j] for j in [3,5]]
even=[s.cancel(E[j]) for j in [0,2,4,6]]
m=[s.Integer(2),s.Integer(-3),-s.Rational(1,2),s.Rational(1,3)]
P=[]
for i,j in it.permutations(range(4),2):
    U=(-1-m[i])/(m[i]-m[j]);V=m[j]*U-1
    P.append((U,V))
assert len(set(P))==12
def at(f,p):return f.subs(dict(zip((u,v),p)),simultaneous=True)
# max-norm even separation and chart-center separation, exact.
es=[[at(f,p) for f in even] for p in P]
sep=min(max(abs(x-y) for x,y in zip(i,j)) for i,j in it.combinations(es,2))
dsep=min(max(abs(x-y) for x,y in zip(i,j)) for i,j in it.combinations(P,2))
print('minimum even sup separation',sep,'~',s.N(sep,10))
print('minimum chart sup separation',dsep)
J=s.Matrix(odd).jacobian([u,v])
# Precompute shifts with exact rational coefficients.
def shift(f,p):return s.Poly(s.expand(f.subs({u:u+p[0],v:v+p[1]},simultaneous=True)),u,v,domain=s.QQ)
def bound(poly,d):return sum(abs(c)*d**sum(ij) for ij,c in poly.terms())
K=[];Jdiff=[];Ef=[]
for p,ee in zip(P,es):
    assert [at(f,p) for f in odd]==[0,0]
    j0=at(J,p);assert j0.det()!=0
    inv=j0.inv();K.append(max(sum(abs(inv[i,j]) for j in range(2)) for i in range(2)))
    jj=inv*(J-j0)
    Jdiff.append([[shift(jj[i,j],p) for j in range(2)] for i in range(2)])
    ef=[shift(s.cancel((f-f0)*D**2),p) for f,f0 in zip(even,ee)]
    Ef.append(ef)
# For sup box of radius d, contraction gamma and bound of even displacement.
for power in range(4,40):
    d=s.Rational(1,2**power)
    if 2*d>=dsep:continue
    gamma=max(sum(bound(f,d) for f in r) for jj in Jdiff for r in jj)
    if gamma>=s.Rational(1,2):continue
    ev=max(bound(f,d)/max(1,at(D,p)-2*(abs(p[0])+abs(p[1]))*d)**2 for p,ef in zip(P,Ef) for f in ef)
    if ev>=sep/4:continue
    break
else:raise RuntimeError('no certificate')
eps=d*(1-gamma)/max(K)
# Round down to a dyadic target box, exactly.
n=0
while s.Rational(1,2**n)>eps:n+=1
eps=s.Rational(1,2**n)
assert max(K)*eps+gamma*d<=d
assert 2*ev<sep
print('chart box radius',d,'contraction gamma',s.N(gamma,12),'max inverse norm',max(K))
print('even displacement bound',s.N(ev,12),'remaining separation >',s.N(sep-2*ev,12))
print('target sup-radius',eps,'~',s.N(eps,12))
print('every target in closed rectangle has one real odd solution in each of 12 disjoint boxes')
print('Bezout bound <=12 (b!=0), so these exhaust; all 12 are separated by even data')
