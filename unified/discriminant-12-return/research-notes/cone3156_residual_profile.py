"""Exact volume ranking by depth and chart, no point gain assumptions."""
from cone3149_collar import *
p=Path('cone3155_resume_frontier.txt')
assert sha(p)=='855624f17219cc0e4eed69d9cd8df8b754f1dc37cabf939ca6c26b68198c2730'
counts=Counter();V=defaultdict(F)
for s in p.read_text().splitlines():
    ch,d,B=parse(s);k,v,w=classify(s)
    counts[ch,d,k]+=1;V[ch,d,k]+=v-w
print('chart depth class count exterior_pp exact_exterior_fraction')
for ch,d,k in sorted(counts):
    print(ch,d,k,counts[ch,d,k],float(100*V[ch,d,k]),V[ch,d,k])
print('top exterior-volume cohorts')
for key in sorted(V,key=V.get,reverse=True)[:8]:
    print(key, counts[key],float(100*V[key]))
