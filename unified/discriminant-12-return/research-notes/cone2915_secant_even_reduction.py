"""Construct exact polynomial reduction of even mismatch on generic rank-one odd secants."""
import sympy as s
from cone2899_static_quartic import static_reduced,u,v,D
M=static_reduced()
W,Z,m,n,d,e,h,j,R,g,G=s.symbols('W Z m n d e h j R g G')
conv=lambda f:s.Poly(s.expand(f.subs({u:(W+Z)/2,v:(W-Z)/(2*s.I)},simultaneous=True)),W,Z,extension=s.I).as_expr()
# D=1+WZ, m,n conjugate, d,e conjugate. c=i/(d*g), g=B(B²+h).
# 2*d*e*g*G*a=e*G+d*g, similarly b=i(e*G-d*g).
DP=(1+(m+d)*(n+e))**2;DM=(1+(m-d)*(n-e))**2
def diff(N):
    return s.expand(N.subs({W:m+d,Z:n+e},simultaneous=True)*DM-N.subs({W:m-d,Z:n-e},simultaneous=True)*DP)
for row in [0,2,4,6]:
    Na,Nb=[conv(s.cancel(M[row,k]*D**2)) for k in range(2)]
    F=s.Poly(s.expand((e*G+d*g)*diff(Na)+s.I*(e*G-d*g)*diff(Nb)),d,e)
    assert all((l+k)%2==0 for (l,k),_ in F.terms())
    red=s.expand(sum(c*h**(l//2)*j**(k//2)*R**(l%2) for (l,k),c in F.terms()))
    assert s.expand(red.subs({h:d*d,j:e*e,R:d*e},simultaneous=True)-F.as_expr())==0
    print('row',row,'parity reduction terms',len(s.Poly(red,m,n,h,j,R,g,G).terms()),'degree',s.Poly(red,m,n,h,j,R,g,G).total_degree())
    # Evaluate on actual real pair: arbitrary rational midpoint and d giving rank-one.
    # Pick w1,w2 among intersections of four zero pencils for t=2.
    a,b=-7,-24;c=b+s.I*a
    # Choose deterministically a pair for which g!=0 and c*d*g is pure imaginary.
    slopes=[s.Integer(2),s.Integer(-3),-s.Rational(1,2),s.Rational(1,3)]
    pts=[(-1-p)/(p-q)+s.I*(q*(-1-p)/(p-q)-1) for p in slopes for q in slopes if p!=q]
    import itertools as it
    for x,y in it.combinations(pts,2):
        mm=(x+y)/2;dd=(x-y)/2;gg=s.expand((mm+s.I)*((mm+s.I)**2+dd**2))
        if gg!=0:break
    assert s.re(s.expand(c*dd*gg))==0
    c0=s.cancel(s.I/(dd*gg));scale=s.cancel(c0/c)
    assert s.im(scale)==0 and scale!=0
    vals={m:mm,n:s.conjugate(mm),h:dd**2,j:s.conjugate(dd)**2,R:dd*s.conjugate(dd),g:gg,G:s.conjugate(gg)}
    val=s.simplify(red.subs(vals))
    E=M*s.Matrix([a,b])
    def at(w):return E[row].subs({u:s.re(w),v:s.im(w)})
    expected=2*dd*s.conjugate(dd)*gg*s.conjugate(gg)*(1+x*s.conjugate(x))**2*(1+y*s.conjugate(y))**2*scale*(at(x)-at(y))
    assert s.simplify(val-expected)==0
print('generic even pair equations reduced exactly to m,n,h,j,R,g,G')
print('substitute n=conj(m), h=(L B^3-A^3)/(A-L B), j=conj(h), g=B(B²+h), G=conj(g), R>0, R²=h*j')
print('remaining real system: four polynomial/rational equations plus R²=h*j; 3 real parameters plus one positive square root; no solution claim')
