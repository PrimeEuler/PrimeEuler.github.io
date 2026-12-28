from fractions import Fraction as F
M=F(18,5);D=F(48,5);h=F(3,8);l=1-h*h/6
assert F(4,3)*F(31,10)**2<M*M
assert F(4,3)*F(83,10)**2<D*D
assert max(D/l,M/(h*l))<F(99,10)
A=F(106,10)
assert M*M+F(99,10)**2<A*A
B=4*(7776+24624)
g=F(1,40000*32)
def loss(w):return (A*w+B*w*w)/g
for w in [F(36,10**9),F(1,28000000),F(1,14000000)]:
 print('omega',float(w),'loss',float(loss(w)),'full quotient retention',float(1-loss(w)),'gain',float(g-A*w-B*w*w))
assert loss(F(36,10**9))<F(1,2)
assert F(36,10**9)/F(9,10**10)==40
print('exactly 40x previous certified half-retention width, same full whitened data distance')
