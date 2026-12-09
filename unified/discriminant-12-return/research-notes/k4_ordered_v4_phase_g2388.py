from fractions import Fraction
from math import gcd
import numpy as np
r=np.array([n for n in range(1,25) if gcd(n,12)==1])
a=np.array([1 if n%4==1 else -1 for n in r]); b=np.array([1 if n%12 in (1,11) else -1 for n in r])
assert np.array_equal(np.roll(a,-1),b)
assert np.array_equal(a[2:],-a[:-2]) and np.array_equal(b[2:],-b[:-2])
for v in (a,b):
 c=np.fft.fft(v)/len(v); assert np.allclose(abs(c),[0,0,2**-.5,0,0,0,2**-.5,0]); print(v.tolist(),c.tolist())
# On all odd integer slots, chi12 includes exact zeros at multiples of 3.
q=np.arange(1,25,2); chi=np.array([0 if n%3==0 else (1 if n%12 in (1,11) else -1) for n in q]); assert np.allclose(chi,2/np.sqrt(3)*np.cos(np.pi*q/6))
print('station gaps',np.diff(np.r_[r,r[0]+24]).tolist()); print('PASS')
