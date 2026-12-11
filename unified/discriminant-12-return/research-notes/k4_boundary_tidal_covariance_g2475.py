import sympy as s
from fractions import Fraction as F
# Closed SU(2) comparator uses physical magnetic weights i-L/2,
# and unit-step i->i+1, not the native quarter operator.
for L in range(3,101):
    d=L+1; w=F(L+1,4)
    # E=w/2 on two distinct sites
    tr=2*w/2; tr2=2*(w/2)**2
    assert tr==w and tr2/tr**2==F(1,2)
    assert tr/d==F(1,4)
    assert tr2/d-(tr/d)**2==F(L-1,32)
    # Upper B leg has magnetic charge +2 under closed comparator.
    assert F(L+2,2)-(L-1-F(L,2))==2
    # [K+,B+] at source L-2: target raising vanishes, source raising does not.
    # squared magnitude w * (L-(L-2))*((L-2)+1)
    assert w*2*(L-1)==F(L*L-1,2)
    # lower leg analogous lowering
    # under native M the same leg has charge +1
    assert F(L+2,4)-(-F(L,4)+F(L-1,2))==1
print('PASS: 98 shells, 686 exact scalar checks')
for L in (3,7,15):
    K=s.zeros(L+1); Kp=s.zeros(L+3)
    for A,k in ((K,L),(Kp,L+2)):
        for i in range(k): A[i+1,i]=s.sqrt((k-i)*(i+1))
    B=s.zeros(L+3,L+1); B[L+2,L-1]=s.sqrt(s.Rational(L+1,4))
    C=Kp*B-B*K
    assert C.rank()==1
    assert s.simplify(s.trace(C.T*C)-(L*L-1)/s.Integer(2))==0
print('PASS: 3 explicit rectangular matrix controls')
