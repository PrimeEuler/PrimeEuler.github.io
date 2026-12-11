from fractions import Fraction as F
from math import comb
import sympy as s
count=0
for L in range(3,101):
    w=F(L+1,4)
    b=[w*F((i+1)*(i+2)*(i+3)*(L-i),L*(L+1)*(L+2)) for i in range(L)]
    assert b[-1]==w
    for i in range(L-1):
        assert b[i]*(L-i-1)*(i+4)==b[i+1]*(L-i)*(i+1)
        count+=1
    assert sum(b)==w*F((L+3)*(L+4),20)
    assert sum(b)/(L+1)==F((L+3)*(L+4),80)
    assert w/sum(b)==F(20,(L+3)*(L+4))
    assert 6*comb(L+4,5)==sum((i+1)*(i+2)*(i+3)*(L-i) for i in range(L))
for L in (3,7,15):
    K=s.zeros(L+1); Kp=s.zeros(L+3)
    for A,k in ((K,L),(Kp,L+2)):
        for i in range(k): A[i+1,i]=s.sqrt((k-i)*(i+1))
    Q=s.zeros(L+3,L+1)
    for i in range(L): Q[i+3,i]=s.sqrt(s.Rational((i+1)*(i+2)*(i+3)*(L-i),4*L*(L+2)))
    assert Kp*Q-Q*K==s.zeros(L+3,L+1)
    norm=s.trace(Q.T*Q)
    for m in (2,1,0,-1):
        Q=s.simplify((Kp.T*Q-Q*K.T)/s.sqrt((2+m)*(3-m)))
        assert s.simplify(s.trace(Q.T*Q)-norm)==0
    assert Kp.T*Q-Q*K.T==s.zeros(L+3,L+1)
print('PASS',count,'recurrences, 490 shell identities, 3 full tensor multiplets')
for L in (3,7,15,31,63): print(L,F((L+3)*(L+4),80),F(20,(L+3)*(L+4)))
