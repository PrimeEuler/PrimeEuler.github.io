"""Tighter rational Frobenius bound for the full stacked first moment."""
from cone2940_tangent_moment import *
from cone2935_full_quotient import tracepoly
from cone2933_moment_bernstein import prove
if __name__=='__main__':
    f0,f1=moments();f=f1-12*f0;n=f.degree(D);W=gram(n)
    rows=[row(S.Poly(f.as_expr(),D).coeff_monomial(D**j)) for j in range(n+1)]
    p=stack(tracepoly(rows,W))
    M=S.Rational(59,20)
    prove(p,M)
    print('full moment Frobenius bound',M,'exact combined squared slack vs 6 with axis bound 26/5:',36-M*M-S.Rational(26,5)**2)
