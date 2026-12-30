"""Exact G3051 rebase of degree-eight physical-coordinate hat proofs."""
from cone3073_physical_hat import *
import cone3051_growth_rebase as base
from types import SimpleNamespace
wide=SimpleNamespace(read=read8,scale=R8,D=8,zero=zero,corner_lower=corner8)
def chosen(face):
    name='aligned' if face else 'separated'
    C=json.loads(Path('cone3073_'+name+'_certificate.json').read_text())
    assert F(*C['model_scale'])==wide.scale
    return F(*C['rho'])*wide.scale,3073,wide,C
base.chosen=chosen
oldpath=base.Path
base.Path=lambda name:oldpath(name.replace('cone3051_','cone3075_'))
for face in (True,False):base.test(face)
