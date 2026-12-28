"""Remaining rank-one secant denominator paths."""
import sympy as s
from cone2911_symmetry_pair_gates import run_case,u,v
# d²=-(m+i)² -> w2+i=-i(w1+i) up to ordering; likewise for center -1.
run_case('quarter-turn about -i',v+1,-u-1,1)
run_case('quarter-turn about -1',v-1,-u-1,1)
