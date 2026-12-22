"""New temporal box-averaged radial readout; exact slope certificate.
Not a derivative certificate for the original unaveraged detector.
"""
from fractions import Fraction as F
from math import floor,ceil
import json
from cone2796_detector_displacement import readrows,covercheck,ff,t,integral
from cone2805_folded_detector import row_error
A=F('1.064');B=F('1.08');L=F('1.065575');U=F('1.0789')
def lo(x,n=12):return float(F(floor(x*10**n),10**n))
def hi(x,n=12):return float(F(ceil(x*10**n),10**n))
def build(rows,H,k):
    m=[(t(x['a']),t(x['b']),ff(x['g_s_lower']['1/10'])/t(x['b'])) for x in rows]
    es=[]
    for i,p in enumerate(m):
        _,ew,eb,_=row_error(rows,i,H,k)
        es.append((p[0],p[1],2*ew+eb))
    return m,es
def error_at(es,x):return max(e for a,b,e in es if a<=x<=b)
def slope(m,es,d):
    # Derivative equals two endpoint readouts / (2d).
    # exact piecewise-affine integral slope, endpoint error piecewise constant.
    xs={A+d,B-d}
    for a,b,_ in m:
        for x in (a-d,a+d,b-d,b+d):
            if A+d<=x<=B-d:xs.add(x)
    return min((integral(m,x-d,x+d)-error_at(es,x-d)-error_at(es,x+d))/(2*d) for x in xs)
def avglinear(m,a,b,fun):
    xs=sorted({a,b}|{x for p in m for x in p[:2] if a<x<b})
    return sum((y-x)*(fun(x)+fun(y))/2 for x,y in zip(xs,xs[1:]))/(b-a)
def sign(m,es,d):
    # whole left window before exact root lower and whole right after root upper.
    assert A+2*d<=L and B-2*d>=U
    left=-avglinear(m,A,A+2*d,lambda x:integral(m,x,L))+integral(es,A,A+2*d)/(2*d)
    right=avglinear(m,B-2*d,B,lambda x:integral(m,U,x))-integral(es,B-2*d,B)/(2*d)
    return left,right
def certificate(m,es,d):
    z=slope(m,es,d);l,r=sign(m,es,d)
    return z,l,r
def controls():
    m=[(A,B,F(2))];e=[(A,B,F('.0001'))];d=F('.0002')
    assert slope(m,e,d)==F(3,2)
    assert avglinear(m,A,A+2*d,lambda x:integral(m,x,L))==2*(L-A-d)
    print('exact constant-slope and linear quadrature controls PASS',flush=True)
if __name__=='__main__':
    controls();rows=readrows('cone2795_full_slope_results.txt');covercheck(rows)
    ds=list(map(F,('1e-6','2e-6','5e-6','1e-5','2e-5','3e-5','5e-5','7.5e-5','1e-4','1.5e-4','2e-4','2.5e-4','3e-4','4e-4','5e-4','5.5e-4')))
    for H in map(F,('1e-8','1e-7','1e-6','3e-6','5e-6','1e-5','2e-5','3e-5','4e-5')):
        for k in (F(1),F(1,2)):
            m,es=build(rows,H,k)
            trials=[]
            for d in ds:
                z,l,r=certificate(m,es,d)
                trials.append((d,z,l,r))
            passing=[q for q in trials if q[1]>0 and q[2]<0 and q[3]>0]
            robust=[q for q in passing if q[1]>=F('.02')]
            if passing:
                d,z,l,r=(robust or passing)[0]
            else:
                d,z,l,r=max(trials,key=lambda q:q[1])
            print(json.dumps(dict(H=float(H),k=float(k),halfwidth=float(d),derivative_lower=lo(z),left_upper=hi(l),right_lower=lo(r),max_gap_error=hi(max(x[2] for x in es)),pass_=bool(passing),passing_widths=[float(q[0]) for q in passing])),flush=True)
