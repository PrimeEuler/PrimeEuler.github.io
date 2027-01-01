"""Exact open-domain classification: wholly local, partial collar, or exterior.
No numeric centers used for set containment. The covered volume calculation
agrees with the audited local_account method, but also tests whole-cell closure.
"""
from cone3103_partition import *
from cone3105_merge import inter,sha
import sys
S=1<<160
collars=[]
for name in ('aligned','separated'):
    q=json.loads(Path('cone3091_'+name+'_certificate.json').read_text())
    collars.append(tuple((F(a,S),F(b,S)) for a,b in q['canonical_box']))
assert inter(*collars)==0
def classify(s):
    ch,d,B=parse(s)
    if ch!=2:return 'E',vol(B),F(0)
    Q=tuple((F(a,N),F(b,N)) for a,b in B)
    v=vol(B)
    vv=sum(inter(Q,C) for C in collars);assert vv<=v
    if vv==v:
        # Positive-volume box cannot straddle disjoint collars. Exact containment.
        assert any(all(a<=x<y<=b for (x,y),(a,b) in zip(Q,C)) for C in collars)
        return 'I',v,v
    return ('X' if vv else 'E'),v,vv
def account(path,J=None):
    rows=Path(path).read_text().splitlines();V=defaultdict(F);c=Counter();local=F(0)
    for s in rows:
        k,v,w=classify(s);V[k]+=v;c[k]+=1;local+=w
    if J is not None:
        assert sha(path)==J['frontier_sha256'] and len(rows)==J['frontier_count']
        assert sum(V.values())==F(*J['gain_open'])
        assert local==sum(F(*v) for v in J['local_intersection'])
    exterior=sum(V.values())-local
    print(path,'counts',dict(c),'volumes',dict(V),'exact exterior',exterior,'exterior pp',float(100*exterior))
    print('SET COVER CLOSED:',c['X']==c['E']==0)
    return c,V,exterior
if __name__=='__main__':
    p=sys.argv[1];J=json.loads(Path(sys.argv[2]).read_text()) if len(sys.argv)>2 else None
    account(p,J)
