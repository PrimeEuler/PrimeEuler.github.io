"""Replay frozen G3025 root certificate with exact decimal conversion in every thread.
The Decimal context is thread-local; use localcontext rather than module default."""
from decimal import Decimal,localcontext,getcontext
from concurrent.futures import ThreadPoolExecutor
import cone3025_quad_crossing as C
from cone3030_parametric_branches import cen
from cone2988_stationary_krawczyk import S
from fractions import Fraction as F
def exact_dec(a):
    with localcontext() as ctx:
        ctx.prec=200
        s=str(Decimal(a)/Decimal(S))
        assert F(Decimal(s))==F(a,S)
        return s
if __name__=='__main__':
    # Expose the distinction using a frozen dyadic coordinate in a worker.
    def probe(n):
        return getcontext().prec,C.dec(n),exact_dec(n)
    with ThreadPoolExecutor(1) as p:prec,old,new=p.submit(probe,cen[0]).result()
    print('worker default precision',prec,'old decimal exact',F(Decimal(old))==F(cen[0],S),'new exact',F(Decimal(new))==F(cen[0],S),flush=True)
    C.dec=exact_dec
    print('frozen joint center integer numerators / 2^160',cen,flush=True)
    C.prove(cen)
