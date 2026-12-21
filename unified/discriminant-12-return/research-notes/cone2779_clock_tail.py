"""Conservative ideal retained-band clock-tail bounds (not numeric quadrature errors)."""
from cone2713_pair_tail import omitted,F,upp
for J in (7,11,15,23,47,95,255):
    E=omitted(J);X=F('.002');cap=140*X*E
    print('J',J,'omitted pair upper',upp(E),'clock tail absolute upper',upp(cap))
assert F('0.002')*140*F('0.010988684021')>F('0.003')
print('No sign certification for x-y clock difference; finest sampled bands change sign.')
