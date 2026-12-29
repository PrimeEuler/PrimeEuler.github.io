"""Exact interval conversion of the certified root to physical frame columns."""
from cone2988_stationary_krawczyk import I,S
from pathlib import Path
from fractions import Fraction as F
import ast,re,math
s=Path('cone2988_stationary_krawczyk_results.txt').read_text()
c=ast.literal_eval(re.search(r'center integer numerators / 2\^160 (\[.*\])',s)[1])
e=int(re.search(r'root distance numerator / 2\^160 <= (\d+)',s)[1])
w,x,z=[I.raw(v-e,v+e) for v in c[:3]];y=I(1);D=w*w+x*x+y*y+z*z
M=[[w*w+x*x-y*y-z*z,2*(x*y-w*z),2*(x*z+w*y)],
   [2*(x*y+w*z),w*w-x*x+y*y-z*z,2*(y*z-w*x)],
   [2*(x*z-w*y),2*(y*z+w*x),w*w-x*x-y*y+z*z]]
R=[[v/D for v in row] for row in M]
for name,v in zip(['m (mean direction)','d (tangent direction)','q (normal to direction plane)'],zip(*R)):
 print(name,[x.show() for x in v])
mz=R[2][0];assert mz.a>0 and mz.b*10000<3*S
mx=R[0][0];my=R[1][0];assert mx.b<0 and my.b<0
print('exact off-xy-plane sign m_z>0; m_z<0.0003')
print('diagnostic angular departure from negative x axis (deg)',math.degrees(math.acos(-float(F(mx.a+mx.b,2*S)))))
print('diagnostic elevation above xy plane (deg)',math.degrees(math.asin(float(F(mz.a+mz.b,2*S)))))
print('strict local root is near but not exactly on earlier planar fold; global identity not inferred')
