"""Independent exact weighted dyadic cover accounting and retarded corollary."""
from fractions import Fraction as F
from pathlib import Path
import re,sys
paths=sys.argv[2:] or ['cone2976_componentwise_cover_results.txt','cone2978_componentwise_resume_results.txt','cone2979_componentwise_resume2_results.txt']
target=F(sys.argv[1]) if len(sys.argv)>1 else F(4,100000);remain=F(1);prior=None;total_tests=total_pass=total_component=0;low=F(10**6)
for name in paths:
 txt=Path(name).read_text();assert float(re.search(r'^target ([\d.e+-]+)',txt,re.M)[1])==float(target)
 assert 'row factors numerators 3007 5960 3007 5960 3007 5960 2126 5960 denominator 65536' in txt
 rows=[tuple(map(int,m)) for m in re.findall(r'^depth (\d+) pass (\d+) open (\d+)$',txt,re.M)]
 assert rows
 done=sum((F(g,2**(d+1)) for d,g,_ in rows),F(0));op=sum((F(g,2**(d+1)) for d,_,g in rows),F(0))
 assert done+op==remain
 boxes=[];chart=None
 for ln in txt.splitlines():
    if ln.startswith('unresolved task'):chart=int(ln.split()[4])
    elif ln.startswith('box '):
      a=ln.split();d=int(a[1]);v=tuple(F(float.fromhex(x)) for x in a[2:]);c,w=v[:4],v[4:];assert chart in [0,2]
      assert len(c)==len(w)==4 and all(u>0 and u.numerator==1 and u.denominator&(u.denominator-1)==0 for u in w)
      assert sum(u.denominator.bit_length()-1 for u in w)==d
      assert all(abs(x)+u<=1 for x,u in zip(c,w))
      assert all((x/u).denominator==1 and (x/u).numerator%2==1 for x,u in zip(c,w) if u<1)
      boxes.append((chart,c,w,d))
 def inside(a,b):return a[0]==b[0] and all(abs(x-y)+u<=v for x,y,u,v in zip(a[1],b[1],a[2],b[2]))
 for i,a in enumerate(boxes):
    for b in boxes[:i]:
      assert a[0]!=b[0] or any(abs(x-y)>=u+v for x,y,u,v in zip(a[1],b[1],a[2],b[2]))
    if prior is not None:assert sum(inside(a,b) for b in prior)==1
 assert sum((F(1,2**(b[-1]+1)) for b in boxes),F(0))==op
 assert ('FULL YES' in txt)==(op==0)
 m=re.search(r'tests (\d+) passed (\d+)',txt);n,p=map(int,m.groups());assert p==sum(g for _,g,_ in rows)
 total_tests+=n;total_pass+=p
 component=int(re.search(r"componentwise accepted (\d+)",txt)[1]);assert 0<=component<=p;total_component+=component
 if done:
    v=F(re.search(r'certified sigma lower \(covered only\) ([\d.e+-]+)',txt)[1]);assert v>target;low=min(low,v)
 print(name,'new cover',done,'remaining',op,'frontier boxes',len(boxes))
 prior=boxes;remain=op
print('tests',total_tests,'passed',total_pass,'componentwise accepted',total_component,'combined covered',1-remain,'remaining',remain)
print('smallest reported lower',float(low))
g=target if remain==0 else F(1,100000)
if target==F(8,100000) and remain==0:w=F(59,10**7)
elif target==F(4,100000) and remain==0:w=F(31,10**7)
else:w=F(81,10**8)
loss=(6*w+129600*w*w)/g
assert loss<F(1,2)
print('GLOBAL weighted floor',g,'status of new target', 'FULL' if remain==0 else 'PARTIAL')
print('full quotient halfwidth',float(w),'retained',float(1-loss),'ratio to prior',float(w/F(81,10**8)))
