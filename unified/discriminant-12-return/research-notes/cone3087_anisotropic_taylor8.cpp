// Projected low moments plus validated high-order correction, rotated Gram jets.
// G3022 10-point exact Gauss polynomial rule for high-order correction only.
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
using namespace std;
using L=long double;
L up(L x){return nextafterl(x,INFINITY);} L dn(L x){return nextafterl(x,-INFINITY);}
struct I{L a=0,b=0;I()=default;I(int v):a(v),b(v){} I(L a_,L b_):a(a_),b(b_){assert(a<=b&&isfinite(a)&&isfinite(b));}bool zero()const{return a==0&&b==0;} L ab()const{return max(fabsl(a),fabsl(b));}};
I operator+(I a,I b){if(a.zero())return b;if(b.zero())return a;return {dn(a.a+b.a),up(a.b+b.b)};}
I operator-(I a){return {-a.b,-a.a};}
I operator-(I a,I b){return a+-b;}
I operator*(I a,I b){if(a.zero()||b.zero())return {}; L z[]={a.a*b.a,a.a*b.b,a.b*b.a,a.b*b.b};return {dn(*min_element(z,z+4)),up(*max_element(z,z+4))};}
I operator/(I a,I b){assert(b.a*b.b>0);return a*I(dn(1/b.b),up(1/b.a));}
I rat(int a,int b){return I(a)/I(b);}
I readI(istream&f){string a,b;f>>a>>b;assert(f);return {dn(strtold(a.c_str(),nullptr)),up(strtold(b.c_str(),nullptr))};}
I around(L v,L h){return {dn(v-h),up(v+h)};}
constexpr int V=4, DEG=8, N=495;
constexpr L scale[V]={0x1p-7L,0x1p-7L,0x1p-5L,0x1p-7L};
using Multi=array<int,V>; vector<Multi> multi; vector<pair<int,int>> muls[N]; int deg[N];
L nadd(L a,L b){assert(a>=0&&b>=0);return a==0?b:b==0?a:up(a+b);}
L nmul(L a,L b){assert(a>=0&&b>=0);return a==0||b==0?0:up(a*b);}
struct J{
 array<I,N> a{};L tail=0;J()=default;J(int v){a[0]=I(v);}J(I v){a[0]=v;}
 static J var(I v,int j){J z(v);if(j<V)z.a[j+1]=I(scale[j],scale[j]);return z;}
 array<L,DEG+1> bins()const{array<L,DEG+1> b{};for(int i=0;i<N;i++)b[deg[i]]=nadd(b[deg[i]],a[i].ab());return b;}
 L norm()const{L n=tail;for(auto v:a)n=nadd(n,v.ab());return n;}
};
J operator+(J a,const J&b){for(int i=0;i<N;i++)a.a[i]=a.a[i]+b.a[i];a.tail=nadd(a.tail,b.tail);return a;}
J operator-(J a){for(auto&x:a.a)x=-x;return a;}
J operator-(J a,const J&b){return a+-b;}
J operator*(J a,I b){for(auto&x:a.a)x=x*b;a.tail=nmul(a.tail,b.ab());return a;}
J operator*(I b,J a){return a*b;}
J operator*(const J&a,const J&b){
 J c;
 for(int k=0;k<N;k++)for(auto [i,j]:muls[k])c.a[k]=c.a[k]+a.a[i]*b.a[j];
 auto aa=a.bins(),bb=b.bins();
 L sa=0,sb=0;for(int i=0;i<=DEG;i++){sa=nadd(sa,aa[i]);sb=nadd(sb,bb[i]);}
 L t=nadd(nmul(a.tail,nadd(sb,b.tail)),nmul(b.tail,sa));
 for(int i=0;i<=DEG;i++)for(int j=0;j<=DEG;j++)if(i+j>DEG)t=nadd(t,nmul(aa[i],bb[j]));
 c.tail=t;return c;
}
J inv(const J&a){
 J c;c.a[0]=I(1)/a.a[0];
 for(int k=1;k<N;k++){
  I v;for(auto [i,j]:muls[k])if(i!=0)v=v+a.a[i]*c.a[j];
  c.a[k]=-v*c.a[0];
 }
 // Exact low coefficients of a*c equal 1,0,...,0 (formal inverse).
 // Its high coefficient l1 residual is bounded by product tail.
 J prod=a*c;L non=a.tail;for(int k=1;k<N;k++)non=nadd(non,a.a[k].ab());
 L a0=min(fabsl(a.a[0].a),fabsl(a.a[0].b));assert(a.a[0].a*a.a[0].b>0);
 L gap=dn(a0-non);assert(gap>0);c.tail=(I(0,prod.tail)/I(gap,gap)).b;
 return c;
}
void addmult(Multi e,int left,int start){
 if(left==0){multi.push_back(e);return;}
 for(int j=start;j<V;j++){e[j]++;addmult(e,left-1,j);e[j]--;}
}
void setup(){
 for(int d=0;d<=DEG;d++)addmult(Multi{},d,0);
 assert(multi.size()==N);
 for(int i=0;i<N;i++)for(int k=0;k<V;k++)deg[i]+=multi[i][k];
 for(int i=0;i<N;i++)for(int j=0;j<N;j++){
  if(deg[i]+deg[j]>DEG)continue;
  Multi m{};for(int k=0;k<V;k++)m[k]=multi[i][k]+multi[j][k];
  auto it=find(multi.begin(),multi.end(),m);assert(it!=multi.end());muls[it-multi.begin()].push_back({i,j});
 }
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
struct Exps{P a7,b7,a6,b6;};
Exps exp_poly(P z){
 P power(1),a,b,a6;for(int n=1;n<=16;n++){
  power=(power*z)*rat(1,n);
  if(n==6)a6=-power;
  if(n<7)continue;
  if(n%4==0)a=a+power;if(n%4==1)b=b-power;if(n%4==2)a=a-power;if(n%4==3)b=b+power;
 }
 return {a,b,a+a6,b};
}
L maxTail=0;
void tail(P&z,L r){I e(-r,r);for(auto&x:z.a.a)x=x+e;for(auto&x:z.b.a)x=x+e;z.a.tail=nadd(z.a.tail,r);z.b.tail=nadd(z.b.tail,r);}
PC integral(const Segment&g,const J&omega){
 PC out;
 for(int n=0;n<10;n++){
   I l=nodes[n];P a=g.alpha0+g.alpha1*l,b=(g.beta0+g.beta1*l+g.beta2*(l*l))*omega;
   auto [A,B,C,D]=exp_poly((g.u0+g.u1*l)*omega);
   I w=(g.w0+g.w1*l)*weights[n];
   out.re=out.re+(a*A+b*D)*w;
   out.im=out.im+(a*B-b*C)*w;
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
I proj[8][6];
struct Term{int order,x,y,z,e,row;I v;};
vector<Term> terms;
I Tr[4][4],Ti[4][4];
void load_extra(){
 ifstream f("cone3034_ordered_projected_moments.txt");assert(f);
 for(auto&r:proj)for(auto&v:r)v=readI(f);
 int n;f>>n;assert(n==2367);
 for(int i=0;i<n;i++){Term t;f>>t.order>>t.x>>t.y>>t.z>>t.e>>t.row;t.v=readI(f);terms.push_back(t);}
 for(int i=0;i<4;i++)for(int j=0;j<4;j++){Tr[i][j]=readI(cin);Ti[i][j]=readI(cin);}
}
JC operator+(JC a,const JC&b){return {a.re+b.re,a.im+b.im};}
JC operator-(JC a){return {-a.re,-a.im};}
JC operator-(JC a,const JC&b){return a+-b;}
JC operator*(const JC&a,const JC&b){return {a.re*b.re-a.im*b.im,a.re*b.im+a.im*b.re};}
JC conj(JC a){return {a.re,-a.im};}
I lam;
void emit(int i,int j,const JC&z){
 for(int k=0;k<N;k++)cout<<i<<" "<<j<<" "<<k<<" "<<hexfloat<<z.re.a[k].a<<" "<<z.re.a[k].b<<" "<<z.im.a[k].a<<" "<<z.im.a[k].b<<"\n";
 cout<<i<<" "<<j<<" "<<-1<<" "<<hexfloat<<z.re.tail<<" "<<z.im.tail<<"\n";
}
void evaluate(array<J,5>&q){
 J w=q[0],x=q[1],y(1),z=q[2],t=q[3],omega=q[4];J D=w*w+x*x+y*y+z*z,di=inv(D);
 J M[3][3]={{w*w+x*x-y*y-z*z,(x*y-w*z)*I(2),(x*z+w*y)*I(2)}, {(x*y+w*z)*I(2),w*w-x*x+y*y-z*z,(y*z-w*x)*I(2)}, {(x*z-w*y)*I(2),(y*z+w*x)*I(2),w*w-x*x-y*y+z*z}};
 for(auto&r:M)for(auto&v:r)v=v*di;
 J c=(t+J(1))*rat(1,2);S2=J(1)-c*c;assert(S2.norm()<=1);
 J op[7];op[0]=J(1);for(int i=1;i<7;i++)op[i]=op[i-1]*omega;
 struct Key{int x,y,z,e,row,im;J v;};
 // Frequency polynomial coefficients are common to four rolls.
 vector<Key> coeff;
 // Group via dense fixed array indexed by monomial and row.
 static J C[9][9][2][5][8][2];static bool seen[9][9][2][5][8][2]{};
 for(const auto&t:terms){auto &v=C[t.x][t.y][t.z][t.e][t.row][t.order%2];v=v+op[t.order]*t.v;seen[t.x][t.y][t.z][t.e][t.row][t.order%2]=true;}
 for(int x=0;x<9;x++)for(int y=0;y<9;y++)for(int z=0;z<2;z++)for(int e=0;e<5;e++)for(int r=0;r<8;r++)for(int im=0;im<2;im++)if(seen[x][y][z][e][r][im])coeff.push_back({x,y,z,e,r,im,C[x][y][z][e][r][im]});

 JC G[4][4];
 for(int roll=0;roll<4;roll++){
   JV m,d,n;
   for(int i=0;i<3;i++){
      auto get=[&](int j){return roll<3?M[(i+roll)%3][j]:i==0?M[0][j]:i==1?(M[1][j]+M[2][j])*hrot:(M[2][j]-M[1][j])*hrot;};
      m[i]=get(0);d[i]=get(1);n[i]=get(2);
   }
   PV k,p,qq;for(int i=0;i<3;i++){k[i]=P(c*m[i],d[i]);p[i]=P(c*d[i],-m[i]);qq[i]=P(n[i]);}
   JC res[8][4];
   // Lower moments: exact orthogonal projection BEFORE interval evaluation.
   P pw[2][9];for(int i=0;i<2;i++){pw[i][0]=P(1);pw[i][1]=k[i];for(int j=2;j<9;j++)pw[i][j]=pw[i][j-1]*k[i];}
   P mon[9][9][2];for(int i=0;i<=8;i++)for(int j=0;j<=8-i;j++){mon[i][j][0]=pw[0][i]*pw[1][j];if(i+j<8)mon[i][j][1]=mon[i][j][0]*k[2];}
   int is[5]={0,0,1,0,1},js[5]={0,1,1,2,2};
   PM E0=tensor(p,qq,0),E1=tensor(p,qq,1);
   static P val[2][9][9][2][5];bool ready[9][9][2][5]{};
   for(const auto&u:coeff){
    if(!ready[u.x][u.y][u.z][u.e]){
     int i=is[u.e],j=js[u.e];val[0][u.x][u.y][u.z][u.e]=mon[u.x][u.y][u.z]*E0[i][j];
     val[1][u.x][u.y][u.z][u.e]=mon[u.x][u.y][u.z]*E1[i][j];ready[u.x][u.y][u.z][u.e]=true;
    }
    for(int j=0;j<2;j++){P v=val[j][u.x][u.y][u.z][u.e]*u.v;
     if(u.im){res[u.row][j].im=res[u.row][j].im+v.a;res[u.row][j+2].im=res[u.row][j+2].im+v.b;}
     else {res[u.row][j].re=res[u.row][j].re+v.a;res[u.row][j+2].re=res[u.row][j+2].re+v.b;}
    }
   }
   // Higher terms: same exact Gauss rule and jet tail bound as G3022,
   // but alpha starts at exp power 7 and -i omega beta starts at exp power 6.
   JC parity[2][6][4];
   for(int i=0;i<6;i++){
      auto A=ray(k,p,qq,i,1,omega),B=ray(k,p,qq,i,-1,omega);
      I f=I(1)/(I(2)*sq[i]);for(int j=0;j<4;j++){parity[0][i][j]={(A[j].re+B[j].re)*rat(1,2),(A[j].im+B[j].im)*rat(1,2)};parity[1][i][j]={(A[j].re-B[j].re)*f,(A[j].im-B[j].im)*f};}
   }
   for(int r=0;r<8;r++)for(int h=0;h<6;h++)for(int j=0;j<4;j++){
    res[r][j].re=res[r][j].re+parity[r%2][h][j].re*proj[r][h];
    res[r][j].im=res[r][j].im+parity[r%2][h][j].im*proj[r][h];
   }
   // Apply fixed complex right transformation BEFORE forming the Gram.
   for(int i=0;i<8;i++){
    JC rr[4];for(int a=0;a<4;a++)for(int b=0;b<4;b++){
     rr[a].re=rr[a].re+res[i][b].re*Tr[b][a]-res[i][b].im*Ti[b][a];
     rr[a].im=rr[a].im+res[i][b].im*Tr[b][a]+res[i][b].re*Ti[b][a];
    }
    for(int a=0;a<4;a++)for(int b=a;b<4;b++){
      G[a][b]=G[a][b]+conj(rr[a])*rr[b];
    }
   }
 }
 // Metric exactly included; imaginary diagonal is identically zero.
 JC H[4][4];
 for(int a=0;a<4;a++)for(int b=a;b<4;b++){
  JC Kab;for(int k=0;k<4;k++)Kab=Kab+conj(JC{J(Tr[k][a]),J(Ti[k][a])})*JC{J(Tr[k][b]),J(Ti[k][b])};
  H[a][b]=G[a][b]-JC{Kab.re*lam,Kab.im*lam};
  if(a==b)H[a][b].im=J(0);
  H[b][a]=conj(H[a][b]);emit(a,b,H[a][b]);
 }
 JC det;array<int,4> p={0,1,2,3};do{
  JC term{J(1),J(0)};int n=0;
  for(int i=0;i<4;i++){term=term*H[i][p[i]];for(int j=i+1;j<4;j++)n+=(p[i]>p[j]);}
  det=det+(n%2?-term:term);
 }while(next_permutation(p.begin(),p.end()));
 emit(4,4,det);
 cerr<<"maximum integral jet tail "<<setprecision(12)<<maxTail<<"\n";
}
int main(int argc,char**argv){
 static_assert(numeric_limits<L>::is_iec559&&numeric_limits<L>::digits>=64);assert(fegetround()==FE_TONEAREST);
 setup();load();
 array<J,5> q;for(int j=0;j<5;j++)q[j]=J::var(readI(cin),j);load_extra();lam=readI(cin);evaluate(q);
}
