"""Classify all distinct directions with paired unpaired-odd difference matrix rank zero."""
import sympy as s
from cone2899_static_quartic import static_reduced,u,v
m,d=s.symbols('m d')
for shift in [1,s.I]:
    assert s.expand((m+d+shift)**4-(m-d+shift)**4-8*d*(m+shift)*((m+shift)**2+d*d))==0
# d!=0. A=m+1, B=m+i. P=Q=0 iff A=0 or d²=-A², B=0 or d²=-B².
# A,B cannot simultaneously vanish. If both squared conditions, A²=B² implies A=-B.
pairs=[(-1,-1-s.I),(-s.I,1+s.I),(-(1+s.I)/2,(1+s.I)/2)]
M=static_reduced()
for mid,half in pairs:
    mid,half=map(s.sympify,(mid,half))
    assert s.simplify((mid+1)*((mid+1)**2+half**2))==0
    assert s.simplify((mid+s.I)*((mid+s.I)**2+half**2))==0
    def evalw(w):return M.subs({u:s.re(w),v:s.im(w)})
    W,Z=mid+half,mid-half
    diff=evalw(W)-evalw(Z)
    assert diff[[1,3,5,7],:]==s.zeros(4,2)
    even=diff[[0,2,4,6],:]
    assert even.rank()==2
    minor=next((i,j,even[[i,j],:].det()) for i in range(4) for j in range(i+1,4) if even[[i,j],:].det()!=0)
    print('unordered pair',W,Z,'even difference rank 2; nonzero minor',minor)
print('all three rank-zero unpaired-odd pairs excluded for any nonzero scaled polarization')
# Rank-one odd difference condition (for distinct m,d) exact through complex ratio.
U,V,P,Q=s.symbols('U V P Q',real=True)
mm=U+s.I*V;dd=P+s.I*Q
f=s.expand((mm+1)*((mm+1)**2+dd**2))
g=s.expand((mm+s.I)*((mm+s.I)**2+dd**2))
# rows correspond to real polarization (a,b) of c=b+ia
R=s.Matrix([[-s.im(dd*f),s.re(dd*f)],[-s.im(dd*g),s.re(dd*g)]])
assert s.expand(R.det()+ (P*P+Q*Q)*s.im(f*s.conjugate(g)))==0
print('rank-one candidate determinant: -(P²+Q²) Im(f conjugate(g)), exact')
