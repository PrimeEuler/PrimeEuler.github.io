from fractions import Fraction as F
from math import sqrt
import numpy as np
for n in [3,5,11,23,47,95,191,383,767,1535]:
 R=F(n+1,2); x=F(n-1,2); assert R*R-x*x==n
 print(n,float(x/R),sqrt(n)/float(R),float(x)/sqrt(n),float(R)**2/n**1.5)
r=np.array([1,5,7,11]); H=np.array([[1,1,1,1],[1,-1,1,-1],[1,1,-1,-1],[1,-1,-1,1]])
for k in range(12):
 c=H@np.exp(-2j*np.pi*k*r/12)/4
 assert max(abs(c[0]),abs(c[1]))<1e-14 if k%2 else max(abs(c[2]),abs(c[3]))<1e-14
 print(k,np.round(abs(c),9))
