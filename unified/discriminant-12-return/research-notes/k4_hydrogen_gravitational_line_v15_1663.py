import sympy as s
from sympy.physics.hydrogen import R_nl
from scipy.constants import G,hbar,c,m_e,m_p,alpha
r=s.symbols('r',positive=True)
for n,l,k in [(2,1,1),(3,2,2),(4,2,2),(5,2,2),(6,2,2)]:
 v=s.integrate(R_nl(1,0,r)*R_nl(n,l,r)*r**(2+k),(r,0,s.oo));print(n,l,v,s.N(v,16))
y=81*s.sqrt(30)/256
z=s.symbols('z',real=True)
a=s.integrate(s.sqrt(5)*(3*z*z-1)/4*(z*z-s.Rational(1,3)),(z,-1,1))
assert s.simplify(a-2/(3*s.sqrt(5)))==0
q=s.simplify(s.Rational(3,2)*a*a*y*y)
print('STF norm squared',q)
mu=m_e*m_p/(m_e+m_p);a0=hbar/(mu*c*alpha);omega=mu*c*c*alpha**2*4/(9*hbar)
rate=2*G*omega**5/(5*hbar*c**5)*mu**2*a0**4*float(q)
print('omega, rate, lifetime',omega,rate,1/rate)
print('dimensionless coefficient',s.simplify(s.Rational(2,5)*q*s.Rational(4,9)**5))
