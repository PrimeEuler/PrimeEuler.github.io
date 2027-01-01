// Validated degree-2 Taylor-model cover of projected order-6 retarded operator.
// Coefficients in normalized local coordinates h in [-1,1]^4. All arithmetic
// assumes IEEE binary64 nearest; conservative absolute/relative roundoff guards.
// No fast math/FMA. Complex QR is only a proposal; actual Hermitian and norm
// bounds include roundoff; full retarded tail <= 1.2e-9 on the certified slab.
#include <array>
#include <algorithm>
#include <cmath>
#include <complex>
#include <fstream>
#include <iostream>
#include <iomanip>
#include <vector>
#include <cassert>
#include <cfenv>
#include <limits>
#include <cstdint>
#include <omp.h>
#include <queue>
#include <map>
#include <sstream>
using namespace std;
using C=complex<double>;
constexpr int N=15,R=32,K=4;
constexpr double eps=0x1p-43;
double up(double x){return nextafter(x,INFINITY);}
double guard(double x,double scale=0){return up((x+eps*(1+scale+x))*(1+eps));}
int ix[4][4];
struct A{
 array<double,N> a{}; double r=0;
 A()=default; A(double x){a[0]=x;}
 static A uncertain(double a,double b){A z((a+b)*.5);z.r=guard(max(z.a[0]-a,b-z.a[0]),fabs(a)+fabs(b));return z;}
 static A variable(double c,double w,int j){A z(c);z.a[1+j]=w;return z;}
 array<double,3> norms()const{double x=0,y=0;for(int i=1;i<5;i++)x+=fabs(a[i]);for(int i=5;i<N;i++)y+=fabs(a[i]);return {fabs(a[0]),guard(x),guard(y)};}
 double norm()const{auto n=norms();return guard(n[0]+n[1]+n[2]+r);}
};
A operator+(const A&x,const A&y){A z;double s=0;for(int i=0;i<N;i++){z.a[i]=x.a[i]+y.a[i];s+=fabs(x.a[i])+fabs(y.a[i]);}z.r=guard(x.r+y.r,s);return z;}
A operator-(A x){for(auto&v:x.a)v=-v;return x;}
A operator-(const A&x,const A&y){return x+(-y);}
A operator*(const A&x,double y){A z;double s=0;for(int i=0;i<N;i++){z.a[i]=x.a[i]*y;s+=fabs(x.a[i]);}z.r=guard(x.r*fabs(y),s*fabs(y));return z;}
A operator*(double y,const A&x){return x*y;}
A operator*(const A&x,const A&y){
 A z;auto X=x.norms(),Y=y.norms();double xn=X[0]+X[1]+X[2],yn=Y[0]+Y[1]+Y[2];
 z.a[0]=x.a[0]*y.a[0];for(int i=1;i<5;i++)z.a[i]=x.a[0]*y.a[i]+y.a[0]*x.a[i];
 for(int i=0;i<4;i++)for(int j=i;j<4;j++){int k=ix[i][j];z.a[k]=x.a[0]*y.a[k]+y.a[0]*x.a[k]+x.a[i+1]*y.a[j+1];if(i!=j)z.a[k]+=x.a[j+1]*y.a[i+1];}
 z.r=guard(X[1]*Y[2]+X[2]*Y[1]+X[2]*Y[2]+x.r*yn+y.r*xn+x.r*y.r,(xn+x.r)*(yn+y.r));return z;
}
thread_local bool tighter=false,bern=false;
A inverseD(const A&x,double dlo=1){
 // D=q.q>=1; use exact identity around fixed binary center x0.
 double x0=x.a[0];assert(x0>=1&&isfinite(x0));
 A h=x-A(x0),inv=A::uncertain(nextafter(1/x0,0.),up(1/x0));
 A z=inv-h*inv*inv+h*h*inv*inv*inv;
 double r=h.norm();double rr=guard(r*r*r*inv.norm()*inv.norm()*inv.norm());
 if(tighter){assert(dlo>=1);rr=guard(rr/dlo);}
 z.r=guard(z.r+rr);
 return z;
}
thread_local A S2;
struct P{A a,b;P()=default;P(A x):a(x){}P(A x,A y):a(x),b(y){}P(double x):a(x){}};
P operator+(const P&x,const P&y){return {x.a+y.a,x.b+y.b};}
P operator-(const P&x,const P&y){return {x.a-y.a,x.b-y.b};}
P operator*(const P&x,const P&y){return {x.a*y.a+x.b*y.b*S2,x.a*y.b+x.b*y.a};}
P operator*(const P&x,const A&y){return {x.a*y,x.b*y};}
using CA=array<A,2>;
struct Term{int x,y,z,e,row,im;A coef;};
vector<Term> sets[7];array<int,3> mx[7];double tail[7];
void load(){
 ifstream f("cone3097_projected_orders.txt");assert(f);int x,y,z,e,r,i,j;long long l,h;
 using Key=array<int,6>;map<Key,pair<long long,long long>> data[7];
 while(f>>x>>y>>z>>e>>r>>i>>j>>l>>h){assert(j>=0&&j<=6);for(int n=j;n<=6;n++){auto &p=data[n][Key{x,y,z,e,r,i}];p.first+=l;p.second+=h;}}
 assert(data[6].size()==1390);
 for(int n=0;n<=6;n++)for(auto [k,p]:data[n]){
   auto [x,y,z,e,r,i]=k;double a=nextafter(ldexp((double)p.first,-60),-INFINITY),b=up(ldexp((double)p.second,-60));
   sets[n].push_back({x,y,z,e,r,i,A::uncertain(a,b)});
   mx[n][0]=max(mx[n][0],x);mx[n][1]=max(mx[n][1],y);mx[n][2]=max(mx[n][2],z);
 }
 ifstream g("cone3116_tracefree_tail_table.txt");assert(g);long long v;double tmp;int n,cnt;
 for(int k=0;k<7;k++){g>>n>>v>>tmp>>cnt;assert(g&&n==k&&v>=0);tail[k]=up(ldexp((double)v,-60));}
}
struct Box{array<double,4> c,w;int chart,depth;};
thread_local CA mat[R][K];
void evaluate(const Box&b,int order=6){
 const auto&terms=sets[order];
 A Q[4];for(int i=0,j=0;i<4;i++)Q[i]=i==b.chart?A(1):A::variable(b.c[j],b.w[j],j),j+=(i!=b.chart);
 A w=Q[0],x=Q[1],y=Q[2],z=Q[3];
 A D=w*w+x*x+y*y+z*z;double dlo=1;
 if(tighter)for(int i=0;i<3;i++){double v=max(0.,nextafter(abs(b.c[i])-b.w[i],-INFINITY));double q=max(0.,nextafter(v*v,-INFINITY));dlo=max(1.,nextafter(dlo+q,-INFINITY));}
 A di=inverseD(D,dlo);
 A M[3][3]={{w*w+x*x-y*y-z*z,(x*y-w*z)*2,(x*z+w*y)*2},{(x*y+w*z)*2,w*w-x*x+y*y-z*z,(y*z-w*x)*2},{(x*z-w*y)*2,(y*z+w*x)*2,w*w-x*x-y*y+z*z}};
 for(auto&r:M)for(auto&v:r)v=v*di;
 A c=(A::variable(b.c[3],b.w[3],3)+A(1))*.5;S2=A(1)-c*c;
 const A h=A::uncertain(nextafter(sqrt(.5),0.),up(sqrt(.5)));
 for(int roll=0;roll<4;roll++){
  P k[3],p[3],q[3];for(int i=0;i<3;i++){
   auto get=[&](int j){return roll<3?M[(i+roll)%3][j]:i==0?M[0][j]:i==1?(M[1][j]+M[2][j])*h:(M[2][j]-M[1][j])*h;};
   A m=get(0),d=get(1);k[i]=P(c*m,d);p[i]=P(c*d,-m);q[i]=P(get(2));
  }
  P pw[3][9];for(int i=0;i<3;i++){pw[i][0]=P(1.);pw[i][1]=k[i];for(int j=2;j<=mx[order][i];j++)pw[i][j]=pw[i][j-1]*k[i];}
  P mon[9][9][2];
  bool mr[9][9][2]{};
  int is[5]={0,0,1,0,1},js[5]={0,1,1,2,2};
  P E[2][5];for(int u=0;u<5;u++){int i=is[u],j=js[u];E[0][u]=p[i]*p[j]-q[i]*q[j];E[1][u]=p[i]*q[j]+q[i]*p[j];}
  P val[2][9][9][2][5];bool ready[9][9][2][5]{};
  for(int i=0;i<8;i++)for(int j=0;j<K;j++)mat[roll*8+i][j]=CA{};
  for(const auto&t:terms){
   if(!mr[t.x][t.y][t.z]){mon[t.x][t.y][t.z]=pw[0][t.x]*pw[1][t.y];if(t.z)mon[t.x][t.y][t.z]=mon[t.x][t.y][t.z]*pw[2][1];mr[t.x][t.y][t.z]=true;}
   if(!ready[t.x][t.y][t.z][t.e]){for(int j=0;j<2;j++)val[j][t.x][t.y][t.z][t.e]=mon[t.x][t.y][t.z]*E[j][t.e];ready[t.x][t.y][t.z][t.e]=true;}
   for(int j=0;j<2;j++){P v=val[j][t.x][t.y][t.z][t.e]*t.coef;auto&row=mat[roll*8+t.row];row[j][t.im]=row[j][t.im]+v.a;row[2+j][t.im]=row[2+j][t.im]+v.b;}
  }
 }
}
bool qr(C Q[R][K],C T[K][K]){
 for(int j=0;j<K;j++){
  for(int i=0;i<R;i++)Q[i][j]=C(mat[i][j][0].a[0],mat[i][j][1].a[0]);T[j][j]=1;
  for(int pass=0;pass<2;pass++)for(int i=0;i<j;i++){C p=0;for(int k=0;k<R;k++)p+=conj(Q[k][i])*Q[k][j];for(int k=0;k<R;k++)Q[k][j]-=p*Q[k][i];for(int k=0;k<K;k++)T[k][j]-=p*T[k][i];}
  double n=0;for(int k=0;k<R;k++)n+=norm(Q[k][j]);n=sqrt(n);if(!(n>1e-14)||!isfinite(n))return false;
  for(int k=0;k<R;k++)Q[k][j]/=n;for(int k=0;k<K;k++)T[k][j]/=n;
 }
 return true;
}
// Certified norm bounds of fixed binary64 proposed matrices: guarded Gram row sums and trace.
template<int H>double spec(const C (&M)[H][K]){
 double rr[K]{},tr=0;
 for(int i=0;i<K;i++)for(int j=i;j<K;j++){
  C z=0;double a=0;for(int k=0;k<H;k++){C v=conj(M[k][i])*M[k][j];z+=v;a+=abs(M[k][i])*abs(M[k][j]);}
  double v=guard(abs(z),a);rr[i]+=v;if(i!=j)rr[j]+=v;else tr+=v;
 }
 return guard(sqrt(guard(min(tr,*max_element(rr,rr+K)))));
}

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

// For all u: ||A_n T u||^2 >= 2 Re <Q u,A_n T u> - ||Q u||^2.
// A sufficient certificate for gain >= tau is
// H(h) - (Q^*Q + tau^2 T^*T)/2 >= diag(row remainder).
// Q,T are fixed binary matrices, T invertible (nonzero diagonal of QR).
bool gram_pd(C M[K][K][N],const double rowpen[K],const C (&Q)[R][K],const C (&T)[K][K],double tau){
 Z G[K][K];I ts=sqr(I(tau)),half(.5);
 for(int i=0;i<K;i++)for(int j=i;j<K;j++){
  Z q,t;
  for(int k=0;k<R;k++)q=q+conjZ(Z(Q[k][i]))*Z(Q[k][j]);
  for(int k=0;k<K;k++)t=t+conjZ(Z(T[k][i]))*Z(T[k][j]);
  G[i][j]=Z((q.r+ts*t.r)*half,(q.i+ts*t.i)*half);
  if(i==j&&!(I(M[i][i][0].real()).a>up(G[i][i].r.b+rowpen[i])))return false;
 }
 for(int stage=0;stage<2;stage++)for(int code=0;code<81;code++){
  int q=code,c[4],s[4],v[4];bool corner=true;
  for(int j=0;j<4;j++){c[j]=q%3;q/=3;s[j]=c[j]-1;v[j]=c[j]==1?-1:1;corner&=c[j]!=1;}
  if(corner!=(stage==0))continue;
  int weights[N]={1,s[0],s[1],s[2],s[3]};
  for(int i=0;i<4;i++)for(int j=i;j<4;j++)weights[ix[i][j]]=i==j?v[i]:s[i]*s[j];
  Z B[K][K];
  for(int i=0;i<K;i++)for(int j=i;j<K;j++){
   I re=I(M[i][j][0].real())-G[i][j].r,im=I(M[i][j][0].imag())-G[i][j].i;
   for(int h=1;h<N;h++)if(weights[h]){
     I a(M[i][j][h].real()),b(M[i][j][h].imag());
     if(weights[h]==1){re=re+a;im=im+b;}else{re=re-a;im=im-b;}
   }
   if(i==j){re=re-I(rowpen[i]);if(!(re.a>0))return false;im=I(0);}
   B[i][j]=Z(re,im);
  }
  if(!pd(B))return false;
 }return true;
}
thread_local bool gramtest=false;
thread_local uint64_t gram_calls=0,gram_hits=0;
extern double target;

double lower(const Box&b,array<double,4>&score,double &err,int order=6){
 evaluate(b,order);score.fill(0);
 C Q[R][K]{},T[K][K]{};if(!qr(Q,T)){err=INFINITY;return 0;}
 double E[K][K]{},Et[K][K]{};C M[K][K][N]{};
 for(int i=0;i<K;i++)for(int j=i;j<K;j++){
  C m[N]{};double r=0,mag=0;
  for(int k=0;k<R;k++)for(int l=0;l<K;l++){
   C a=conj(Q[k][i])*T[l][j]*.5,bb=Q[k][j]*conj(T[l][i])*.5;
   C W[2]={a+bb,C(0,1)*(a-bb)};double absw=guard(abs(Q[k][i])*abs(T[l][j])*.5+abs(Q[k][j])*abs(T[l][i])*.5);
   for(int d=0;d<2;d++){
    const A&v=mat[k][l][d];r+=guard(abs(W[d]),absw)*v.r;mag+=absw*v.norm();
    for(int h=0;h<N;h++)m[h]+=W[d]*v.a[h];
   }
  }
  double rt=r;for(int h=0;h<N;h++)M[i][j][h]=m[h];
  m[0]-=(i==j);for(int h=0;h<N;h++)r+=abs(m[h]);
  Et[i][j]=Et[j][i]=up((rt+0x1p-35*(1+r+mag))*(1+0x1p-35));
  for(int h=0;h<4;h++)score[h]+=abs(m[1+h]);
  // 256 complex weighted terms per coefficient, each <= 12 rounded ops;
  // extra allowance beyond gamma_1024 to cover norm, weight, sum and constants.
  E[i][j]=E[j][i]=up((r+0x1p-35*(1+r+mag))*(1+0x1p-35));
 }
 err=0;for(int i=0;i<K;i++){double s=0;for(int j=0;j<K;j++)s+=E[i][j];err=max(err,guard(s));}
 double den=guard(spec(Q)*spec(T)),rem=up(1.2e-9+tail[order]);
 double lo=err>=1?0:max(0.,nextafter((1-err)/den*(1-eps)-rem,-INFINITY));
 if(!bern||lo>target)return lo;
 double requested=up(target+1e-12),gam=guard(guard(requested+rem)*den),pen[K]{},rowpen[K]{};
 bool possible=true;
 for(int i=0;i<K;i++){
  double v=0;for(int j=0;j<K;j++)v=up(v+Et[i][j]);rowpen[i]=v;pen[i]=up(v+gam);
  if(!(M[i][i][0].real()>pen[i]))possible=false;
 }
 if(possible&&bernstein_pd(M,pen))return requested;
 if(gramtest){gram_calls++;if(gram_pd(M,rowpen,Q,T,up(requested+rem))){gram_hits++;return requested;}}
 return lo;
}
struct Res{uint64_t tested=0,pass=0,reserve=0,open=0;array<uint64_t,61> yes{},no{},hold{};double low=INFINITY;vector<Box> frontier;};
double target=.000377,hr=.03;
bool reserved(const Box&b){
 // Exclude only boxes wholly within explicitly reserved neighborhoods.
 if(b.chart!=2)return false;
 double cen[2][4]={{.07957169249,-.07716614991,-.89663429039,1.},{-.03992269,-.11944161,.92229074,.91171582}};
 for(int k=0;k<2;k++){bool ok=true;for(int j=0;j<4;j++)if(guard(fabs(b.c[j]-cen[k][j])+b.w[j])>hr)ok=false;if(ok)return true;}
 return false;
}
Box child(Box b,int j,int s){b.depth++;b.w[j]*=.5;b.c[j]+=s*b.w[j];return b;}
void explore(const Box&b,Res&r,uint64_t cap,int md){
 if(reserved(b)){r.reserve++;r.hold[b.depth]++;return;}
 if(r.tested>=cap||b.depth>=md){r.open++;r.no[b.depth]++;r.frontier.push_back(b);return;}
 r.tested++;double e;array<double,4>s;double l=lower(b,s,e);
 if(l>target){r.pass++;r.yes[b.depth]++;r.low=min(r.low,l);return;}
 // Prefer largest contribution of first order to Hermitian error, constrain anisotropy.
 int j=max_element(b.w.begin(),b.w.end())-b.w.begin();double best=-1,m=b.w[j];
 for(int k=0;k<4;k++)if(b.w[k]>=m/4&&s[k]>best){j=k;best=s[k];}
 explore(child(b,j,-1),r,cap,md);explore(child(b,j,1),r,cap,md);
}
void tasks(Box b,int d,vector<Box>&v){if(b.depth==d){v.push_back(b);return;}int j=b.depth%4;tasks(child(b,j,-1),d,v);tasks(child(b,j,1),d,v);}

vector<Box> readboxes(string fn){vector<Box> v;ifstream f(fn);assert(f);Box b;string z;while(f>>b.chart>>b.depth){for(double&x:b.c){f>>z;x=stod(z);}for(double&x:b.w){f>>z;x=stod(z);}assert(f);v.push_back(b);}return v;}
struct Rec{Box b;char kind;double low;};
struct Result{uint64_t tested=0,pass=0,open=0,hold=0,gc=0,gh=0;array<uint64_t,7> tried{},hits{};double lo=INFINITY;vector<Rec> records;};
double ladder(const Box&b,int mode,array<double,4>&s,double &e,Result&r){
 double l=0;
 gramtest=mode>=20;if(gramtest)mode-=20;
 tighter=mode>=6;bern=mode>=9;
 if(mode>=9)mode-=9;else if(mode>=6)mode-=6;
 vector<int> orders= mode==6?vector<int>{1}:mode==7?vector<int>{1,2}:mode==8?vector<int>{2,3}:mode==9?vector<int>{2,3,4,6}:mode==0?vector<int>{6}:mode==1?vector<int>{2}:mode==2?vector<int>{3}:mode==3?vector<int>{2,3,6}:mode==4?vector<int>{1,2,3,6}:vector<int>{0,1,2,3,6};
 for(int n:orders){r.tried[n]++;l=lower(b,s,e,n);if(l>target){r.hits[n]++;return l;}}
 return l;
}
void runroot(Box b,Result&r,int cap,int md,int mode){
 // Same inherited depth-first split as G3028; each root is a disjoint task.
 if(reserved(b)){r.hold++;r.records.push_back({b,'L',0});return;}
 if(r.tested>=uint64_t(cap)||b.depth>=md){r.open++;r.records.push_back({b,'O',0});return;}
 r.tested++;array<double,4>s;double e,l=ladder(b,mode,s,e,r);
 if(l>target){r.pass++;r.lo=min(r.lo,l);r.records.push_back({b,'P',l});return;}
 int j=max_element(b.w.begin(),b.w.end())-b.w.begin();double best=-1,m=b.w[j];
 for(int k=0;k<4;k++)if(b.w[k]>=m/4&&s[k]>best){j=k;best=s[k];}
 runroot(child(b,j,-1),r,cap,md,mode);runroot(child(b,j,1),r,cap,md,mode);
}

struct Item{Box b;double key;uint64_t id;};
struct Less{bool operator()(const Item&a,const Item&b)const{return a.key!=b.key?a.key>b.key:a.b.depth!=b.b.depth?a.b.depth>b.b.depth:a.id>b.id;}};
void bestroot(Box root,Result&r,int cap,int md,int mode,double alpha){
 priority_queue<Item,vector<Item>,Less> q;uint64_t id=0;q.push({root,-INFINITY,id++});
 while(!q.empty()){
  auto item=q.top();q.pop();Box b=item.b;
  if(reserved(b)){r.hold++;r.records.push_back({b,'L',0});continue;}
  if(r.tested>=uint64_t(cap)||b.depth>=md){r.open++;r.records.push_back({b,'O',0});continue;}
  r.tested++;array<double,4>s;double e,l=ladder(b,mode,s,e,r);
  if(l>target){r.pass++;r.lo=min(r.lo,l);r.records.push_back({b,'P',l});continue;}
  int j=max_element(b.w.begin(),b.w.end())-b.w.begin();double best=-1,m=b.w[j];
  for(int k=0;k<4;k++)if(b.w[k]>=m/4&&s[k]>best){j=k;best=s[k];}
  // Child nodes inherit parent's estimated Hermitian error; scheduling only.
  double a=isfinite(e)?log2(max(e,1e-30)):1000;
  double key=a+alpha*(b.depth+1-root.depth);
  q.push({child(b,j,-1),key,id++});q.push({child(b,j,1),key,id++});
 }
}
int main(int argc,char**argv){
 static_assert(numeric_limits<double>::is_iec559);assert(fegetround()==FE_TONEAREST);
 int k=5;for(int i=0;i<4;i++)for(int j=i;j<4;j++)ix[i][j]=ix[j][i]=k++;
 load();assert(argc>=5);
 int mode=atoi(argv[1]),cap=atoi(argv[2]),md=atoi(argv[3]);assert(md<=60);
 vector<Box> v=readboxes(argv[4]);vector<Result> r(v.size());double start=omp_get_wtime();double alpha=argc>6?atof(argv[6]):-1;
 #pragma omp parallel for schedule(dynamic)
 for(int i=0;i<(int)v.size();i++){gram_calls=gram_hits=0;if(alpha<0)runroot(v[i],r[i],cap,md,mode);else bestroot(v[i],r[i],cap,md,mode,alpha);r[i].gc=gram_calls;r[i].gh=gram_hits;}
 uint64_t tested=0,pass=0,open=0,hold=0;array<uint64_t,7> tried{},hits{};long double p=0,o=0,h=0;double low=INFINITY;
 ofstream f(argc>5?argv[5]:"cone3099_records.txt");
 for(int i=0;i<(int)v.size();i++){
  auto&t=r[i];tested+=t.tested;pass+=t.pass;open+=t.open;hold+=t.hold;low=min(low,t.lo);
  for(int j=0;j<=6;j++){tried[j]+=t.tried[j];hits[j]+=t.hits[j];}
  for(auto &q:t.records){auto&b=q.b;long double vol=ldexp(1.L,-b.depth-1);
   if(q.kind=='P')p+=vol;else if(q.kind=='O')o+=vol;else h+=vol;
   f<<i<<" "<<q.kind<<" "<<b.chart<<" "<<b.depth;for(double x:b.c)f<<" "<<hexfloat<<x;for(double x:b.w)f<<" "<<hexfloat<<x;f<<" "<<hexfloat<<q.low<<"\n";
  }
 }
 cout<<setprecision(17)<<"mode "<<mode<<" roots "<<v.size()<<" tests "<<tested<<" pass "<<pass<<" open "<<open<<" local "<<hold<<" min "<<low<<" volume P "<<p<<" O "<<o<<" L "<<h<<" alpha "<<alpha<<" seconds "<<omp_get_wtime()-start<<"\n";
 uint64_t gc=0,gh=0;for(auto&t:r){gc+=t.gc;gh+=t.gh;}cout<<"gram calls "<<gc<<" hits "<<gh<<"\n";
 for(int j=0;j<=6;j++)cout<<"order "<<j<<" calls "<<tried[j]<<" hits "<<hits[j]<<"\n";
}
