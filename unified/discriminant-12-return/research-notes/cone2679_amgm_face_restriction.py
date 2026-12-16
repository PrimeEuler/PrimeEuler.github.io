"""Native AMGM list-deletion projections and STF compressed Hessian.
Exact rational tests, no model dynamics presumed.
"""
import sympy as s
from itertools import combinations,permutations
from random import Random
rng=Random(2679)
def H(k): return s.eye(k)-s.ones(k)/k
def P(k,A):
    a=s.zeros(k,1)
    for i in A:a[i]=1
    return s.diag(*list(a))-a*a.T/len(A)
def Mtest(k):
    X=s.Matrix(k,k,lambda i,j:rng.randint(-3,3))
    return tf(H(k)*(X+X.T)*H(k)/2,H(k))
def tf(X,h):return X-s.trace(X)/s.trace(h)*h
def K(M,p,h):return tf((M*p+p*M)/2,h)
count=0
for k in range(2,11):
    d=k-1;h=H(k);one=s.ones(k,1)
    p_sum=s.zeros(k);n_sum=s.zeros(k)
    for i in range(k):
        A=tuple(j for j in range(k) if j!=i)
        p=P(k,A);u=h[:,i];nn=u*u.T/(u.dot(u))
        assert p==h-nn and p*p==p and p*h==p and p*one==s.zeros(k,1)
        assert u.dot(u)==s.Rational(d,k)
        # explicitly build deletion + recenter map R
        E=s.eye(k)[list(A),:]; R=H(d)*E
        assert R.T*R==p and R*R.T==H(d)
        # plain omission without recentering differs by a normal rank-one piece
        raw=h*E.T*E*h
        assert raw==h-s.Rational(d,k)*nn
        p_sum+=p;n_sum+=nn
        count+=1
        for j in range(i):
            v=h[:,j]
            assert (u.dot(v))**2/(u.dot(u)*v.dot(v))==s.Rational(1,d*d)
            assert u.dot(v)<0
    assert p_sum==s.Rational(k*(d-1),d)*h
    assert n_sum==s.Rational(k,d)*h
    # all retained sizes, exact sector projection and eigenspaces.
    for m in range(2,k+1):
        A=tuple(range(m));p=P(k,A);q=h-p;r=k-m;t=m-1
        assert p*p==p and q*q==q and p*q==s.zeros(k)
        assert s.trace(p)==t and s.trace(q)==r
        M=Mtest(k)
        assert s.trace(M)==0 and M*one==s.zeros(k,1)
        if r==0:
            assert K(M,p,h)==M
            continue
        U=p*M*p-s.trace(p*M)/t*p
        W=q*M*q-s.trace(q*M)/r*q
        V=p*M*q+q*M*p
        B=s.trace(p*M)/t*p+s.trace(q*M)/r*q
        assert U+W+V+B==M
        assert K(U,p,h)==U and K(W,p,h)==s.zeros(k)
        assert K(V,p,h)==V/2 and K(B,p,h)==s.Rational(r,d)*B
        assert s.trace(M*K(M,p,h))==s.trace(p*M*M)
        arr=[U,W,V,B]
        for i in range(4):
            for j in range(i):assert s.trace(arr[i]*arr[j])==0
        # independent rank check of block dimension formula
        assert (t*(t+1)//2-1)+(r*(r+1)//2-1)+r*t+1==d*(d+1)//2-1
        count+=1
        for j in range(1,m+1):
            A2=A[:j];p2=P(k,A2)
            assert p*p2==p2 and p2*p==p2
            E=s.eye(k)[list(A),:];E2=s.eye(m)[list(range(j)),:];Ef=s.eye(k)[list(A2),:]
            assert H(j)*E2*H(m)*E==H(j)*Ef
            count+=1
print('rational deletion, nesting, frame, block and rank controls',count,'PASS')
# Explicit K4 face in orthonormal Hadamard shape coordinates.
B=s.Matrix([[1,1,1],[1,-1,-1],[-1,1,-1],[-1,-1,1]])/2
assert B.T*B==s.eye(3) and B*B.T==H(4)
for i in range(4):
    p=B.T*P(4,tuple(j for j in range(4) if j!=i))*B
    v=B[i,:].T*2
    assert p==s.eye(3)-v*v.T/3
    print('K4 omitted factor',i+1,'normal (scaled sqrt3)',list(v),'projector',p.tolist())
# Native S4 acts by signed permutations on this Hadamard shape frame.
for perm in permutations(range(4)):
    T=B.T*s.eye(4)[list(perm),:]*B
    assert T.T*T==s.eye(3) and all(x in (-1,0,1) for x in T)
    assert all(sum(abs(x) for x in T.row(j))==1 for j in range(3))
print('all 24 factor permutations are signed spatial permutations')
# Directional ambiguity, tetrahedral covariance alone cannot extend the four faces.
x,y,z=s.symbols('x y z',real=True);u=s.Matrix([x,y,z]);D=s.diag(x*x,y*y,z*z)-u.dot(u)*s.eye(3)/3
for perm in permutations(range(4)):
    T=B.T*s.eye(4)[list(perm),:]*B;v=T*u
    Dt=s.diag(*[a*a for a in v])-v.dot(v)*s.eye(3)/3
    assert Dt==T*D*T.T
for i in range(4):
    v=B[i,:].T*2
    assert D.subs(dict(zip((x,y,z),v)))==s.zeros(3)
M=s.diag(0,1,-1);Da=D.subs({x:1,y:0,z:0})
assert tf(Da*M+M*Da,s.eye(3))==-s.Rational(2,3)*M
print('tetrahedral-covariant quadratic extension obstruction PASS: correction zero on all four faces, nonzero on Cartesian axis')
# Uncentered omission vs native recenter vs restriction of both tensor slots.
d=s.Integer(3);lam=d/(d+1)
print('K4 squared speeds T,V,S for centered face:',1,s.Rational(1,2),1/d)
print('K4 uncentered omission:',1,1-lam/2,1-lam*(d-1)/d,'equivalent eta',d*(2-lam)/4)
print('K4 two-sided face restriction:',1,0,1/d)
# Inversion-even normalized material energies preserve all shape symmetries for a continuum of alpha.
e,al=s.symbols('eps alpha',real=True)
A=(s.exp(4*e)+2*s.exp(-2*e))/3;Ar=A.subs(e,-e)
base=s.series(A*Ar,e,0,3).removeO()
coef=s.simplify(s.diff(base**(al/2),e,2).subs(e,0)/2)
assert coef==4*al
print('inversion-even shape energy along diag(2,-1,-1), quadratic coeff',coef,', eta=3 alpha/2')
# AM of inversion maps harmonic, not GM; exact rational point with fixed product
vals=[s.Integer(2),s.Integer(3),s.Rational(1,6)]
am=sum(vals)/3;ari=sum(1/v for v in vals)/3
assert s.prod(vals)==1 and am>1 and ari>1 and am!=ari
print('reciprocal counterexample AM,G,AM_inverse,H:',am,1,ari,1/ari)
# K4 -> K_m hierarchy on the three-dimensional log shape space.
for m in range(4,0,-1):
    t=m-1;r=4-m
    spectrum={}
    def add(ev,mult):
        if mult>0:spectrum[ev]=spectrum.get(ev,0)+mult
    if r==0:add(1,5)
    elif t==0:add(0,5)
    else:
        add(1,t*(t+1)//2-1);add(0,r*(r+1)//2-1)
        add(s.Rational(1,2),t*r);add(s.Rational(r,3),1)
    assert sum(spectrum.values())==5
    print('K4 retained factors',m,'squared-symbol spectrum/multiplicity',spectrum)
# Native K4 directions: balanced 2+2 partition, edge, face normal.
eye=s.eye(4);one=s.ones(4,1)
axes=set();edges=set();faces=set()
def signed(v):
    v=tuple(int(x) for x in v)
    return {v,tuple(-x for x in v)}
for i,j in combinations(range(4),2):
    u=eye[:,i]+eye[:,j]-one/2
    axes|=signed(B.T*u)
    edges|=signed(B.T*(eye[:,i]-eye[:,j]))
for i in range(4):faces|=signed(2*B.T*eye[:,i])
assert (len(axes),len(edges),len(faces))==(6,12,8)
for expected,g in zip((1,2,3),(axes,edges,faces)):
    assert all(sum(vv*vv for vv in v)==expected and all(vv in (-1,0,1) for vv in v) for v in g)
print('6 axis + 12 edge + 8 face-normal oriented directions; nonzero coordinate amplitudes 1,1/sqrt2,1/sqrt3')
# Exact positive spherical moment rule through degree 7 on these directions.
# Weight per oriented point; require constant, x^4, x²y²z² moments.
wa,wb,wc=s.symbols('w_a w_b w_c')
weights=s.solve([6*wa+12*wb+8*wc-1,2*wa+2*wb+8*wc/9-s.Rational(1,5),
                 8*wc/27-s.Rational(1,105)],(wa,wb,wc))
assert weights=={wa:s.Rational(1,21),wb:s.Rational(4,105),wc:s.Rational(9,280)}
def df(j):
    return s.Integer(1) if j<=0 else s.factorial2(j)
def mom(i,j,k):
    power=(i,j,k)
    val=s.S.Zero
    for supp,grp,w in zip((1,2,3),(axes,edges,faces),(weights[wa],weights[wb],weights[wc])):
        val+=w*sum(s.prod(s.Rational(v[p],1)**power[p] for p in range(3)) for v in grp)/s.Integer(supp)**s.Rational(sum(power),2)
    return val
mom_count=0
for i in range(8):
    for j in range(8-i):
        for k in range(8-i-j):
            expected=0 if any(p%2 for p in (i,j,k)) else df(i-1)*df(j-1)*df(k-1)/df(i+j+k+1)
            assert s.simplify(mom(i,j,k)-expected)==0
            mom_count+=1
print('positive native-direction spherical moment weights per point',weights,'all monomials total degree <=7:',mom_count,'PASS')
# Equal weight non-isotropy at fourth order.
equal4=(2+2+s.Rational(8,9))/26
assert equal4!=s.Rational(1,5)
print('equal-weight x^4',equal4,'vs spherical',s.Rational(1,5))
# Exact angular readout of quadratic and cubic STF invariants, including
# off-diagonal matrices, at these actual 26 directions.
for _ in range(25):
    W=s.Matrix(3,3,lambda i,j:rng.randint(-5,5))
    W=tf((W+W.T)/2,s.eye(3))
    vals={2:s.S.Zero,3:s.S.Zero}
    for supp,grp,w in zip((1,2,3),(axes,edges,faces),(weights[wa],weights[wb],weights[wc])):
        for v in grp:
            v=s.Matrix(v);qn=(v.T*W*v)[0]/supp
            for power in (2,3):vals[power]+=w*qn**power
    assert vals[2]==s.Rational(2,15)*s.trace(W*W)
    assert vals[3]==s.Rational(8,105)*s.trace(W**3)
print('25 exact arbitrary STF directional-invariant controls PASS (quadratic 2/15, cubic 8/105)')
