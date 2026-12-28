"""The 12-direction odd-fiber maximum is attained exactly; even-channel filter."""
import itertools as it
import sympy as s
from cone2899_static_quartic import static_reduced,u,v
t=s.symbols('t',real=True)
slopes=[t,(t+1)/(1-t),-1/t,(t-1)/(1+t)]
slopes=list(map(s.cancel,slopes))
a=1-6*t*t+t**4;b=4*t*(1-t*t)
# First and second zero odd outputs are four line pencils, with these common slopes.
for m in slopes:
    assert s.cancel(b*(1-6*m*m+m**4)-4*a*m*(1-m*m))==0
# No slope is 0,+1,-1 or vertical when t(t²-1)!=0.  Different slopes meet exactly once.
P={}
for i,j in it.permutations(range(4),2):
    m,n=slopes[i],slopes[j]
    U=s.cancel((-1-m)/(m-n));V=s.cancel(n*U-1)
    assert s.cancel(V-m*(U+1))==0
    assert s.cancel(V-(n*U-1))==0
    P[i,j]=(U,V)
assert len(P)==12
# Verify only t=0,+/-1 possible coordinate collisions by both rational differences.
def num(z):return s.Poly(s.cancel(z).as_numer_denom()[0],t,domain=s.QQ)
def remove_excluded(g):
    g=g.monic()
    for h in [s.Poly(t,t),s.Poly(t-1,t),s.Poly(t+1,t)]:
        while g.degree()>0 and g.rem(h).is_zero:g=g.exquo(h)
    return g
for k1,k2 in it.combinations(P,2):
    g=s.gcd(*[num(x-y) for x,y in zip(P[k1],P[k2])])
    assert remove_excluded(g).count_roots(-s.oo,s.oo)==0
print('r=s=0, b!=0: exactly 12 distinct real directions, explicit rational formula')
# Even channel rows: use polynomial coefficient sums and rational substitution.
M=static_reduced(); E=M*s.Matrix([a,b])
Vs={k:[s.cancel(E[row].subs({u:U,v:V},simultaneous=True)) for row in [0,2,4,6]] for k,(U,V) in P.items()}
hist={};unresolved=[]
for k1,k2 in it.combinations(P,2):
    g=s.Poly(0,t,domain=s.QQ)
    for j,(x,y) in enumerate(zip(Vs[k1],Vs[k2])):
        g=s.gcd(g,num(x-y))
        if not g.is_zero and remove_excluded(g).count_roots(-s.oo,s.oo)==0:
            hist[j+1]=hist.get(j+1,0)+1
            break
    else:unresolved.append((k1,k2,s.factor(g.as_expr())))
print('pair separations by prefix of even rows',hist)
print('unresolved',unresolved)
assert sum(hist.values())+len(unresolved)==66
assert not unresolved
print('all 66 distinct candidate pairs separated for every real t with t(t²-1)!=0')
