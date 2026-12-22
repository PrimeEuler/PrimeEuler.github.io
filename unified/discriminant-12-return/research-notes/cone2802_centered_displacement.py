"""Reuse certified radial cover and exact subsegment solver for calibrated protocols."""
from fractions import Fraction as F
import json
import cone2796_detector_displacement as old
import cone2797_measured_confocal as geometry
from cone2801_centered_full_detector import row_error, optical_space
from cone2713_pair_tail import upp
from cone2800_folded_magnetic import half
if __name__=='__main__':
    rows=old.readrows('cone2795_full_slope_results.txt');old.covercheck(rows)
    legacy={(x['H'],x['k']):x for x in map(json.loads,open('cone2796_detector_displacement_results.txt'))}
    for H in map(F,('1e-8','1e-7','1e-6','1.5e-6','3e-6','5e-6','1e-5','1.5e-5')):
        _,mixes=optical_space(H,'chord')
        print(json.dumps(dict(H=float(H),direct_magnetic=[upp(x/(1-H)) for x in mixes],folded_magnetic=half(H)[0])),flush=True)
        for k in (F(1),F(1,2)):
            result=dict(H=float(H),k=float(k),legacy=legacy.get((float(H),float(k)),{}).get('local'))
            for kind in ('outward','chord'):
                old_fn,geo_fn=old.row_error,geometry.row_error
                try:
                    old.row_error=geometry.row_error=lambda rows,i,H,k:row_error(rows,i,H,k,kind)
                    result[kind]=old.bound(rows,H,k)
                    result[kind+'_geometry']=geometry.bounds(rows,H,k)
                finally:
                    old.row_error,geometry.row_error=old_fn,geo_fn
            print(json.dumps(result),flush=True)
