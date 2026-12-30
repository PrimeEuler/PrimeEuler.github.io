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
A inverseD(const A&x){
 // D=q.q>=1; use exact identity around fixed binary center x0.
 double x0=x.a[0];assert(x0>=1&&isfinite(x0));
 A h=x-A(x0),inv=A::uncertain(nextafter(1/x0,0.),up(1/x0));
 A z=inv-h*inv*inv+h*h*inv*inv*inv;
 double r=h.norm();z.r=guard(z.r+guard(r*r*r*inv.norm()*inv.norm()*inv.norm()));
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
vector<Term> terms;
void load(){ifstream f("cone3027_projected_moments6.txt");assert(f);int x,y,z,e,r,i;long long l,h;while(f>>x>>y>>z>>e>>r>>i>>l>>h){double a=nextafter(ldexp((double)l,-60),-INFINITY),b=up(ldexp((double)h,-60));terms.push_back({x,y,z,e,r,i,A::uncertain(a,b)});}assert(terms.size()==1390);}
struct Box{array<double,4> c,w;int chart,depth;};
thread_local CA mat[R][K];
void evaluate(const Box&b){
 A Q[4];for(int i=0,j=0;i<4;i++)Q[i]=i==b.chart?A(1):A::variable(b.c[j],b.w[j],j),j+=(i!=b.chart);
 A w=Q[0],x=Q[1],y=Q[2],z=Q[3];
 A D=w*w+x*x+y*y+z*z,di=inverseD(D);
 A M[3][3]={{w*w+x*x-y*y-z*z,(x*y-w*z)*2,(x*z+w*y)*2},{(x*y+w*z)*2,w*w-x*x+y*y-z*z,(y*z-w*x)*2},{(x*z-w*y)*2,(y*z+w*x)*2,w*w-x*x-y*y+z*z}};
 for(auto&r:M)for(auto&v:r)v=v*di;
 A c=(A::variable(b.c[3],b.w[3],3)+A(1))*.5;S2=A(1)-c*c;
 const A h=A::uncertain(nextafter(sqrt(.5),0.),up(sqrt(.5)));
 for(int roll=0;roll<4;roll++){
  P k[3],p[3],q[3];for(int i=0;i<3;i++){
   auto get=[&](int j){return roll<3?M[(i+roll)%3][j]:i==0?M[0][j]:i==1?(M[1][j]+M[2][j])*h:(M[2][j]-M[1][j])*h;};
   A m=get(0),d=get(1);k[i]=P(c*m,d);p[i]=P(c*d,-m);q[i]=P(get(2));
  }
  P pw[3][9];for(int i=0;i<3;i++){pw[i][0]=P(1.);pw[i][1]=k[i];for(int j=2;j<9;j++)pw[i][j]=pw[i][j-1]*k[i];}
  P mon[9][9][2];
  for(int i=0;i<=8;i++)for(int j=0;j<=8-i;j++){mon[i][j][0]=pw[0][i]*pw[1][j];if(i+j<8)mon[i][j][1]=mon[i][j][0]*pw[2][1];}
  int is[5]={0,0,1,0,1},js[5]={0,1,1,2,2};
  P E[2][5];for(int u=0;u<5;u++){int i=is[u],j=js[u];E[0][u]=p[i]*p[j]-q[i]*q[j];E[1][u]=p[i]*q[j]+q[i]*p[j];}
  P val[2][9][9][2][5];bool ready[9][9][2][5]{};
  for(int i=0;i<8;i++)for(int j=0;j<K;j++)mat[roll*8+i][j]=CA{};
  for(const auto&t:terms){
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
double lower(const Box&b,array<double,4>&score,double &err){
 evaluate(b);score.fill(0);
 C Q[R][K]{},T[K][K]{};if(!qr(Q,T)){err=INFINITY;return 0;}
 double E[K][K]{};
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
  m[0]-=(i==j);for(int h=0;h<N;h++)r+=abs(m[h]);
  for(int h=0;h<4;h++)score[h]+=abs(m[1+h]);
  // 256 complex weighted terms per coefficient, each <= 12 rounded ops;
  // extra allowance beyond gamma_1024 to cover norm, weight, sum and constants.
  E[i][j]=E[j][i]=up((r+0x1p-35*(1+r+mag))*(1+0x1p-35));
 }
 err=0;for(int i=0;i<K;i++){double s=0;for(int j=0;j<K;j++)s+=E[i][j];err=max(err,guard(s));}
 if(err>=1)return 0;double den=guard(spec(Q)*spec(T));
 return max(0.,nextafter((1-err)/den*(1-eps)-1.2e-9,-INFINITY));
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
int main(int argc,char**argv){
 static_assert(numeric_limits<double>::is_iec559);assert(fegetround()==FE_TONEAREST);
 int k=5;for(int i=0;i<4;i++)for(int j=i;j<4;j++)ix[i][j]=ix[j][i]=k++;
 load();
 if(argc>1&&string(argv[1])=="matrix"){
  Box b{};b.w.fill(0);while(cin>>b.chart>>b.c[0]>>b.c[1]>>b.c[2]>>b.c[3]){
   evaluate(b);cout<<setprecision(17);
   for(int i=0;i<R;i++)for(int j=0;j<K;j++)cout<<mat[i][j][0].a[0]<<" "<<mat[i][j][1].a[0]<<" "<<mat[i][j][0].r<<" "<<mat[i][j][1].r<<"\n";
  }return 0;
 }
 if(argc>1&&string(argv[1])=="probe"){
  for(int chart:{0,2})for(double w:{0.,.001,.002,.004,.008,.016,.032,.064,.125}){
   Box b{{.27,-.18,.61,.7},{w,w,w,w},chart,0};array<double,4>s;double e;double l=lower(b,s,e);
   cout<<setprecision(16)<<"probe "<<chart<<" "<<w<<" error "<<e<<" lower "<<l<<" center max tail "<<mat[0][0][0].r<<endl;
  }
  return 0;
 }
 uint64_t cap=argc>1?strtoull(argv[1],nullptr,10):100;int d=argc>2?atoi(argv[2]):6,md=argc>3?atoi(argv[3]):50;if(argc>4)target=atof(argv[4]);if(argc>5)hr=atof(argv[5]);assert(md<=60);
 vector<Box> v;for(int j:{0,2})tasks(Box{{0,0,0,0},{1,1,1,1},j,0},d,v);
 vector<Res> r(v.size());int done=0;
 #pragma omp parallel for schedule(dynamic)
 for(int i=0;i<(int)v.size();i++){explore(v[i],r[i],cap,md);
 #pragma omp critical
 {done++;if(done%8==0)cerr<<"tasks "<<done<<"/"<<v.size()<<" last tests "<<r[i].tested<<" pass "<<r[i].pass<<endl;}}
 Res a;for(auto&t:r){a.tested+=t.tested;a.pass+=t.pass;a.open+=t.open;a.reserve+=t.reserve;a.low=min(a.low,t.low);for(int j=0;j<=md;j++){a.yes[j]+=t.yes[j];a.no[j]+=t.no[j];a.hold[j]+=t.hold[j];}}
 long double c=0,o=0,h=0;
 cout<<setprecision(17)<<"target "<<target<<" reserve halfwidth "<<hr<<" tests "<<a.tested<<" pass "<<a.pass<<" reserved "<<a.reserve<<" unresolved "<<a.open<<" min accepted "<<a.low<<endl;
 for(int j=0;j<=md;j++){c+=ldexp((long double)a.yes[j],-j-1);o+=ldexp((long double)a.no[j],-j-1);h+=ldexp((long double)a.hold[j],-j-1);if(a.yes[j]+a.no[j]+a.hold[j])cout<<"depth "<<j<<" pass "<<a.yes[j]<<" reserve "<<a.hold[j]<<" open "<<a.no[j]<<endl;}
 cout<<"passed volume "<<c<<" reserved volume "<<h<<" open volume "<<o<<endl;
 ofstream f("cone3028_frontier.txt");for(auto&t:r)for(auto&b:t.frontier){f<<b.chart<<" "<<b.depth;for(double x:b.c)f<<" "<<hexfloat<<x;for(double x:b.w)f<<" "<<hexfloat<<x;f<<"\n";}
}
