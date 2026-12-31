"""Extend sparse evaluator with certified actual-D denominator and Hermitian
Bernstein positivity. No change to accepted threshold or retarded slab."""
from pathlib import Path
s=Path('cone3099_sparse_cover.cpp').read_text()
# Keep reference mode 0-5 exactly. New mode >=6 switches inverseD remainder.
s=s.replace('A inverseD(const A&x){','thread_local bool tighter=false,bern=false;\nA inverseD(const A&x,double dlo=1){')
s=s.replace('double r=h.norm();z.r=guard(z.r+guard(r*r*r*inv.norm()*inv.norm()*inv.norm()));','double r=h.norm();double rr=guard(r*r*r*inv.norm()*inv.norm()*inv.norm());\n if(tighter){assert(dlo>=1);rr=guard(rr/dlo);}\n z.r=guard(z.r+rr);')
s=s.replace('A D=w*w+x*x+y*y+z*z,di=inverseD(D);','A D=w*w+x*x+y*y+z*z;double dlo=1;\n if(tighter)for(int i=0;i<3;i++){double v=max(0.,nextafter(abs(b.c[i])-b.w[i],-INFINITY));double q=max(0.,nextafter(v*v,-INFINITY));dlo=max(1.,nextafter(dlo+q,-INFINITY));}\n A di=inverseD(D,dlo);')
# exact outward binary64 interval arithmetic for Hermitian LDL
inject=r'''
struct I{double a=0,b=0;I()=default;I(double x):a(x),b(x){}I(double l,double h):a(l),b(h){assert(l<=h);}};
double dn(double x){return nextafter(x,-INFINITY);}
I operator+(I a,I b){return {dn(a.a+b.a),up(a.b+b.b)};}
I operator-(I a){return {-a.b,-a.a};}
I operator-(I a,I b){return a+-b;}
I operator*(I a,I b){double v[4]={a.a*b.a,a.a*b.b,a.b*b.a,a.b*b.b};return {dn(*min_element(v,v+4)),up(*max_element(v,v+4))};}
I operator/(I a,I b){assert(b.a>0);return a*I(dn(1/b.b),up(1/b.a));}
I sqr(I a){double hi=max(abs(a.a),abs(a.b)),lo=a.a<=0&&a.b>=0?0:min(abs(a.a),abs(a.b));return {max(0.,dn(lo*lo)),up(hi*hi)};}
struct Z{I r,i;Z()=default;Z(C x):r(x.real()),i(x.imag()){}Z(I a,I b):r(a),i(b){}};
Z operator+(Z a,Z b){return {a.r+b.r,a.i+b.i};}
Z operator-(Z a,Z b){return {a.r-b.r,a.i-b.i};}
Z operator*(Z a,Z b){return {a.r*b.r-a.i*b.i,a.r*b.i+a.i*b.r};}
Z operator/(Z a,I b){return {a.r/b,a.i/b};}
Z conjZ(Z a){return {a.r,-a.i};}
bool pd(Z B[K][K]){
 for(int k=0;k<K;k++){
  I d=B[k][k].r;if(!(d.a>0))return false;
  for(int i=k+1;i<K;i++){
   B[i][i].r=B[i][i].r-(sqr(B[k][i].r)+sqr(B[k][i].i))/d;
   for(int j=i+1;j<K;j++)B[i][j]=B[i][j]-(conjZ(B[k][i])*B[k][j])/d;
  }
 }return true;
}
bool bernstein_pd(C M[K][K][N],const double pen[K]){
 // On [-1,1], B_2 coefficient vectors for 1,h,h^2 are (1,1,1),(-1,0,1),(1,-1,1).
 // First test all corners; then the remaining degree-(2,2,2,2) coefficients.
 for(int stage=0;stage<2;stage++)for(int code=0;code<81;code++){
  int q=code,c[4],s[4],v[4];bool corner=true;
  for(int j=0;j<4;j++){c[j]=q%3;q/=3;s[j]=c[j]-1;v[j]=c[j]==1?-1:1;corner&=c[j]!=1;}
  if(corner!=(stage==0))continue;
  int weights[N]={1,s[0],s[1],s[2],s[3]};
  for(int i=0;i<4;i++)for(int j=i;j<4;j++)weights[ix[i][j]]=i==j?v[i]:s[i]*s[j];
  Z B[K][K];
  for(int i=0;i<K;i++)for(int j=i;j<K;j++){
   I re(M[i][j][0].real()),im(M[i][j][0].imag());
   for(int h=1;h<N;h++)if(weights[h]){
     I a(M[i][j][h].real()),b(M[i][j][h].imag());
     if(weights[h]==1){re=re+a;im=im+b;}else{re=re-a;im=im-b;}
   }
   if(i==j){re=re-I(pen[i]);if(!(re.a>0))return false;im=I(0);}
   B[i][j]=Z(re,im);
  }
  if(!pd(B))return false;
 }return true;
}
extern double target;
'''
s=s.replace('double lower(const Box&b',inject+'\ndouble lower(const Box&b')
s=s.replace('double E[K][K]{};','double E[K][K]{},Et[K][K]{};C M[K][K][N]{};')
s=s.replace('m[0]-=(i==j);for(int h=0;h<N;h++)r+=abs(m[h]);','double rt=r;for(int h=0;h<N;h++)M[i][j][h]=m[h];\n  m[0]-=(i==j);for(int h=0;h<N;h++)r+=abs(m[h]);\n  Et[i][j]=Et[j][i]=up((rt+0x1p-35*(1+r+mag))*(1+0x1p-35));')
old='if(err>=1)return 0;double den=guard(spec(Q)*spec(T));\n return max(0.,nextafter((1-err)/den*(1-eps)-up(1.2e-9+tail[order]),-INFINITY));'
new='''double den=guard(spec(Q)*spec(T)),rem=up(1.2e-9+tail[order]);
 double lo=err>=1?0:max(0.,nextafter((1-err)/den*(1-eps)-rem,-INFINITY));
 if(!bern||lo>target)return lo;
 double requested=up(target+1e-12),gam=guard(guard(requested+rem)*den),pen[K]{};
 for(int i=0;i<K;i++){
  double v=0;for(int j=0;j<K;j++)v=up(v+Et[i][j]);pen[i]=up(v+gam);
  // If center diagonal is already too small, no need to try the Bernstein bound.
  if(!(M[i][i][0].real()>pen[i]))return lo;
 }
 return bernstein_pd(M,pen)?requested:lo;'''
assert old in s;s=s.replace(old,new)
s=s.replace('double l=0;\n vector<int> orders=', 'double l=0;\n tighter=mode>=6;bern=mode>=9;\n if(mode>=9)mode-=9;else if(mode>=6)mode-=6;\n vector<int> orders=')
Path('cone3100_bern_cover.cpp').write_text(s)
