"""Exact volume accounting, witness inclusion and local finite-frequency corollaries."""
from fractions import Fraction as F
from pathlib import Path
import re,math
witness=[F(1127383,16777216),F(-791479,8388608),F(-11979235,16777216),F(1)]
for base,bits,goal,full in [
 ('cone2968_projected_collar_results.txt',8,F('0.00008'),True),
 ('cone2969_projected_collar_stronger_results.txt',8,F('0.000085'),False),
 ('cone2970_projected_collar_closed_results.txt',8,F('0.000085'),True),
 ('cone2972_inner_collar_results.txt',11,F('0.00009'),False),
 ('cone2973_inner_collar_closed_results.txt',11,F('0.000089'),True)]:
 text=Path(base).read_text()
 header=text.splitlines()[0].split()
 c=list(map(F,header[4:8]));w=list(map(F,header[9:13]))
 assert len(c)==len(w)==4 and all(x==F(1,2**bits) for x in w)
 assert all(abs(x-y)<=z for x,y,z in zip(witness,c,w))
 distinct=witness[:3]+[1-F(1,2**24)]
 assert all(abs(x-y)<=z for x,y,z in zip(distinct,c,w))
 d=[tuple(map(int,row)) for row in re.findall(r'depth (\d+) pass (\d+) open (\d+)',text)]
 passed=sum(F(p,2**(i-4*bits)) for i,p,o in d)
 opened=sum(F(o,2**(i-4*bits)) for i,p,o in d)
 assert passed+opened==1 and (opened==0)==full
 m=re.search(r'tests (\d+) pass (\d+) open (\d+) lower (\S+)',text)
 tests,np,no,lo=m.groups();assert int(np)==sum(p for _,p,_ in d) and int(no)==sum(o for _,_,o in d)
 assert F(lo)>goal
 assert int(tests)==2*(int(np)+int(no))-16
 print(base,'pass/open volume',passed,opened,'witnesses contained; full',full)
 if full:
  print(' upper/lower ratio',float(F('0.000091609')/goal),'max pair angle deg',math.degrees(2*math.acos(float((1+c[3]-w[3])/2))))
for label,g,omega in [('outer',F('0.000085'),F('0.0000062')),('inner',F('0.000089'),F('0.0000065'))]:
 loss=(6*omega+129600*omega**2)/g
 assert loss<F(1,2)
 print(label,'local band',float(omega),'retained',float(1-loss),'ratio global half-band',float(omega/F('0.00000081')))
