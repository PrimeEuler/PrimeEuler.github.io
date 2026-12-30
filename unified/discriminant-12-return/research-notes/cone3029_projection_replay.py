"""Compare compressed finite-frequency Gram against independent direct quadrature.
The interval lower bounds do not rely on this floating check."""
import numpy as np
import subprocess
import cone3014_retarded_branch as R
rng=np.random.default_rng(3029)
pts=[(j,np.array([.27,-.18,.61,t])) for j in (0,2) for t in (-1.,-.7,0.,.9117,1.)]+[(j,rng.uniform(-1,1,4)) for j in (0,2) for i in range(10)]
pts+=[(2,np.array([.07957169249,-.07716614991,-.89663429039,1.])),(2,np.array([-.03992269,-.11944161,.92229074,.91171582]))]
p=subprocess.run(['./cone3028_taylor_cover','matrix'],input=''.join(str(j)+' '+' '.join(map(str,a))+'\n' for j,a in pts),text=True,capture_output=True,check=True)
a=np.fromstring(p.stdout,sep=' ').reshape(len(pts),32,4,4);M=a[:,:,:,0]+1j*a[:,:,:,1]
R.setup(24);w=.00688403902631572
maxg=0;maxs=0
for (j,q),B in zip(pts,M):
    C=R.compact(j,q,w)
    maxg=max(maxg,np.max(abs(B.conj().T@B-C.conj().T@C)))
    maxs=max(maxs,np.max(abs(np.linalg.svd(B,compute_uv=False)-np.linalg.svd(C,compute_uv=False))))
print('replayed',len(pts),'including both charts, exact endpoints, two minima')
print('max Gram discrepancy',maxg,'max singular discrepancy',maxs,'maximum Taylor entry remainder at zero width',np.max(a[:,:,:,2:]))
print('candidate truncated gains',*[np.linalg.svd(b,compute_uv=False)[-1] for b in M[-2:]])
assert maxg<1e-10 and maxs<1.2e-9
