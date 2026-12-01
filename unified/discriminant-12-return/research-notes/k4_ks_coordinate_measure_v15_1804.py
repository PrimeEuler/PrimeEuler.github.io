import sympy as s
from itertools import product
from collections import defaultdict
I=s.I
# Normal order via recursive CCR on words (mode, creation sign).
def norm(word):
    for j in range(len(word)-1):
        a,b=word[j:j+2]
        if (a[1]<b[1]) or (a[1]==b[1] and a[0]>b[0]):
            out=norm(word[:j]+(b,a)+word[j+2:])
            if a[0]==b[0] and a[1]==-1 and b[1]==1:
                for k,v in norm(word[:j]+word[j+2:]).items():out[k]=out.get(k,0)+v
            return out
    return {word:1}
def add(*ops):
    d=defaultdict(lambda:s.S(0))
    for o in ops:
        for k,v in o.items():d[k]+=v
    return {k:s.simplify(v) for k,v in d.items() if s.simplify(v)!=0}
def scale(c,o):return add({k:c*v for k,v in o.items()})
def mul(a,b):return add(*({k:c*d*v for k,v in norm(t+u).items()} for t,c in a.items() for u,d in b.items()))
def adj(a):return add({tuple((i,-d) for i,d in reversed(t)):s.conjugate(c) for t,c in a.items()}) if all(len(t)<=1 for t in a) else add(*(scale(s.conjugate(c),norm(tuple((i,-d) for i,d in reversed(t)))) for t,c in a.items()))
def comm(a,b):return add(mul(a,b),scale(-1,mul(b,a)))
def mode(i,d):return {((i,d),):s.S(1)}
a,b,c,d=[mode(i,-1) for i in range(4)]
w=[add(a,adj(d)),add(b,scale(-1,adj(c)))]
for i,j in product(range(2),repeat=2):
    assert not comm(w[i],w[j]);assert not comm(w[i],adj(w[j]))
pauli=[s.Matrix([[0,1],[1,0]]),s.Matrix([[0,-I],[I,0]]),s.diag(1,-1)]
def bil(v,M):return add(*(scale(M[i,j],mul(adj(v[i]),v[j])) for i,j in product(range(2),repeat=2)))
X=[bil(w,M) for M in pauli]; rho=bil(w,s.eye(2))
J=[scale(s.Rational(1,2),add(bil([a,b],M),scale(-1,bil([c,d],M)))) for M in pauli]
P=[mul(adj(u),adj(v)) for u,v in product([a,b],[c,d])]
p,q,r,t=P
T=[scale(1/s.sqrt(2),add(t,scale(-1,p))),scale(I/s.sqrt(2),add(p,t)),scale(1/s.sqrt(2),add(q,r))]
V=[add(o,adj(o)) for o in T]
for i in range(3):assert X[i]==add(scale(s.sqrt(2),V[i]),scale(2,J[i]))
assert not add(*(mul(o,o) for o in X),scale(-1,mul(rho,rho)))
for i,j in product(range(3),repeat=2):assert not comm(X[i],X[j])
print('PASS 8 complex-coordinate commutators, 3 KS vector identities, radial identity, 9 Cartesian commutators')
# radial moments under flat 4D oscillator measure and physical KS measure.
z=s.symbols('z',positive=True)
for name,pol in [('vacuum',s.S(1)),('singlet',(z-2)**2/2)]:
    for power in [1,2]:
        def moment(k):return s.integrate(z**(power+k)*s.exp(-z)*pol,(z,0,s.oo))/s.integrate(z**power*s.exp(-z)*pol,(z,0,s.oo))
        m2,m4=moment(2),moment(4)
        ratio=s.Rational(6,5)*m4/m2**2
        print(name,'flat' if power==1 else 'physical',m2,m4,ratio)
        assert ratio=={('vacuum',1):4,('vacuum',2):3,('singlet',1):s.Rational(11,4),('singlet',2):s.Rational(96,49)}[name,power]
print('PASS 4 exact radial moment ratios')
