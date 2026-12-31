"""Do not inherit the repeated 1/16 growth loss: replay the entire annulus
outside G3078's stronger inner collar with the anisotropic entry bound."""
from cone3090_anisotropic_bernstein import *
assert '--anis' in sys.argv
C=json.loads(Path('cone3078_aligned_certificate.json').read_text())
old=F(*C['rho']);g=F(*C['det_growth']);r=F(1)
print('strong-growth full-radius trial',float(r),'inner',float(old),'inner growth',float(g),flush=True)
z=proof(data12(),True,r,old,g,limit=9000)
if z:Path('cone3095_aligned_certificate.json').write_text(json.dumps(z,indent=2)+'\n')
