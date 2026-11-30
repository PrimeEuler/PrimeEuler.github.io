import sympy as s
from sympy.physics.hydrogen import R_nl
A,B,r=s.symbols('A B r',nonnegative=True)
S=A+B; Z=A-B

def moment(poly,beta):
    return s.simplify(sum(coef*s.factorial(i)*s.factorial(j)/beta**(i+j+2) for (i,j),coef in s.Poly(s.expand(poly),A,B).terms()))

def solid(l):
    return s.cancel(S**l*s.legendre(l,Z/S)).expand()

for l in range(1,9):
    n=l+1; H=solid(l); beta=s.Rational(n+1,n)
    f0=moment(1,s.Integer(2)); fn=moment(H**2,s.Rational(2,n))
    p0=moment(S,s.Integer(2)); pn=moment(S*H**2,s.Rational(2,n))
    flat=s.simplify(moment(H**2,beta)/s.sqrt(f0*fn))
    phys=s.simplify(moment(S*H**2,beta)/s.sqrt(p0*pn))
    bridge=s.simplify(phys/flat)
    radial=s.simplify(s.sqrt(2*l+1)*phys)
    expected=2*s.sqrt(s.factorial(2*l+2))*s.Rational(2*n,(n+1)**2)**(s.Rational(2*l+3,2))
    assert s.simplify(radial-expected)==0
    direct=s.integrate(R_nl(1,0,r)*R_nl(n,l,r)*r**(l+2),(r,0,s.oo))
    assert s.simplify(bridge-s.Rational(2*n,n+1))==0
    assert s.simplify(pn/fn-n*n)==0
    assert s.simplify(radial-direct)==0
    if l==2:
        assert s.simplify(radial-81*s.sqrt(30)/256)==0
        assert s.simplify(s.Rational(2,3)*phys-27*s.sqrt(6)/128)==0
    print(l,'H=',H if l<=2 else '...', 'flat=',flat,'physical=',phys,'bridge=',bridge,'radial=',radial,'decimal=',s.N(radial,12))
print('PASS all eight stretched multipoles')

# General radial excitations of the fixed-l oscillator sector.
for l in range(3):
    H=solid(l)
    for n in range(max(2,l+1),9):
        p=n-l-1; beta=s.Rational(n+1,n); lam=s.Rational(2,n)
        W=H*s.assoc_laguerre(p,2*l+1,lam*S)
        fn=moment(W**2,lam); pn=moment(S*W**2,lam)
        flat=s.simplify(moment(H*W,beta)/s.sqrt(moment(1,s.Integer(2))*fn))
        phys=s.simplify(moment(S*H*W,beta)/s.sqrt(moment(S,s.Integer(2))*pn))
        bridge=s.simplify(phys/flat)
        radial=s.simplify(s.sqrt(2*l+1)*phys)
        direct=s.integrate(R_nl(1,0,r)*R_nl(n,l,r)*r**(l+2),(r,0,s.oo))
        assert s.simplify(pn/fn-n*n)==0
        assert s.simplify(bridge-s.Rational(2*n*l,n*n-1))==0
        assert s.simplify(radial-direct)==0
        print('general',n,l,'bridge',bridge,'radial',radial)
print('PASS all twenty general channels')
