"""Rebase successful G3063/3065 moving boxes using exact G3051 construction.
No disjoint global volume accounting is implied."""
from cone3063_wide_hat_psd import *
import cone3051_growth_rebase as base
from types import SimpleNamespace
def readwide(face):
    H,t,*_=extended(face,'cone3061','cone3061');return H,t
wide=SimpleNamespace(read=readwide,scale=F(1,64),D=6,zero=zero,corner_lower=corner_lower)
def chosen(face):
    name='aligned' if face else 'separated'
    C=json.loads(Path('cone3065_'+name+'_certificate.json').read_text())
    assert F(*C['model_scale'])==wide.scale
    return F(*C['rho'])*wide.scale,3065,wide,C
# Reuse the exact routine without overwriting previous committed output.
# Redirect only new certificate output file by replacing the Path constructor locally.
base.chosen=chosen
oldpath=base.Path
base.Path=lambda name:oldpath(name.replace('cone3051_','cone3066_'))
for face in (True,False):base.test(face)
