from fractions import Fraction as F
for D in range(2,101):
    weights=[a*(D-a) for a in range(1,D)]
    assert sum(weights)==D*(D*D-1)//6
    assert sum(F(w)*(F(2*a,D)-1)**2 for a,w in enumerate(weights,1))/sum(weights)==F(D*D-4,5*D*D)
    for a,w in enumerate(weights,1):
        beta=F(2*a,D)-1
        assert 1-beta*beta==F(4*w,D*D)
        assert F(4*(2*a)*(2*D-2*a),(2*D)**2)==1-beta*beta
    assert sum(F(w)*F((2*a-D)**2,4*w) for a,w in enumerate(weights,1))/sum(weights)==F(D-2,2*(D+1))
print('PASS: D=2..100; 4950 link identities and refinement controls; 297 sum identities')
for D in [4,8,16,32]:
    print(D, F(D*D-4,5*D*D), F(D-2,2*(D+1)))
