"""Interval enclosure for initial screened density S, reusing audited W coefficient method."""
from pathlib import Path
from hashlib import sha256
p=Path(__file__).with_name('cone2652_initial_Weyl_interval.py')
if not p.exists(): p=Path(__file__).with_name('cone2652_interval.py')
assert sha256(p.read_bytes()).hexdigest()=='631311da6fc52c0f07ed61f19851031c576bc7a80e011a5d74ad5c7abef8761f'
src=p.read_text(); exec(src.split('lo=hi=0')[0]); exec(src[src.index('def tail('):src.index('b=Fq(3,200)')])
lo=hi=0
for i in range(J+1):
 for j in range(J+1):
  q=add(mul(f[i],e[j]),mul(d[i],g[j]))
  for k in range(J+1):
   if i==j==k==0: continue
   a,b=mul(q,f[k]); mult=(1 if i==0 else 2)*(1 if j==0 else 2)*(1 if k==0 else 2)
   den=50*(4+i*i+j*j+k*k)
   lo+=(a*mult)//den; hi+=-((-b*mult)//den)
b=Fq(1,200)*(bound((0,3,0))+bound((2,1,0)))/Fq(1+Fq((J+1)**2,4))
L,U=Fq(lo,S**3)-b,Fq(hi,S**3)+b
print('J',J,'partial',float(Fq(lo,S**3)),float(Fq(hi,S**3)),'tail',float(b),'total',float(L),float(U))
assert L>0
print('positive S enclosed; negative -3S confirmed')
print('sha256',sha256(Path(__file__).read_bytes()).hexdigest())
