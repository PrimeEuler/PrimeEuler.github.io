"""Exact global rational inverse of static plane data.
Cyclic permutation lifts the certified x formula to y,z.
Works even if the Plucker vector is multiplied by an arbitrary nonzero scalar."""
import sympy as s
from cone2867_rational_inverse import inverse_x
from cone2866_direction_polynomial import pairs
from cone2854_inverse_map import stereo,sym_map,axis_design
def plucker(M):
    return s.Matrix([M[i,0]*M[j,1]-M[j,0]*M[i,1] for i,j in pairs])
def permute(p,j):
    idx={a:i for i,a in enumerate(pairs)}
    ans=[]
    for r,t in pairs:
        r=(r+2*j)%6;t=(t+2*j)%6
        ans.append(p[idx[(r,t)]] if r<t else -p[idx[(t,r)]])
    return ans
def recover(p,products,ratios):
    out=[]
    for axis in range(3):
        q=permute(p,axis);v=[q[i]*q[j] for i,j in products]
        RS=[];QS=[]
        # normalize each ratio by coefficient 1-norm to reduce dynamic range
        for a,b in ratios:
            L=sum(abs(c) for c in a+b)
            RS.append(sum(c*t for c,t in zip(a,v))/L)
            QS.append(sum(c*t for c,t in zip(b,v))/L)
        D=sum(q*q for q in QS)
        assert D>0
        out.append(sum(r*q for r,q in zip(RS,QS))/D)
    return s.Matrix(out)
if __name__=='__main__':
    products,ratios,_=inverse_x()
    for uv in [(0,0),(s.Rational(1,3),s.Rational(1,4)),(s.Rational(-2,3),s.Rational(1,2)),(s.Rational(2),s.Rational(-1,2)),(1,1)]:
        k,e,f=stereo(*map(s.Rational,uv));M=sym_map(k,e).row_join(sym_map(k,f))
        C=s.Matrix([[2,-3],[7,4]]);p=plucker(M*C)
        fit=recover(p,products,ratios);assert fit==k
        print('exact nontrivial quadratures',uv,'recovered',list(fit),flush=True)
    for name,M in axis_design():
        fit=recover(-7*plucker(M),products,ratios)
        k=s.zeros(3,1);k['xyz'.index(name[-1])]=int(name[:-1])
        assert fit==k;print('exact axis',name,list(fit))
    print('global reconstruction formula: x=(sum R_j Q_j)/(sum Q_j^2); cyclic rotations for y,z')
