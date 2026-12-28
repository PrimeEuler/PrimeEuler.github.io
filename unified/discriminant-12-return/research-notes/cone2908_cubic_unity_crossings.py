"""Exact cubic discriminants on first-odd-zero line pencil."""
import sympy as s
T,p,q,k,X,eta=s.symbols('T p q k X eta',real=True)
assert s.expand(s.re(s.I*k*(T+p+s.I*q)**4)/4 + k*q*((T+p)**3-q*q*(T+p)))==0
F=X**3-X-eta
assert s.discriminant(F,X)==4-27*eta*eta
assert s.discriminant(s.diff(F,X),X)==12
assert s.solve(s.diff(F,X),X)==[-s.sqrt(3)/3,s.sqrt(3)/3]
print('Branch cubic Bz=-k q^4 (X^3-X); derivative 3X^2-1, discriminant 12')
print('Cubic discriminant 4-27 eta^2; three real distinct roots iff |eta|<2/(3 sqrt(3))')
# Rational polarization example using t=2: (a,b)=(-7,-24).
a,b=-7,-24
c=b+s.I*a
mvals=[s.Integer(2),s.Integer(-3),-s.Rational(1,2),s.Rational(1,3)]
threshold=[];scales=[]
for m in mvals:
    z=1+s.I*m
    assert s.re(s.expand(c*z**4))==0
    kk=s.im(s.expand(c*z**4))
    delta=s.simplify((-1+s.I)/z)
    pp,qq=s.re(delta),s.im(delta)
    assert kk!=0 and qq!=0
    scale=abs(kk*qq**4)
    threshold.append(s.simplify(4*scale**2/27));scales.append(kk*qq**4)
    print('slope',m,'center shift',pp,'q',qq,'abs scale',scale,'threshold^2',threshold[-1])
# At s=0 all 12 distinct, and branch intersections can only duplicate at w=-1 where Bz=-b.
# All branch roots remain simple for |s| below first threshold, excluding w=-1 output.
h2=min(threshold)
assert h2 < b*b
print('Example: exact all-12 interval |s|<sqrt(',h2,')=',s.sqrt(h2),'~',s.N(s.sqrt(h2),12))
# Number of distinct real candidates for samples between successive thresholds (s positive),
# away from w=-1 and critical values. count_roots certifies normalized cubic for each.
hs=sorted(threshold)
for ss in [s.Rational(0),s.Rational(1,2),s.Integer(2),s.Integer(6),s.Integer(20),s.Integer(26),s.Integer(40)]:
    if ss== -b or ss**2 in hs:continue
    roots=sum(3 if ss**2<h else 1 for h in hs)
    assert roots==sum(s.Poly(X**3-X+ss/k,X).count_roots(-s.oo,s.oo) for k in scales)
    print('s=',ss,'distinct real odd candidates',roots)
