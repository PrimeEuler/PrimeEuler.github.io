"""Run full determinant analytic Taylor model at the exact parametric branch box.
No assumption of equality of the independent interval center parameters:
actual branch coordinates and lambda are contained for every slab frequency.
"""
from cone3042_residual_hessian import *
from itertools import combinations_with_replacement
from pathlib import Path
import json,time
scale=F(1,256);D=5
multi=[]
for d in range(D+1):
    for seq in combinations_with_replacement(range(4),d):
        multi.append(tuple(seq.count(i) for i in range(4)))
assert len(multi)==126
def run(face):
    T,K=loadT(face);name='aligned' if face else 'separated'
    q0=qcenter(face);rad=boxes[name]['radii'];W=I.raw(*boxes['common'])
    Q=[I.raw(a.a-h,a.a+h) for a,h in zip(q0[:3 if face else 4],rad[:-1])]
    if face:Q+=[I(1)]
    Q+=[W];lam=I.raw(cen[7]-rad[-1],cen[7]+rad[-1])
    inp=''.join(ipt(x)+'\n' for x in Q)+''.join(ipt(v.r)+' '+ipt(v.i)+'\n' for row in T for v in row)+ipt(lam)+'\n'
    t=time.monotonic()
    with open('cone3047_'+name+'_input.txt','w') as f:f.write(inp)
    p=subprocess.run(['./cone3047_full_taylor'],input=inp,text=True,capture_output=True,check=True)
    Path('cone3047_'+name+'_taylor.txt').write_text(p.stdout)
    print(name,'seconds',time.monotonic()-t,'lines',len(p.stdout.splitlines()),p.stderr.strip(),flush=True)
    assert len(p.stdout.splitlines())==11*127
if __name__=='__main__':
    with ThreadPoolExecutor(2) as pool:list(pool.map(run,[True,False]))
