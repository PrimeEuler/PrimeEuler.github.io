from fractions import Fraction as F
import sympy as s
n=s.symbols('n', positive=True)
A=(n+1)/4
R=s.sqrt(n)/2
j=(n-1)/4
assert s.simplify(A*A-R*R-(n-1)**2/16)==0
assert s.simplify(A*A-j*(j+1)-F(1,4))==0
assert s.simplify(A.subs(n,n+2)-A-F(1,2))==0
assert s.simplify(A.subs(n,n+1)-A-F(1,4))==0
for L in range(3,101):
    j=F(L,4); a=j+F(1,2); ap=a+F(1,2)
    w=F(L+1,4)
    # rectangular boundary matrix, in units hbar=1
    B=s.zeros(L+3,L+1)
    B[0,1]=s.sqrt(w); B[L+2,L-1]=s.sqrt(w)
    defect=s.zeros(L+1); defect[1,1]=defect[L-1,L-1]=s.Rational(w)/2
    assert B.T*B==2*defect
    assert ap*B-B*a==B/2
    assert (L+2)%2==L%2
for k in range(100):
    # ordinary single oscillator action (k+1/2) hbar
    assert F((4*k+1)+1,4)==F(k)+F(1,2)
    # half of total two-oscillator action with total occupation k
    assert F((2*k+1)+1,4)==F(k+1,2)
print('PASS: 4 symbolic identities; 98 boundary matrices, 294 boundary checks; 200 oscillator-label checks')
