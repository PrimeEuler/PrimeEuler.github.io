"""Refine only weak full-ball slabs, retaining exact cover of [1.064,1.08]."""
import json
from pathlib import Path
from fractions import Fraction as F
from cone2794_radial_band import cert,R,data,BANDS
KEY=str(F('.1'))
def readrows(path,prefix='accept '):
    return [json.loads(z[len(prefix):]) for z in Path(path).read_text().splitlines() if z.startswith(prefix)]
def covercheck(rows):
    assert F(str(rows[0]['a']))==F('1.064') and F(str(rows[-1]['b']))==F('1.08')
    assert all(F(str(a['b']))==F(str(b['a'])) for a,b in zip(rows,rows[1:]))
    assert all(x['b']>x['a'] for x in rows)
if __name__=='__main__':
    old=readrows('cone2794_radial_band_results.txt');covercheck(old)
    D=data();J=96;fs=R.init(J);done=[]
    def refine(row):
        lo=row['g_s_lower'][KEY];a=F(str(row['a']));b=F(str(row['b']))
        if lo>=.06 or b-a<=F(1,8000):
            done.append(row);print('accept',json.dumps(row),flush=True)
        else:
            print('split',json.dumps(row),flush=True)
            m=(a+b)/2
            for x,y in [(a,m),(m,b)]:refine(cert(x,y,J,fs,D))
    for r in old:refine(r)
    covercheck(done)
    print('full interval slope lower',min(r['g_s_lower'][KEY] for r in done),'slabs',len(done),flush=True)
    assert min(r['g_s_lower'][KEY] for r in done)>0
