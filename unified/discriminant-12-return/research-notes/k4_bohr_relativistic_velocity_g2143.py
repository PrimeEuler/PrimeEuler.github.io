from fractions import Fraction as F
import numpy as np
import sympy as s
u=s.symbols('u',positive=True)
fr=1/(1+u)**2; fc=1-2*u
assert s.simplify(fr-fc-u**2*(3+2*u)/(1+u)**2)==0
assert s.simplify((1-fr)/u-(2+u)/(1+u)**2)==0
r,b=s.symbols('r b',positive=True)
assert s.simplify(-s.diff(fr.subs(u,b/r),r)/(2*r)+b/(r+b)**3)==0
for k in range(1,257):
 x=F(k,1024); f=1/(1+x)**2
 assert f-(1-2*x)==x*x*(3+2*x)/(1+x)**2
alpha=1/137.035999084
for R in [0.0001,.001,.01,.1,1,4,9,64,1024]:
 x=alpha**2/R; f=1/(1+x)**2; g=1-2*x
 beta2=x*(2+x)/(1+x)**2
 assert abs(f+beta2-1)<1e-15
 delta=x*x*(3+2*x)/(1+x)**2
 assert abs(f-g-delta)<1e-15
 print(f'R={R:g} F_SR={f:.12g} F_cone={g:.12g} delta={delta:.12g} p_eff/p={((2+x)/(2*(1+x)**2)):.12g}')
print('3 symbolic identities, 256 rational checks, 9 velocity controls passed')
