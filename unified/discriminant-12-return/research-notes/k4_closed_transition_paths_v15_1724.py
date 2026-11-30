import sympy as s
from itertools import product
p,r,q=s.symbols('p r q', integer=True, nonnegative=True)
W=(p+1)*(q+1)
assert s.expand((r+1)*W-r*W-W)==0
n,l=s.symbols('n l', integer=True, nonnegative=True)
up=(n-l)*(n+l+1); down=(n-l-1)*(n+l)
assert s.expand((up+down)/2-(n*n-l*(l+1)))==0
assert s.expand(up-down-2*n)==0
assert s.expand(up-((n+s.Rational(1,2))**2-(l+s.Rational(1,2))**2))==0
assert s.expand(down-((n-s.Rational(1,2))**2-(l+s.Rational(1,2))**2))==0
assert s.expand(((n+1)**2+(n-1)**2)/2-(n*n+1))==0
# Apply actual Fock edges, retaining squared amplitude as exact integer.
def step(o,ops):
 o=list(o); w=1
 for i,d in ops:
  if d==1: o[i]+=1; w*=o[i]
  else:
   if o[i]==0:return None,0
   w*=o[i];o[i]-=1
 return tuple(o),w
L=[(1,-1),(0,1)]; R=[(3,-1),(2,1)]
def P(i,j):return [(i,1),(j+2,1)]
def adj(e):return [(i,-d) for i,d in reversed(e)]
def path(o,*edges):
 w=1
 for e in edges:
  o,v=step(o,e);w*=v
  if not w:return None,0
 return o,w
count=0
for n0 in range(1,13):
 for p0,q0 in product(range(n0),repeat=2):
  o=(p0,n0-1-p0,q0,n0-1-q0)
  for j in range(2):
   for perm in (False,True):
    if not perm: A,B,C=L,P(1,j),P(0,j); r0=o[1]; W0=(o[0]+1)*(o[j+2]+1)
    else: A,B,C=R,P(j,1),P(j,0); r0=o[3]; W0=(o[j]+1)*(o[2]+1)
    end,w=path(o,B,A,adj(C)); assert end==o and w==((r0+1)*W0)**2
    end,w=path(o,A,B,adj(C)); assert w==(r0*W0)**2 and (end==o if r0 else end is None)
    count+=1
  end,w=path(o,P(0,0),P(1,1),adj(P(0,1)),adj(P(1,0))); assert end==o and w==s.prod(x+1 for x in o)**2
print('PASS',count,'mixed path pairs and 650 radial diamonds; exact integer squared amplitudes')
print('PASS scalar radial midpoint n^2-l(l+1), difference 2n; collective midpoint n^2+1')
