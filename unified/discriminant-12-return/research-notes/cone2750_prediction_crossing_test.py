"""Direct independent check at rational times just before no-fit predicted roots."""
from fractions import Fraction as F
from cone2715_local_interval import data,I as rat
from cone2716_reference_interval import init
from cone2738_extended_points import cert
from cone2747_parabolic_predictions import coef,pair
from mpmath import iv
import json
def main():
    C=coef();J=96;fs=init(J);D=data()
    for n,time in [(9,'1.0391'),(4,'1.0483'),(3,'1.0521'),(2,'1.0580'),(1,'1.0697')]:
        t=F(time);z=1/(iv.sqrt(iv.sqrt(n))*iv.sqrt(C));pred=pair(1/(1-z))
        assert t<F(str(pred[0]))
        row=cert(t,J,fs,D)
        lo,hi=map(lambda x:F(str(x)),row['D'])
        status='earlier' if lo>0 and n*lo**2>1 else 'later than test point' if n*hi**2<1 else 'unresolved'
        print(json.dumps(dict(n=n,t=float(t),D=row['D'],model_root=pred,status=status)),flush=True)
if __name__=='__main__':main()
