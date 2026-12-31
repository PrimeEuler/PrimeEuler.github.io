"""Try exact target + small margin with weighted polynomial remainder only.
This isolates whether anisotropic analytic recomputation is necessary."""
from cone3090_anisotropic_bernstein import *
assert '--anis' not in sys.argv
C=json.loads(Path('cone3089_aligned_certificate.json').read_text())
old=F(*C['rho']);g=F(*C['det_growth']);r=F(123,128)
print('weighted-only nominal target trial',float(r),flush=True)
z=proof(data12(),True,r,old,g,limit=6000)
if z:Path('cone3093_aligned_certificate.json').write_text(json.dumps(z,indent=2)+'\n')
