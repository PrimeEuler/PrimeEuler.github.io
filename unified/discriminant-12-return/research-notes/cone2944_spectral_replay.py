"""Test exact rational positivity of spectral upper squared I - A^T A."""
from fractions import Fraction as F
from pathlib import Path
from math import sqrt
import numpy as np
N=0;worst=0
for line in Path('cone2944_spectral_replay_payload.txt').read_text().splitlines():
    a=line.split();r=int(a[0]);b=F(float.fromhex(a[1]));v=list(map(lambda x:F(float.fromhex(x)),a[2:]));assert len(v)==4*r
    A=[v[i:i+4] for i in range(0,len(v),4)]
    P=[[b*b*(i==j)-sum(x[i]*x[j] for x in A) for j in range(4)] for i in range(4)]
    # exact LDL/Schur complement (no tolerance).
    for i in range(4):
        assert P[i][i]>0
        for j in range(i+1,4):
            for k in range(i+1,4):
                P[j][k]-=P[j][i]*P[i][k]/P[i][i]
    # observational ratio only; not proof of uniform tightness.
    sigma=np.linalg.norm(np.array(A,dtype=float),2)
    if sigma>2**-10:worst=max(worst,float(b)/sigma)
    N+=1
print('exact rational PSD checks',N,'all passed; inputs include rank-deficient and near-dependent columns')
print('largest reported upper / numerical norm (norm > 2^-10)',worst)
print('finite replay only; general proof uses entrywise Gram enclosure and positive scaling.')
