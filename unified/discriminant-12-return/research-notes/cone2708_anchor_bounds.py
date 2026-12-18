"""Explicit analytic l1 tail of conserved initial-source reference.
Exact rational inequalities for ideal Fourier coefficients, no rounding claim
for numerical evaluation; also a coarse ideal dynamic truncation bound.
"""
import sympy as s
from math import factorial,isqrt
Q=s.Rational
u=s.symbols('u')
def ceilroot(x):
    # least integer >= sqrt of positive rational, exact.
    n,d=map(int,(x.p,x.q));k=isqrt(n//d)
    return k if k*k*d>=n else k+1
def total(p,a,kind):
    a=Q(a)
    g=(1-u*u)**p
    if kind=='qF':g=s.diff(g,u)/a
    if kind=='D':g=36/a**2*((1-u*u)**4-(1-u*u)**5)
    v=Q(5,12)*a*s.integrate(s.expand(g*g+4*(s.diff(g,u)/a)**2),(u,-1,1))
    return Q(ceilroot(v)) # conservative Parseval/Cauchy with sum 1/(1+j²)<=5, pi>=3
def tail_p(p,a,J,m=0):
    a=Q(a);X=a*J/2
    assert X>=1
    c=[Q(1),1+1/X]
    for n in range(1,p):c.append((2*n+1)/X*c[-1]+c[-2])
    coeff=a/12*2**(p+1)*factorial(p)*c[p]*(2/a)**(p+1)
    return 2*coeff/2**m/Q(p-m)*Q(J)**(-(p-m))
def tail(kind,a,J):
    a=Q(a)
    if kind=='F':return tail_p(6,a,J)
    if kind=='qF':return tail_p(6,a,J,1)
    return 36/a**2*(tail_p(4,a,J)+tail_p(5,a,J))
def product_tail(terms,J):
    T=[total(6,a,k) for k,a in terms];B=[tail(k,a,J) for k,a in terms]
    return sum(B[i]*T[(i+1)%3]*T[(i+2)%3] for i in range(3))
def bound(J):
    ex=Q(1,100)*product_tail([('F',1),('D',2),('F',1)],J)
    ey=Q(1,100)*product_tail([('D',1),('F',2),('F',1)],J)
    xy=Q(1,400)*product_tail([('qF',1),('qF',2),('F',1)],J)
    # ||Rref|| <= 4 |r0|+7 ||S0||; ||S0|| <=2(|Ex²|+|Ey²|)+2|ExEy|.
    # factor 3/2 upper bound converting to physical W for s>=0.
    return Q(3,2)*(16*(ex+ey)+14*xy)
def E0_total():
    return Q(1,10)*(total(3,1,'F')*total(3,2,'qF')*total(3,1,'F')+total(3,1,'qF')*total(3,2,'F')*total(3,1,'F'))
def E0_tail(J):
    def part(terms):
        T=[total(3,a,'qF' if m else 'F') for a,m in terms];B=[tail_p(3,a,J,m) for a,m in terms]
        return sum(B[i]*T[(i+1)%3]*T[(i+2)%3] for i in range(3))
    return Q(1,10)*(part([(1,0),(2,1),(1,0)])+part([(1,1),(2,0),(1,0)]))
def residual_cap(J):
    # Projected stress error E_S<=E, E_r<=E/2; actual-ref difference
    # deltaS<=2E, deltar<=7E; screened stability constant 167 s E.
    E=2*E0_total()*(E0_tail(J)+E0_tail(J//2))
    return Q(3,2)*Q(3,50)*167*E
if __name__=='__main__':
    print('integer l1 caps',[(a,k,total(6,a,k)) for a in (1,2) for k in ('F','D','qF')])
    for J in (32,64,128,256,512,1024):
        v=bound(J);print('J',J,'exact rational physical W norm tail cap numerical',float(v),'coarse rounded UP',float(s.ceiling(v*10**12)/10**12))

    print('E0 unweighted l1 cap',E0_total())
    for J in (23,31,47,64,128,256,512,1024):
        v=residual_cap(J);print('ideal dynamic residual physical W cap J',J,float(v))
