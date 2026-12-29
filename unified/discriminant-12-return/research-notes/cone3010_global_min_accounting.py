"""Exact accounting and half-band arithmetic for G3008-3009."""
from fractions import Fraction as F
from pathlib import Path
import re
for p in ('cone3008_boundary_results.txt','cone3009_interior_results.txt'):
    s=Path(p).read_text()
    face,D,tasks,tests,cap,md=map(int,re.search(r'face (\d+) degree (\d+) tasks (\d+) tests (\d+) cap (\d+) maxdepth (\d+)',s).groups())
    x=tuple(map(int,re.search(r'outside local positive stationary-excluded (\d+) (\d+) (\d+) (\d+)',s).groups()))
    rows=[tuple(map(int,m)) for m in re.findall(r'^depth (\d+) pass (\d+) open (\d+)$',s,re.M)]
    a=sum((F(g,2**d) for d,g,o in rows),F(0));b=sum((F(o,2**d) for d,g,o in rows),F(0))
    n=sum(g for d,g,o in rows)
    assert a==1 and b==0 and n==sum(x) and tests==2*n-tasks and 'FULL YES' in s and not re.search(r'^box ',s,re.M)
    print(p,'face',face,'accepted',n,'tests',tests,'exact fraction',a,'unresolved',b)
s=Path('cone2988_stationary_krawczyk_results.txt').read_text()
a,b=map(int,re.search(r'root sigma bracket numerators / 10\^32 (\d+) (\d+)',s).groups());g=F(a,10**32)
for w in [F('0.00000667'),F('0.00000668')]:
    loss=6*w+129600*w*w
    print('half-band',float(w),'loss',float(loss),'retained >=',float(1-loss/g),'half-retained',loss<=g/2)
assert 6*F('0.00000667')+129600*F('0.00000667')**2<g/2
print('Exact minimum bracket conditional on previous root/complement and new determinant covers',a,b,'/10^32')
