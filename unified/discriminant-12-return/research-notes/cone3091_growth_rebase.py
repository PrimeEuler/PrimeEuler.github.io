"""Fixed canonical collars, including explicit containment of pinned G3028 centers."""
from cone3069_degree8_remainder import *
import cone3051_growth_rebase as base
from types import SimpleNamespace
wide=SimpleNamespace(read=read8,scale=R8,D=8,zero=zero,corner_lower=corner8)
def chosen(face):
    assert face
    options=[]
    for n in (3095,3094,3093,3090,3089,3085):
        p=Path('cone'+str(n)+'_aligned_certificate.json')
        if p.exists():
            C=json.loads(p.read_text());assert F(*C['model_scale'])==R8
            options.append((F(*C['rho'])*R8,n,wide,C))
    assert options
    return max(options,key=lambda z:(z[0],F(*z[-1]['det_growth'])))
base.chosen=chosen
oldpath=base.Path
base.Path=lambda name:oldpath(name.replace('cone3051_','cone3091_'))
base.test(True)
base.Path=oldpath
# Separated G3083 result, exactly as verified in R837.
C=json.loads(Path('cone3083_separated_certificate.json').read_text())
Path('cone3091_separated_certificate.json').write_text(json.dumps(C,indent=2)+'\n')
def contained(name,centers,h):
    C=json.loads(Path('cone3091_'+name+'_certificate.json').read_text())
    Q=[(F(a,S),F(b,S)) for a,b in C['canonical_box']]
    margins=[];free_margins=[]
    for conv in (F,lambda z:F(float(z))):
        for j,(c,(a,b)) in enumerate(zip(centers,Q)):
            l=max(F(-1),conv(c)-conv(h));u=min(F(1),conv(c)+conv(h))
            margins.append(min(l-a,b-u))
            if l!=a or l!=F(-1):free_margins.append(l-a)
            if u!=b or u!=F(1):free_margins.append(b-u)
    m=min(margins);print(name,'reserve center',centers,'containment',m>=0,'min extra margin',float(m),'nonshared-boundary margin',float(min(free_margins)))
    return m>=0
# G3028 exact source values, decimal and binary64; clipped at chart boundary.
a=['.07957169249','-.07716614991','-.89663429039','1.']
s=['-.03992269','-.11944161','.92229074','.91171582']
p=['-.03992269345652078','-.11944161553886179','.9222907314172841','.9117158202393219']
aligned=contained('aligned',a,'.03')
assert contained('separated',s,'.03') and contained('separated',p,'.03')
print('G3028 local reserves: aligned',aligned,'separated True')
