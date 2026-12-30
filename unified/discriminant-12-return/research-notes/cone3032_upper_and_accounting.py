"""Feasible upper bound across whole frequency slab and exact dyadic cover accounting."""
from fractions import Fraction as F
from collections import Counter
import subprocess
from pathlib import Path
import numpy as np
import sys,re
def point_upper():
    q=[.07957169249,-.07716614991,-.89663429039,1.]
    out=subprocess.run(['./cone3028_taylor_cover','matrix'],input='2 '+' '.join(map(str,q))+'\n',text=True,capture_output=True,check=True)
    a=np.fromstring(out.stdout,sep=' ').reshape(32,4,4);A=a[:,:,0]+1j*a[:,:,1]
    v=np.linalg.svd(A)[2][-1].conj()
    # Floats are fixed exact binary rationals, including emitted round-trip decimals.
    vv=[(F(float(x.real)),F(float(x.imag))) for x in v];den=sum(x*x+y*y for x,y in vv)
    num=F(0)
    for row in a:
        re=im=er=ei=F(0)
        for (r,i,dr,di),(x,y) in zip(row,vv):
            r,i,dr,di=map(lambda x:F(float(x)),(r,i,dr,di))
            re+=r*x-i*y;im+=r*y+i*x
            er+=dr*abs(x)+di*abs(y);ei+=dr*abs(y)+di*abs(x)
        num+=(abs(re)+er)**2+(abs(im)+ei)**2
    e=F(12,10**10);upper=F('0.0003767')
    assert num<(upper-e)**2*den
    print('slab uniform feasible upper (including polynomial tail) <',float(upper),'squared ratio enclosure',float(num/den),flush=True)
    assert upper<F('0.000377')
def accounting(result,frontier):
    s=Path(result).read_text()
    m=re.search(r'tests (\d+) pass (\d+) reserved (\d+) unresolved (\d+)',s);tests,p,h,o=map(int,m.groups())
    rows=[tuple(map(int,x)) for x in re.findall(r'depth (\d+) pass (\d+) reserve (\d+) open (\d+)',s)]
    P,H,O=[sum(F(x[col],2**(x[0]+1)) for x in rows) for col in (1,2,3)]
    assert P+H+O==1 and p+h+o==128+tests-p
    C=Counter();V=F(0);unique=set()
    for line in Path(frontier).read_text().splitlines():
        a=line.split();ch,d=map(int,a[:2]);q=[F(float.fromhex(v)) for v in a[2:]];c=q[:4];w=q[4:]
        assert ch in (0,2) and all(v>0 and abs(x)+v<=1 for x,v in zip(c,w))
        prod=F(1)
        for v in w:prod*=v
        assert prod==F(1,2**d)
        assert tuple([ch]+q) not in unique;unique.add(tuple([ch]+q));V+=prod/2;C[d]+=1
    assert len(unique)==o and V==O and all(C[d]==n for d,_,__,n in rows)
    print(result,'exact passed/reserved/open fractions',P,H,O,'percent excluded',100*float(P),'frontier leaves',o,'exact tree and volume pass',flush=True)
if __name__=='__main__':
    point_upper()
    for i in range(1,len(sys.argv),2):accounting(sys.argv[i],sys.argv[i+1])
