"""Fixed canonical collars: aligned Bernstein + direct canonical separated."""
from cone3069_degree8_remainder import *
import cone3051_growth_rebase as base
from cone3080_canonical_proof import canonical_data
from types import SimpleNamespace
wide=SimpleNamespace(read=read8,scale=R8,D=8,zero=zero,corner_lower=corner8)
def chosen(face):
    assert face
    C=json.loads(Path('cone3081_aligned_certificate.json').read_text())
    assert F(*C['model_scale'])==wide.scale
    return F(*C['rho'])*wide.scale,3081,wide,C
base.chosen=chosen
oldpath=base.Path
base.Path=lambda name:oldpath(name.replace('cone3051_','cone3083_'))
base.test(True)
base.Path=oldpath
C=json.loads(Path('cone3080_separated_certificate.json').read_text())
rho=F(*C['rho']);r=rho*R8
H,tails,*_=canonical_data()
def mag(i,j):
    key=min(i,j),max(i,j)
    return sum((ab(v.r)+ab(v.i))*rho**sum(e) for e,v in H[key].items())+F(sum(tails[key]),S)*rho**9
b=corner8(H,tails,rho);bmax=max(sum(mag(i,j) for j in range(1,4)) for i in range(1,4))
assert b>0 and b==F(*C['B_lower'])
m=F(*C['det_growth'])/bmax**3;assert 0<m*4*r*r<b
vnorm2=sum(mag(i,0)**2 for i in range(1,4))/b**2
T,_=loadT(False);tn=sum(ab(z.r)**2+ab(z.i)**2 for row in T for z in row)
ki=(m/(tn*(4+vnorm2))*S).__floor__();assert ki>0
J=json.loads(Path('cone3076_canonical_root.json').read_text())
roots=[I.raw(*a) for a in J['canonical_root_box']]
cc=[I.raw(*a) for a in J['canonical_center_box']]
ir=(r*S).__floor__();fix=ir-max((a-b).absup() for a,b in zip(roots,cc))
Q=[base.inc(z,fix) for z in cc]
assert all(-S<=a.a<=a.b<=S and base.inside(b,a) and (a-b).absup()<=ir for a,b in zip(Q,roots))
assert F(fix,S)>F(3,100)
print('separated source gate 3080, moving radius',float(r),'fixed canonical radius',float(F(fix,S)))
print('separated B lower',float(b),'B upper',float(bmax),'Schur growth',float(m),'eigenvalue growth lower numerator / 2^160',ki,'approx',float(F(ki,S)))
Path('cone3083_separated_certificate.json').write_text(json.dumps({
    'source':3080,'coordinate_system':'canonical_direct','moving_radius':[r.numerator,r.denominator],
    'canonical_halfwidth':fix,'canonical_box':[[z.a,z.b] for z in Q],
    'lambda_growth_numerator':ki,'B_lower':[b.numerator,b.denominator],
    'B_upper':[bmax.numerator,bmax.denominator]},indent=2)+'\n')
# G3028 nominal reserve: cover both exact source decimals and their binary64 values.
centers=['-.03992269','-.11944161','.92229074','.91171582']
for conv in (F,lambda s:F(float(s))):
    h=conv('.03')
    assert all(F(a.a,S)<=conv(c)-h<conv(c)+h<=F(a.b,S) for a,c in zip(Q,centers))
    margin=min(min(conv(c)-h-F(a.a,S),F(a.b,S)-conv(c)-h) for a,c in zip(Q,centers))
    print('G3028 original separated reserve contained, extra margin',float(margin))
