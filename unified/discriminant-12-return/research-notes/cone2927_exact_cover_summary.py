"""Exact dyadic cover accounting, rational sigma floors and bandwidth corollaries."""
from fractions import Fraction as F
from pathlib import Path
import re,sys
paths=sys.argv[1:] or ['cone2921_symmetric_rank_full_results.txt','cone2922_antipodal_results.txt','cone2922_diagonal_full_results.txt','cone2925_targeted_rank_results.txt']
for p in paths:
    data=Path(p).read_text()
    counts=[tuple(map(int,m)) for m in re.findall(r'^depth (\d+) pass (\d+) open (\d+)$',data,re.M)]
    assert counts
    covered=sum((F(g,2**(d+1)) for d,g,_ in counts),F(0))
    uncovered=sum((F(g,2**(d+1)) for d,_,g in counts),F(0))
    assert covered+uncovered==1
    full=uncovered==0
    assert ('FULL YES' in data)==full
    print(p,'covered',covered,'uncovered',uncovered,'full',full)
    m=re.search(r'certified sigma lower \(covered only\) ([\d.e+-]+)',data)
    if not m or not covered:continue
    # Printed 17 significant digit bound roundoff removed by >10% dyadic floor.
    lower=F(m[1]);G=F(1)
    while G>lower*F(9,10):G/=2
    print('safe dyadic sigma floor',G,'~',float(G))
    K=64/G;A=2*(F('20.236')+F('45.109'))*K;B=2*(7776+24624)*K
    w=F(1)
    while A*w+B*w*w>F(1,2):w/=2
    print('pair inverse constant',K,'halfwidth',w,'~',float(w),'loss',float(A*w+B*w*w))
    if p.endswith('antipodal_results.txt') and full:
        # t=2cos(alpha)-1, ||dC/dt||<=1260
        dt=G/F(2520)
        print('antipodal collar |t+1|<=',dt,'sigma>=',G/2,'cos(alpha)<=',dt/2)
    if 'diagonal' in p and full:
        dt=G/F(2520)
        print('diagonal collar |t-1|<=',dt,'sigma>=',G/2)
    if not full:print('pair bounds on certified chart boxes only; not global')
