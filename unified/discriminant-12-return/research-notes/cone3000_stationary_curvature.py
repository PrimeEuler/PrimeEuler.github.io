"""Certified curvature at the exact stationary root, not merely the earlier dyadic witness."""
from cone2988_stationary_krawczyk import I,S,det,evalall
from pathlib import Path
import re,ast
s=Path('cone2988_stationary_krawczyk_results.txt').read_text()
c=ast.literal_eval(re.search(r'center integer numerators / 2\^160 (\[.*\])',s)[1])
e=int(re.search(r'root distance numerator / 2\^160 <= (\d+)',s)[1])
F,J,st,n=evalall([I.raw(x-e,x+e) for x in c])
assert n.a>0
normal=st/n;assert normal.b<0
H=[[J[i][j]/n for j in range(3)] for i in range(3)]
floor=I.rat(3,10**6)
P=[[H[i][j]-(floor if i==j else 0) for j in range(3)] for i in range(3)]
minors=[det([r[:k] for r in P[:k]]) for k in (1,2,3)]
assert all(x.a>0 for x in minors)
lo=I.rat(-5474928,10**13);hi=I.rat(-5474927,10**13)
assert normal.a>lo.b and normal.b<hi.a
# deliberately wider rational bounds than display, exact via endpoints
print('lambda_t at exact root',normal.show())
print('tangent Hessian lower >3e-6; shifted principal minors',[x.show() for x in minors])
print('positive local half-angle coefficient A=-lambda_t',(-normal).show())
print('IFT local stationary branch retains same first normal derivative after optimizing tangent coordinates')
