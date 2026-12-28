"""Exact combined frontier partition accounting and conservative global/restricted corollary."""
from fractions import Fraction as F
from pathlib import Path
import re,sys
paths=sys.argv[1:] or ['cone2925_targeted_rank_results.txt','cone2928_resume_truncated_rank_results.txt','cone2928_resume2_rank_results.txt']
remaining=F(1);total=F(0);low=F(10**9);tests=passed=0;prior_boxes=None
for p in paths:
 text=Path(p).read_text()
 counts=[tuple(map(int,m)) for m in re.findall(r'^depth (\d+) pass (\d+) open (\d+)$',text,re.M)]
 assert counts
 c=sum((F(g,2**(d+1)) for d,g,_ in counts),F(0))
 o=sum((F(g,2**(d+1)) for d,_,g in counts),F(0))
 assert c+o==remaining
 # Check reported frontier coordinates and depth counts independently, and all
 # later frontier boxes lie inside exactly one previous frontier box.
 boxes=[];chart=None
 for ln in text.splitlines():
    if ln.startswith('unresolved task'):chart=int(ln.split()[4])
    if ln.startswith('box '):
        a=ln.split();d=int(a[1]);v=tuple(F(float.fromhex(x)) for x in a[2:])
        center=v[:4];width=v[4:];assert chart in [0,2]
        assert all(w>0 and w.numerator==1 and w.denominator&(w.denominator-1)==0 for w in width)
        assert sum(w.denominator.bit_length()-1 for w in width)==d
        assert all(abs(x)+w<=1 for x,w in zip(center,width))
        assert all((x/w).denominator==1 and (x/w).numerator%2==1 for x,w in zip(center,width) if w<1)
        boxes.append((chart,center,width,d))
 def inside(a,b):
    return a[0]==b[0] and all(abs(x-y)+w<=z for x,y,w,z in zip(a[1],b[1],a[2],b[2]))
 for i,a in enumerate(boxes):
    for b in boxes[:i]:
        assert a[0]!=b[0] or any(abs(x-y)>=w+z for x,y,w,z in zip(a[1],b[1],a[2],b[2]))
    if prior_boxes is not None:assert sum(inside(a,b) for b in prior_boxes)==1
 assert sum((F(1,2**(a[-1]+1)) for a in boxes),F(0))==o
 assert ('FULL YES' in text)==(o==0)
 prior_boxes=boxes
 remaining=o;total+=c;assert total+remaining==1
 m=re.search(r'tests (\d+) passed (\d+)',text);tests+=int(m[1]);passed+=int(m[2])
 m=re.search(r'certified sigma lower \(covered only\) ([\d.e+-]+)',text)
 if c>0:low=min(low,F(m[1]))
 print(p,'new cover',c,'remaining',o,'frontier boxes',len(boxes))
print('total tests',tests,'passed',passed,'total certified fraction',total,'remaining',remaining)
gamma=F(1)
while gamma>low*F(9,10):gamma/=2
K=64/gamma;A=2*(F('20.236')+F('45.109'))*K;B=2*(7776+24624)*K
w=F(1)
while A*w+B*w*w>F(1,2):w/=2
print('safe sigma floor',gamma,'~',float(gamma),'inverse K',K)
print('uniform halfwidth on covered pairs',w,'~',float(w),'loss',float(A*w+B*w*w))
if remaining==0:
    for ww in [F(9,10**10),F(1,10**9)]:
        loss=A*ww+B*ww*ww
        print('global additional exact tested halfwidth',ww,'loss',float(loss),'retained',float(1-loss))
print('GLOBAL' if remaining==0 else 'RESTRICTED ONLY')
