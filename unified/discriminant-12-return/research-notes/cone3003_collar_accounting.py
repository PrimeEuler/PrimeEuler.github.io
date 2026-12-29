"""Exact accounting for new complete global cover and restricted complement cover."""
from fractions import Fraction as F
from pathlib import Path
import re,sys
T=F(sys.argv[1]);mode=sys.argv[2];paths=sys.argv[3:]
cc=(F(17,256),F(-25,256),F(-183,256),F(255,256));ww=(F(1,256),)*4
collar=(2,cc,ww,32)
def volume(B):return F(1,2**(B[3]+1))
def inside(a,b):return a[0]==b[0] and all(abs(x-y)+u<=v for x,y,u,v in zip(a[1],b[1],a[2],b[2]))
def disjoint(a,b):return a[0]!=b[0] or any(abs(x-y)>=u+v for x,y,u,v in zip(a[1],b[1],a[2],b[2]))
def boxes(txt,prior=None):
    out=[];chart=None
    for ln in txt.splitlines():
        if ln.startswith('unresolved task'):chart=int(ln.split()[4])
        elif ln.startswith('box '):
            a=ln.split();d=int(a[1]);v=tuple(F(float.fromhex(x)) for x in a[2:]);c,w=v[:4],v[4:]
            assert chart in [0,2] and len(c)==len(w)==4
            assert all(u>0 and u.numerator==1 and u.denominator&(u.denominator-1)==0 for u in w)
            assert sum(u.denominator.bit_length()-1 for u in w)==d
            assert all(abs(x)+u<=1 for x,u in zip(c,w))
            assert all((x/u).denominator==1 and (x/u).numerator%2==1 for x,u in zip(c,w) if u<1)
            B=(chart,c,w,d)
            assert all(disjoint(B,A) for A in out)
            if prior is not None:assert sum(inside(B,A) for A in prior)==1
            if mode=='complement':assert disjoint(B,collar)
            if mode=='collar':assert inside(B,collar)
            out.append(B)
    return out
prior=None;remain=F(1)
if mode=='complement':
    prior=boxes(Path('cone2991_exclusion_partition_results.txt').read_text())
    remain=sum(map(volume,prior));assert remain+volume(collar)==1
elif mode=='collar':
    prior=boxes(Path('cone3002_collar_input.txt').read_text()); remain=sum(map(volume,prior));assert remain==volume(collar)
elif mode!='global':raise ValueError(mode)
initial=remain;tests=passed=comp=0;lo=F(100)
for p in paths:
    s=Path(p).read_text()
    assert float(re.search(r'^target (\S+)',s,re.M)[1])==float(T)
    rows=[tuple(map(int,m)) for m in re.findall(r'^depth (\d+) pass (\d+) open (\d+)$',s,re.M)]
    done=sum((F(g,2**(d+1)) for d,g,o in rows),F(0));op=sum((F(o,2**(d+1)) for d,g,o in rows),F(0))
    assert done+op==remain
    nxt=boxes(s,prior);assert sum(map(volume,nxt))==op
    assert ('FULL YES' in s)==(op==0)
    n,k=map(int,re.search(r'tests (\d+) passed (\d+)',s).groups());assert k==sum(g for _,g,_ in rows)
    c=int(re.search(r'componentwise accepted (\d+)',s)[1]);assert 0<=c<=k
    if done:
        b=F(re.search(r'certified sigma lower \(covered only\) (\S+)',s)[1]);assert b>T;lo=min(lo,b)
    print(p,'new cover',done,'remaining',op,'frontier boxes',len(nxt))
    remain=op;prior=nxt;tests+=n;passed+=k;comp+=c
print('mode',mode,'tests',tests,'accepted',passed,'componentwise accepted',comp,'covered',initial-remain,'remaining',remain,'smallest lower',float(lo))
if mode=='global' and remain==0:
    w=F('0.0000065');loss=(6*w+129600*w*w)/T
    assert loss<F(1,2)
    print('FULL global floor',T,'half-band',float(w),'retained',float(1-loss),'ratio previous',float(w/F('0.0000059')))
if mode=='complement' and remain==0:
    r=Path('cone2988_stationary_krawczyk_results.txt').read_text()
    a,b=map(int,re.search(r'root sigma bracket numerators / 10\^32 (\d+) (\d+)',r).groups())
    assert F(b,10**32)<T
    c=__import__('ast').literal_eval(re.search(r'center integer numerators / 2\^160 (\[.*\])',r)[1])
    e=int(re.search(r'root distance numerator / 2\^160 <= (\d+)',r)[1])
    assert all(abs(F(x,2**160)-y)+F(e,2**160)<z for x,y,z in zip(c[:3],cc[:3],ww[:3]))
    assert cc[3]+ww[3]==1
    print('FULL complement: all global minima in chart2 collar (up to covering chart symmetries); strict local root gives upper below threshold')

if mode=='collar' and remain==0:
    w=F('0.0000066');loss=(6*w+129600*w*w)/T;assert loss<F(1,2)
    print('FULL with G3001 complement',T,'half-band',float(w),'retention',float(1-loss))
