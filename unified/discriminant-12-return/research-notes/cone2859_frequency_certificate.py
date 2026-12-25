"""Exact noise-equivalent static gain from G2858 and conservative uniform
finite-frequency neighborhood. Model-specific not apparatus noise."""
import sympy as s
q=list(range(2,8))
def gain2(odd):
    W=s.diag(*[s.Rational(2*(d if odd else 1),2+(11-d)**2+(d+1)**2) for d in q])
    N=s.Matrix([[1,d] for d in q]);y=s.Matrix([d*d for d in q])
    r=y-N*(N.T*W*N).inv()*N.T*W*y
    # high-coefficient scaling (2h³/3)²=1/144; three-plane normalization 1/3
    return s.factor((r.T*W*r)[0]/432)
gA,gB=gain2(False),gain2(True)
print('exact squared per plane compact row weights (fixed total normalized)',gA,gB)
print('weights',s.sqrt(gA).evalf(15),s.sqrt(gB).evalf(15))
assert min(gA,gB)>s.Rational(17,375)**2 # 0.045333...
# G2858 M singular > 3/4; min row wt > 17/375
static=s.Rational(3,4)*s.Rational(17,375)
assert static==s.Rational(17,500)
# For any selected ray q=2..7, |X|<=6, |u|<=18, |sigma|<=2,
# ||E||op=1. Static alpha <= 48; omega prefactor <=72,
# |exp(-i omega u)-1|<=|omega u| for real omega
# total weighted integral length <=12, min readout sigma>=8.
for d in q:
    a=s.Rational(11-d,2);r=s.Rational(d+1,2)
    assert (a*a+r*r)/2<=12
    assert 2+(a/s.Rational(1,2))**2+(r/s.Rational(1,2))**2>=64
    assert 25+d<36
entry=12*(48*18+72)/8
assert entry==1404
# 12 ray rows x 2 pol, QR contraction; three planes /sqrt3 same Frobenius bound.
assert 24*entry*entry<7020**2
maxomega=s.Rational(1,500000)
lower=static-7020*maxomega
print('certified static weighted lower bound',static,float(static))
print('uniform transfer difference operator norm <= 7020 |omega|')
print('for |omega| <=',maxomega,'certified gain >',lower,float(lower))
