import sympy as s
r,t,g=s.symbols('r t gamma',positive=True)
B=lambda p:s.expand(-s.diff(p,r,2)/2+(1-1/r)*s.diff(p,r)+3*p/r**2)
avg=lambda p:s.Rational(2,15)*s.integrate(4*r*r*s.exp(-2*r)*s.expand(p),(r,0,s.oo))
u=r*r/2; v=5*r/2-3*r*r/4; w=B(r)
Pu=r*r/4+r**3/6; Pv=5*r*r/4-3*(r*r/2+r**3/3)/4
assert B(Pu)==u and B(Pv)==v
sources=[u,v,w]; inv=[Pu,Pv,r]
M=s.Matrix(3,3,lambda i,j:avg(sources[i]*inv[j]))
assert M==s.Matrix([[s.Rational(5,4),0,s.Rational(1,2)],[0,s.Rational(5,16),s.Rational(1,4)],[s.Rational(1,2),s.Rational(1,4),s.Rational(7,15)]])
c=s.Matrix([1,g,g*t]); N=s.expand((c.T*M*c)[0]); induced=g*t+g*g*(t/2+s.Rational(7,15)*t*t)
assert s.expand(-N+induced)==-s.Rational(5,4)-5*g*g/16
print('PASS inverse Gram',M)
print('iteration norm:',N,'induced second order:',induced)
print('PASS invariant sum for arbitrary coordinate shear')
# dimensionless radius relations, using positive symbolic constants
G,Mm,m,h,c0,alpha,R=s.symbols('G M m hbar c alpha R',positive=True)
a0=h/(m*c0*alpha); rg=G*Mm/c0**2; lam=h/(m*c0); ag=G*Mm*m/(h*c0); Eh=m*c0*c0*alpha**2
eps=m*a0*a0*G*Mm/(R**3*Eh)
assert s.simplify(eps-ag/alpha*(a0/R)**3)==0
assert s.simplify(eps*alpha**2-rg/a0*(a0/R)**3)==0
assert s.simplify(rg/lam-ag)==0
print('PASS three radius and tidal-scale identities; no mass-scale selector')
