"""Exact weighted full quotient corollary: old floor and conditional new floor."""
from fractions import Fraction as F
M=F(59,20);D=F(26,5);A=F(6);B=F(129600)
assert M*M+D*D<A*A
print('compact first-moment square slack',A*A-M*M-D*D)
for name,g,w in [('audited fallback',F(1,40000*31),F(66,10**9)),('previous new unweighted floor',F(1,10000*31),F(265,10**9)),('direct weighted target',F(1,100000),F(810,10**9)),('direct weighted tighter edge',F(1,100000),F(818,10**9))]:
 loss=(A*w+B*w*w)/g
 assert loss<F(1,2)
 print(name,'g',g,'omega',float(w),'loss',float(loss),'retained',float(1-loss),'weighted pair gain',float(g-A*w-B*w*w))
print('direct target ratio previous',float(F(810,228)),'initial',float(F(810,1)/F(9,10)))
print('direct new weighted target conditional before full certificate; prior 1/10000 floor pending external audit')
