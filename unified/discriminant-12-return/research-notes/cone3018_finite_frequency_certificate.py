"""Exact leaf accounting plus full-domain finite-frequency bounds."""
from fractions import Fraction as F
from pathlib import Path
import re
a=F(14648519,6953463036);b=F(2357973,285047695)
for j,l in enumerate([3007,5960,3007,5960,3007,5960,2126,5960]):
    W=[a,b,a,b,a,b,a/2,b][j];assert F(l,65536)**2<W
for p,t in [('cone3015_rank3_cover_results.txt',F(1,200)),('cone3017_rank3_1e2_results.txt',F(1,100))]:
    s=Path(p).read_text()
    assert float(re.search(r'^target (\S+)',s,re.M)[1])==float(t)
    tasks,cap,md,tests,accepted=map(int,re.search(r'tasks (\d+) cap (\d+) maxdepth (\d+) tests (\d+) passed (\d+)',s).groups())
    rows=[tuple(map(int,x)) for x in re.findall(r'^depth (\d+) pass (\d+) open (\d+)$',s,re.M)]
    assert sum((F(g,2**(d+1)) for d,g,o in rows),F())==1
    assert all(not o for d,g,o in rows) and sum(g for d,g,o in rows)==accepted
    assert tests==2*accepted-tasks and 'FULL YES' in s and not re.search(r'^box ',s,re.M)
    assert F(re.search(r'certified sigma lower \(covered only\) (\S+)',s)[1])>t
    print(p,'tests',tests,'accepted',accepted,'exact cover 1, rank-three singular floor',t)
# Exact moment bound from G3016, compact parallelogram/tangent identity G2957.
s=Path('cone3016_second_moment_bound_results.txt').read_text()
M,D=map(int,re.search(r'certified second moment endpoint/rotation bounds (\d+) (\d+)',s).groups())
assert M*M+D*D<34**2 and s.count('certificate (4, 0, 3, 2)')==4
# Centered phase |u|<=6 and |delta u|<=6d; Taylor's integral remainders.
U=6
rE=F(48*U**3,6)+F(72*U**2,2)
rk=F(60*U**3,6)+F(48*U**2*6,2)+F(144*U**2,2)+72*U*6
K=4*6*(rE+rk);assert K==373248
print('second-order compact operator <34; cubic pair remainder coefficient',K)
# Static lower from G3010 certified root; may use 9.15e-5 fallback if audit not yet landed.
txt=Path('cone2988_stationary_krawczyk_results.txt').read_text()
lo,hi=map(int,re.search(r'root sigma bracket numerators / 10\^32 (\d+) (\d+)',txt).groups())
g=F(lo,10**32);gupper=F(hi,10**32);s2=F(1,100);B=F(6)
def rem(w):return 17*w*w+K*w**3
def lower(w,t):
    # If ||C(w)y|| < t (unit y), high input component <= h.
    # Remove common phase from low input component, project real output onto its real left singular vector.
    h=(t+B*w+rem(w))/s2
    return h,g*(1-h*h)-B*w*h-rem(w)
def proof(w,t):h,l=lower(w,t);return h<1 and l>t
for w in (F('0.0000076'),F('0.00000763')):
    e=(B*w+rem(w))/g
    print('relative pair retention at',float(w), '>=',float(1-e),'half pass',e<F(1,2))
assert (B*F('0.00000763')+rem(F('0.00000763')))<g/2
for w in map(F,['0.0001','0.000105','0.000107','0.000108','0.00011']):
    h,l=lower(w,gupper/2);print('half GLOBAL static FLOOR at',float(w),'high fraction upper',float(h),'projected output lower',float(l),'pass',proof(w,gupper/2))
# choose rational grid largest integer nanostep with strict inequality, then round down for explicit margin.
w=F('0.000105');assert proof(w,gupper/2);assert proof(w,F('0.0000458'))
print('certified uniform absolute gain >= half exact static minimum (using upper endpoint)',float(gupper/2),'on |omega|<=',float(w),'ratio vs previous half-retention half-band',float(w/F('0.00000667')))
# Find a rigorous positive gain for larger frequency; this is not necessarily sharp.
for w in map(F,['0.00012','0.00013','0.00014','0.00015']):
    low=0;high=100000
    while high-low>1:
        mid=(high+low)//2
        if proof(w,F(mid,10**9)):low=mid
        else:high=mid
    assert proof(w,F(low,10**9))
    print('omega',float(w),'certified gain',float(F(low,10**9)),'positive',low>0)
