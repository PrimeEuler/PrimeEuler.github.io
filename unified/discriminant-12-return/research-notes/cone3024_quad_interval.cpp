// Interval finite-frequency compact secant using 10-point exact Gauss polynomial rule,
// parity algebra s^2=1-c^2, scaled multivariate jets through order two.
// Compile no fast math / FMA; binary long double, round-to-nearest, outward nextafter.
#include <array>
#include <vector>
#include <cmath>
#include <algorithm>
#include <iostream>
#include <iomanip>
#include <fstream>
#include <cassert>
#include <limits>
#include <cfenv>
#include <cstdlib>
#include <string>
#include <quadmath.h>
using namespace std;
using L=__float128;
L up(L x){return nextafterq(x,INFINITY);} L dn(L x){return nextafterq(x,-INFINITY);}
struct I{L a=0,b=0;I()=default;I(int v):a(v),b(v){} I(L a_,L b_):a(a_),b(b_){assert(a<=b&&finiteq(a)&&finiteq(b));}bool zero()const{return a==0&&b==0;} L ab()const{return max(fabsq(a),fabsq(b));}};
I operator+(I a,I b){if(a.zero())return b;if(b.zero())return a;return {dn(a.a+b.a),up(a.b+b.b)};}
I operator-(I a){return {-a.b,-a.a};}
I operator-(I a,I b){return a+-b;}
I operator*(I a,I b){if(a.zero()||b.zero())return {}; L z[]={a.a*b.a,a.a*b.b,a.b*b.a,a.b*b.b};return {dn(*min_element(z,z+4)),up(*max_element(z,z+4))};}
I operator/(I a,I b){assert(b.a*b.b>0);return a*I(dn(1/b.b),up(1/b.a));}
I rat(int a,int b){return I(a)/I(b);}
I readI(istream&f){string a,b;f>>a>>b;assert(f);return {dn(strtoflt128(a.c_str(),nullptr)),up(strtoflt128(b.c_str(),nullptr))};}
I around(L v,L h){return {dn(v-h),up(v+h)};}
constexpr int V=5, N=21;
constexpr L scale=(L)0x1p-8L;
int ix[V][V];
struct J{
 array<I,N> a{};J()=default;J(int v){a[0]=I(v);}J(I v){a[0]=v;}
 static J var(I v,int j){J z(v);z.a[j+1]=I(scale,scale);return z;}
 L norm() const{L n=0;for(auto v:a)n=up(n+v.ab());return n;}
};
J operator+(J a,const J&b){for(int i=0;i<N;i++)a.a[i]=a.a[i]+b.a[i];return a;}
J operator-(J a){for(auto&x:a.a)x=-x;return a;}
J operator-(J a,const J&b){return a+-b;}
J operator*(J a,I b){for(auto&x:a.a)x=x*b;return a;}
J operator*(I b,J a){return a*b;}
J operator*(const J&a,const J&b){
 J c;c.a[0]=a.a[0]*b.a[0];for(int j=0;j<V;j++)c.a[j+1]=a.a[0]*b.a[j+1]+a.a[j+1]*b.a[0];
 for(int i=0;i<V;i++)for(int j=i;j<V;j++){int k=ix[i][j];I v=a.a[0]*b.a[k]+a.a[k]*b.a[0]+a.a[i+1]*b.a[j+1];if(i!=j)v=v+a.a[j+1]*b.a[i+1];c.a[k]=v;}
 return c;
}
J inv(const J&a){
 J c;c.a[0]=I(1)/a.a[0];for(int i=0;i<V;i++)c.a[i+1]=-a.a[i+1]*c.a[0]*c.a[0];
 for(int i=0;i<V;i++)for(int j=i;j<V;j++){int k=ix[i][j];I v=a.a[k]*c.a[0]+a.a[i+1]*c.a[j+1];if(i!=j)v=v+a.a[j+1]*c.a[i+1];c.a[k]=-v*c.a[0];}
 return c;
}
J S2;
struct P{J a,b;P()=default;P(J x):a(x){} P(J x,J y):a(x),b(y){} P(int x):a(x){} L norm()const{return up(a.norm()+b.norm());}};
P operator+(P a,const P&b){return {a.a+b.a,a.b+b.b};}
P operator-(P a){return {-a.a,-a.b};}
P operator-(P a,const P&b){return a+-b;}
P operator*(P a,I b){return {a.a*b,a.b*b};}
P operator*(I b,P a){return a*b;}
P operator*(const P&a,const P&b){return {a.a*b.a+(a.b*b.b)*S2,a.a*b.b+a.b*b.a};}
P operator*(P a,const J& b){return {a.a*b,a.b*b};}
using JV=array<J,3>;using PV=array<P,3>;using IV=array<I,3>;using PM=array<PV,3>;
P dot(const PV&a,const IV&b){P z;for(int i=0;i<3;i++)z=z+a[i]*b[i];return z;}
PV mv(const PM&A,const IV&b){PV z;for(int i=0;i<3;i++)z[i]=dot(A[i],b);return z;}
PM tensor(const PV&p,const PV&q,int cross){PM E;for(int i=0;i<3;i++)for(int j=0;j<3;j++)E[i][j]=cross?p[i]*q[j]+q[i]*p[j]:p[i]*p[j]-q[i]*q[j];return E;}
I nodes[10],weights[10],sq[6],hrot,W[2][6],R[2][6][6];
void load(){
 ifstream f("cone3021_retarded_constants.txt");assert(f);
 for(int i=0;i<10;i++){nodes[i]=readI(f);weights[i]=readI(f);assert(nodes[i].a>0&&nodes[i].b<1&&weights[i].a>0);}
 for(auto&x:sq)x=readI(f);hrot=readI(f);
 for(int j=0;j<2;j++){for(auto&x:W[j])x=readI(f);for(auto&r:R[j])for(auto&x:r)x=readI(f);}
}
struct PC{P re,im;}; struct JC{J re,im;};
struct Segment{P alpha0,alpha1,beta0,beta1,beta2,u0,u1;I w0,w1;};
pair<P,P> exp_poly(P z){
 P power(1),a(1),b;for(int n=1;n<=16;n++){power=(power*z)*rat(1,n);if(n%4==0)a=a+power;if(n%4==1)b=b-power;if(n%4==2)a=a-power;if(n%4==3)b=b+power;}return {a,b};
}
L maxTail=0;
void tail(P&z,L r){I e(-r,r);for(auto&x:z.a.a)x=x+e;for(auto&x:z.b.a)x=x+e;}
PC integral(const Segment&g,const J&omega){
 PC out;
 for(int n=0;n<10;n++){
   I l=nodes[n];P a=g.alpha0+g.alpha1*l,b=(g.beta0+g.beta1*l+g.beta2*(l*l))*omega;
   auto [A,B]=exp_poly((g.u0+g.u1*l)*omega);
   I w=(g.w0+g.w1*l)*weights[n];
   out.re=out.re+(a*A+b*B)*w;
   out.im=out.im+(a*B-b*A)*w;
 }
 // Uniform l in [0,1]: coefficient jet L1 norm submultiplicative;
 // P algebra norm submultiplicative provided ||S2||<=1.
 I l(0,1);P a=g.alpha0+g.alpha1*l,b=(g.beta0+g.beta1*l+g.beta2*(l*l))*omega;
 L z=((g.u0+g.u1*l)*omega).norm();assert(z<1);
 I v(1);for(int n=1;n<=17;n++)v=v*I(z,z)/I(n);
 I e=v/(I(1)-I(z,z)/I(18));I amp(0,up(a.norm()+b.norm()));
 L r=(e*amp*I(0,(g.w0+g.w1*l).ab())).b;maxTail=max(maxTail,r);
 tail(out.re,r);tail(out.im,r);return out;
}
array<JC,4> ray(const PV&k,const PV&p,const PV&q,int h,int sign,const J&omega){
 I D=sign>0?sq[h]:-sq[h],r=rat(h+3,2),a=rat(9-h,2);
 IV pp={rat(h+1,2),D,I(0)},U={I(-1),I(0),I(0)};
 P K=P(J(r))+dot(k,pp),sig=P(1)+k[0],kz=k[2];P KK=K*K,SS=sig*sig;
 array<JC,4> out;
 for(int j=0;j<2;j++){
   PM E=tensor(p,q,j);PV EP=mv(E,pp),EU=mv(E,U);P pep=dot(EP,pp),peu=dot(EP,U),ueu=dot(EU,U);
   Segment g{P(), -K*kz*pep*I(2)+KK*EP[2],P(),P(),-KK*kz*pep*rat(1,2),P(-6),K,I(1),I(-1)};
   Segment f{sig*kz*peu*I(2)+SS*EP[2],(-sig*kz*ueu*I(2)-SS*EU[2])*a,-SS*kz*pep*rat(1,2),SS*kz*peu*a,-SS*kz*ueu*(a*a*rat(1,2)),K-P(6),sig*a,I(),-a*a};
   PC A=integral(g,omega), B=integral(f,omega);P re=A.re+B.re,im=A.im+B.im;
   out[j]={re.a,im.a};out[2+j]={re.b,im.b};
 }
 return out;
}
void evaluate(array<J,5>&q){
 J w=q[0],x=q[1],y(1),z=q[2],t=q[3],omega=q[4];J D=w*w+x*x+y*y+z*z,di=inv(D);
 J M[3][3]={{w*w+x*x-y*y-z*z,(x*y-w*z)*I(2),(x*z+w*y)*I(2)}, {(x*y+w*z)*I(2),w*w-x*x+y*y-z*z,(y*z-w*x)*I(2)}, {(x*z-w*y)*I(2),(y*z+w*x)*I(2),w*w-x*x-y*y+z*z}};
 for(auto&r:M)for(auto&v:r)v=v*di;
 J c=(t+J(1))*rat(1,2);S2=J(1)-c*c;assert(S2.norm()<=1);
 JC G[4][4];
 for(int roll=0;roll<4;roll++){
   JV m,d,n;
   for(int i=0;i<3;i++){
      auto get=[&](int j){return roll<3?M[(i+roll)%3][j]:i==0?M[0][j]:i==1?(M[1][j]+M[2][j])*hrot:(M[2][j]-M[1][j])*hrot;};
      m[i]=get(0);d[i]=get(1);n[i]=get(2);
   }
   PV k,p,qq;for(int i=0;i<3;i++){k[i]=P(c*m[i],d[i]);p[i]=P(c*d[i],-m[i]);qq[i]=P(n[i]);}
   JC parity[2][6][4];
   for(int i=0;i<6;i++){
      auto A=ray(k,p,qq,i,1,omega),B=ray(k,p,qq,i,-1,omega);
      I f=I(1)/(I(2)*sq[i]);for(int j=0;j<4;j++){parity[0][i][j]={(A[j].re+B[j].re)*rat(1,2),(A[j].im+B[j].im)*rat(1,2)};parity[1][i][j]={(A[j].re-B[j].re)*f,(A[j].im-B[j].im)*f};}
   }
   for(int j=0;j<2;j++){
      JC res[6][4];
      for(int i=0;i<6;i++)for(int g=0;g<4;g++)for(int h=0;h<6;h++){res[i][g].re=res[i][g].re+parity[j][h][g].re*R[j][i][h];res[i][g].im=res[i][g].im+parity[j][h][g].im*R[j][i][h];}
      for(int a=0;a<4;a++)for(int b=a;b<4;b++)for(int i=0;i<6;i++){
        I w=W[j][i]*rat(1,3);
        G[a][b].re=G[a][b].re+(res[i][a].re*res[i][b].re+res[i][a].im*res[i][b].im)*w;
        if(a!=b)G[a][b].im=G[a][b].im+(res[i][a].re*res[i][b].im-res[i][a].im*res[i][b].re)*w;
      }
   }
 }
 auto fmt=[](L a){char b[128];quadmath_snprintf(b,sizeof b,"%.28Qa",a);return string(b);};
 for(int i=0;i<4;i++)for(int j=i;j<4;j++)for(int k=0;k<N;k++)cout<<i<<" "<<j<<" "<<k<<" "<<fmt(G[i][j].re.a[k].a)<<" "<<fmt(G[i][j].re.a[k].b)<<" "<<fmt(G[i][j].im.a[k].a)<<" "<<fmt(G[i][j].im.a[k].b)<<"\n";
 cerr<<"maximum integral jet tail "<<setprecision(12)<<(long double)maxTail<<"\n";
}
int main(int argc,char**argv){
 static_assert(FLT128_MANT_DIG==113);assert(fegetround()==FE_TONEAREST);
 int k=6;for(int i=0;i<V;i++)for(int j=i;j<V;j++)ix[i][j]=ix[j][i]=k++;assert(k==N);load();
 array<J,5> q;for(int j=0;j<V;j++)q[j]=J::var(readI(cin),j);evaluate(q);
}
