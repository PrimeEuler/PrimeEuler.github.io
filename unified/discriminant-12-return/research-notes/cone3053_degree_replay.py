"""Cross-check every shared shifted-Gram and determinant Taylor coefficient
between degree-five and degree-six models. Independent scale differs by two.
Also replay the older Gram center for degree six."""
from cone3050_determinant_growth6 import *
import cone3048_determinant_growth as d5
import cone3050_determinant_growth6 as d6
def run(face):
    name='aligned' if face else 'separated';H5,_=d5.read(face);H6,_=d6.read(face)
    cnt=0;ratio=d6.scale/d5.scale
    for k,p in H5.items():
        for e,v in p.items():
            other=H6[k][e]
            expected=v*Z(rat(ratio**sum(e)))
            inter_z(expected,other);cnt+=1
    d6.crosscheck(face,H6)
    print(name,'degree 5/6 rescaled shared polynomial coefficients',cnt,'PASS',flush=True)
if __name__=='__main__':
    with ThreadPoolExecutor(2) as pool:list(pool.map(run,[True,False]))
