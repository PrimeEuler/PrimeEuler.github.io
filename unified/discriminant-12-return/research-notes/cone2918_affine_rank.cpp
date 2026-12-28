// Compact secant interval rank cover. All input boxes dyadic, IEEE binary64 RN.
// Affine enclosing forms c + sum l_j*t_j + [-r,r], |t_j|<=1.
// Every bound inflated by eps=2^-40, exceeding the <100-operation RN gamma
// (2^-53 unit roundoff) on the nonnegative sums/products; additive eps also
// covers subnormal underflow and cancellation of nominal coefficients.
// No fast-math, no FMA contraction. Invalid/non-finite values never certify.
#include <array>
#include <vector>
#include <deque>
#include <cmath>
#include <algorithm>
#include <iostream>
#include <iomanip>
#include <limits>
#include <cstdlib>
#include <cassert>
#include <cfenv>
#include <fstream>
#include <cstdint>
#include "cone2917_secant_eval.hpp"
static constexpr double eps=0x1p-40;
static inline double up(double x){return std::nextafter(x,std::numeric_limits<double>::infinity());}
struct A{
 double c,l[4],r;
 A(double x=0):c(x),l{0,0,0,0},r(0){}
 static A input(double c,double w,int j){A x(c);x.l[j]=w;return x;}
 double sumlin()const{return fabs(l[0])+fabs(l[1])+fabs(l[2])+fabs(l[3]);}
 double mag()const{return fabs(c)+sumlin()+r;}
};
static inline A operator-(A x){x.c=-x.c;for(double &v:x.l)v=-v;return x;}
static inline A operator+(const A&x,const A&y){
 A z(x.c+y.c);for(int i=0;i<4;i++)z.l[i]=x.l[i]+y.l[i];
 z.r=up((x.r+y.r)+eps*(1+x.mag()+y.mag()));return z;
}
static inline A operator-(const A&x,const A&y){return x+(-y);}
static inline A operator*(const A&x,const A&y){
 A z(x.c*y.c);for(int i=0;i<4;i++)z.l[i]=x.c*y.l[i]+y.c*x.l[i];
 const double tx=x.sumlin()+x.r,ty=y.sumlin()+y.r;
 z.r=up(fabs(x.c)*y.r+fabs(y.c)*x.r+tx*ty+eps*(1+x.mag()*y.mag()));
 return z;
}
static inline A pow(A x,int n){assert(n>=0);A r(1);while(n){if(n&1)r=r*x;n>>=1;if(n)x=x*x;}return r;}
static inline A recipD(const A&x){
 // Only used for actual quaternion squared norm D>=1.
 assert(x.c>=1 && std::isfinite(x.c));
 const double t=x.sumlin()+x.r,d2=x.c*x.c;
 A y(1/x.c);for(int i=0;i<4;i++)y.l[i]=-x.l[i]/d2;
 // Taylor identity 1/(c+t)=1/c-t/c²+t²/[c²(c+t)].
 // Lower bound actual D>=1, can also use affine lower with safe slack.
 const double lower=std::max(1.0,x.c-t-eps*(1+x.mag()));
 y.r=up((x.r+t*t/lower)/d2+eps*(1+x.mag()*x.mag()+fabs(y.c)+y.sumlin()));
 return y;
}
struct Box{std::array<double,4> c,w;int chart,depth;};
static void eval(const Box&b,A *M){
 A q[4];int j=0;
 for(int i=0;i<4;i++)q[i]=i==b.chart?A(1):A::input(b.c[j],b.w[j],j),j+=(i!=b.chart);
 A x=q[1],y=q[2],z=q[3],w=q[0],xx=x*x,yy=y*y,zz=z*z,ww=w*w;
 A inv=recipD(ww+xx+yy+zz);
 A f[10]={
 (ww+xx-yy-zz)*inv,2*(x*y+w*z)*inv,2*(x*z-w*y)*inv,
 2*(x*y-w*z)*inv,(ww-xx+yy-zz)*inv,2*(y*z+w*x)*inv,
 2*(x*z+w*y)*inv,2*(y*z-w*x)*inv,(ww-xx-yy+zz)*inv,A::input(b.c[3],b.w[3],3)};
 secant_eval(f,M);
}
// Approximate pseudoinverse P at center, used only as untrusted proposed
// floating constants; the interval PC-I test below is the certificate.
static bool inverse(const A*M,double P[4][8]){
 double G[4][8]={};
 for(int i=0;i<4;i++){G[i][4+i]=1;for(int j=0;j<4;j++)for(int k=0;k<8;k++)G[i][j]+=M[k*4+i].c*M[k*4+j].c;}
 for(int i=0;i<4;i++){
  int p=i;for(int j=i+1;j<4;j++)if(fabs(G[j][i])>fabs(G[p][i]))p=j;
  if(!std::isfinite(G[p][i])||fabs(G[p][i])<1e-20)return false;
  for(int j=0;j<8;j++)std::swap(G[i][j],G[p][j]);
  double h=G[i][i];for(int j=0;j<8;j++)G[i][j]/=h;
  for(int k=0;k<4;k++)if(k!=i){double a=G[k][i];for(int j=0;j<8;j++)G[k][j]-=a*G[i][j];}
 }
 for(int i=0;i<4;i++)for(int k=0;k<8;k++){P[i][k]=0;for(int j=0;j<4;j++)P[i][k]+=G[i][4+j]*M[k*4+j].c;if(!std::isfinite(P[i][k]))return false;}
 return true;
}
static bool rankbox(const Box&b,double &lower,std::array<double,4>&scores){
 A M[32];eval(b,M);double P[4][8];scores.fill(0);
 for(const A&v:M)if(!std::isfinite(v.mag())||v.r<0)return false;
 if(!inverse(M,P))return false;
 double err=0,pnorm=0;
 for(int i=0;i<4;i++){
  double row=0,pn=0;
  for(int k=0;k<8;k++)pn+=fabs(P[i][k]);
  pnorm=std::max(pnorm,up(pn+eps*(1+pn)));
  for(int j=0;j<4;j++){
   double z=(i==j)?-1:0,l[4]={},rad=0,mag=1;
   for(int k=0;k<8;k++){
    double p=P[i][k];const A& a=M[k*4+j];
    z+=p*a.c;rad+=fabs(p)*a.r;mag+=fabs(p)*a.mag();
    for(int h=0;h<4;h++)l[h]+=p*a.l[h];
   }
   double x=fabs(z)+rad;
   for(int h=0;h<4;h++){x+=fabs(l[h]);scores[h]+=fabs(l[h]);}
   // Center, linear coefficient and residual rounding; up bounds exact infinity row sum.
   row+=up(x+eps*(1+mag));
  }
  err=std::max(err,up(row+eps*(1+row)));
 }
 if(!(err<0.8)|| !std::isfinite(err)||!(pnorm>0))return false;
 // ||C y||2 >= (1-||I-PC||inf)/(2||P||inf) ||y||2 since y has 4 coordinates.
 lower=std::nextafter((1-err)/(2*pnorm)*(1-eps),0.0);
 return lower>0;
}
static int splitdim(const Box&b,const std::array<double,4>&score){
 double maxw=*std::max_element(b.w.begin(),b.w.end());
 int best=std::max_element(b.w.begin(),b.w.end())-b.w.begin();
 double s=-1;
 for(int j=0;j<4;j++)if(b.w[j]>=maxw/4 && score[j]>s){best=j;s=score[j];}
 // Do not keep splitting a narrow direction if all first-order scores vanish.
 if(s<=0)best=std::max_element(b.w.begin(),b.w.end())-b.w.begin();
 return best;
}
int main(int argc,char**argv){
 static_assert(std::numeric_limits<double>::is_iec559);
 assert(std::fegetround()==FE_TONEAREST);
 unsigned long long cap=argc>1?std::strtoull(argv[1],nullptr,10):100000;
 const int maxdepth=argc>2?atoi(argv[2]):48;
 std::deque<Box> todo;
 for(int j:{0,2})todo.push_back({{0,0,0,.5},{1,1,1,.5},j,0});
 // Exact cover volumes represented by counts by depth, not floating remaining volume.
 std::array<uint64_t,81> done{},open{};double minlower=1e100;
 uint64_t tested=0,pass=0;int deepest=0;
 // breadth-first to establish high-volume cover; all undecided boxes retained.
 while(!todo.empty() && tested<cap){
  Box b=todo.front();todo.pop_front();tested++;
  std::array<double,4> score;double margin;
  if(rankbox(b,margin,score)){done[b.depth]++;pass++;minlower=std::min(minlower,margin);deepest=std::max(deepest,b.depth);}
  else if(b.depth>=maxdepth)open[b.depth]++;
  else{int j=splitdim(b,score);b.w[j]*=.5;b.depth++;Box a=b;a.c[j]-=b.w[j];b.c[j]+=b.w[j];todo.push_back(a);todo.push_back(b);}
  if(tested%100000==0)std::cerr<<"tested "<<tested<<" pass "<<pass<<" queue "<<todo.size()<<" current depth "<<b.depth<<" minlower "<<minlower<<"\n";
 }
 for(auto&b:todo)open[b.depth]++;
 long double cv=0,ov=0;
 for(int d=0;d<=maxdepth;d++){cv+=std::ldexp((long double)done[d],-d-1);ov+=std::ldexp((long double)open[d],-d-1);}
 std::cout<<std::setprecision(17)<<"tested "<<tested<<" passed "<<pass<<" queue "<<todo.size()<<" deepest_certified "<<deepest<<"\n";
 std::cout<<"covered fraction "<<cv<<" unresolved fraction "<<ov<<" min_certified_lower "<<minlower<<"\n";
 for(int d=0;d<=maxdepth;d++)if(done[d]||open[d])std::cout<<"depth "<<d<<" pass "<<done[d]<<" open "<<open[d]<<"\n";
 std::cout<<"FULL "<<(ov==0?"YES":"NO")<<"\n";
}
