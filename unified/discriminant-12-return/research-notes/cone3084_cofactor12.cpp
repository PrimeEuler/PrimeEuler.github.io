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
constexpr int V=4, DEG=12, N=1820;
constexpr L scale=0x1p-7L;
using Multi=array<int,V>; vector<Multi> multi; vector<pair<int,int>> muls[N]; int deg[N];
L nadd(L a,L b){assert(a>=0&&b>=0);return a==0?b:b==0?a:up(a+b);}
L nmul(L a,L b){assert(a>=0&&b>=0);return a==0||b==0?0:up(a*b);}
struct J{
 array<I,N> a{};L tail=0;J()=default;J(int v){a[0]=I(v);}J(I v){a[0]=v;}
 static J var(I v,int j){J z(v);if(j<V)z.a[j+1]=I(scale,scale);return z;}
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
 int lookup[65536];fill(lookup,lookup+65536,-1);
 auto code=[](Multi m){return m[0]+(m[1]<<4)+(m[2]<<8)+(m[3]<<12);};
 for(int i=0;i<N;i++)lookup[code(multi[i])]=i;
 for(int i=0;i<N;i++)for(int j=0;j<N;j++){
  if(deg[i]+deg[j]>DEG)continue;
  Multi m{};for(int k=0;k<V;k++)m[k]=multi[i][k]+multi[j][k];
  int k=lookup[code(m)];assert(k>=0);muls[k].push_back({i,j});
 }
}
struct JC{J re,im;};
JC operator+(JC a,const JC&b){return {a.re+b.re,a.im+b.im};}
JC operator-(JC a){return {-a.re,-a.im};}
JC operator-(JC a,const JC&b){return a+-b;}
JC operator*(const JC&a,const JC&b){return {a.re*b.re-a.im*b.im,a.re*b.im+a.im*b.re};}
JC conj(JC a){return {a.re,-a.im};}
void emit(int i,int j,const JC&z){
 for(int k=0;k<N;k++)cout<<i<<" "<<j<<" "<<k<<" "<<hexfloat<<z.re.a[k].a<<" "<<z.re.a[k].b<<" "<<z.im.a[k].a<<" "<<z.im.a[k].b<<"\n";
 cout<<i<<" "<<j<<" "<<-1<<" "<<hexfloat<<z.re.tail<<" "<<z.im.tail<<"\n";
}

int main(){
 static_assert(numeric_limits<L>::is_iec559&&numeric_limits<L>::digits>=64);
 assert(fegetround()==FE_TONEAREST);setup();
 JC H[4][4];int i,j,k;string a,b,c,d;
 bool seen[4][4][495]={};
 while(cin>>i>>j>>k){
  if(k<0){cin>>a>>b;continue;}
  cin>>a>>b>>c>>d;
  if(i==4&&j==4)continue;
  assert(i>=0&&i<4&&i<=j&&j<4&&k>=0&&k<495&&!seen[i][j][k]);seen[i][j][k]=true;
  H[i][j].re.a[k]=I(strtold(a.c_str(),nullptr),strtold(b.c_str(),nullptr));
  H[i][j].im.a[k]=I(strtold(c.c_str(),nullptr),strtold(d.c_str(),nullptr));
 }
 for(int i=0;i<4;i++)for(int j=i;j<4;j++){
  for(int k=0;k<495;k++)assert(seen[i][j][k]); H[j][i]=conj(H[i][j]);
 }
 // Cofactors of the retained polynomial matrix, not of the full analytic H.
 for(int i=0;i<4;i++)for(int j=i;j<4;j++){
  array<int,3> rows{},cols{};int r=0,c=0;
  for(int k=0;k<4;k++){if(k!=i)rows[r++]=k;if(k!=j)cols[c++]=k;}
  array<int,3> p={0,1,2};JC det;
  do{JC term{J(1),J(0)};int n=i+j;
    for(int a=0;a<3;a++){term=term*H[rows[a]][cols[p[a]]];for(int b=a+1;b<3;b++)n+=(p[a]>p[b]);}
    det=det+(n%2?-term:term);
  }while(next_permutation(p.begin(),p.end()));
  emit(i,j,det);
 }
}
