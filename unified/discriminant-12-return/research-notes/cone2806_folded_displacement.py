"""All-zero displacement plus conditional AM-GM balance with folded axial errors."""
from fractions import Fraction as F
import json
import cone2796_detector_displacement as old
import cone2797_measured_confocal as geo
from cone2805_folded_detector import row_error
if __name__=='__main__':
    rows=old.readrows('cone2795_full_slope_results.txt');old.covercheck(rows)
    legacy={(x['H'],x['k']):x for x in map(json.loads,open('cone2802_centered_displacement_results.txt')) if 'chord' in x}
    for H in map(F,('1e-8','1e-7','1e-6','3e-6','5e-6','1e-5','2e-5','3e-5','4e-5','1e-4')):
        for k in (F(1),F(1,2)):
            first,second=old.row_error,geo.row_error
            try:
                old.row_error=geo.row_error=row_error
                d=old.bound(rows,H,k);g=geo.bounds(rows,H,k)
            finally:old.row_error,geo.row_error=first,second
            prev=legacy.get((float(H),float(k)),{})
            print(json.dumps(dict(H=float(H),k=float(k),previous=prev.get('chord'),previous_geometry=prev.get('chord_geometry'),folded=d,geometry=g)),flush=True)
