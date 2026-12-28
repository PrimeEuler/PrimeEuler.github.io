// Validated polynomial chart cover: exact integer root tables, dyadic shifts,
// floating approximations with certified propagated uniform residual bounds.
// Run with g++ -O3 -std=c++17 -fopenmp -ffp-contract=off -fno-fast-math.
#include <array>
#include <vector>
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
#include <map>
#include <string>
#include <omp.h>
static constexpr double eps=0x1p-40;
static constexpr int N=825,K=32,MAXD=64;
static inline double up(double x){return std::nextafter(x,std::numeric_limits<double>::infinity());}
using E=std::array<int,4>;
struct Node{
 std::vector<double> p;
 std::array<double,K> err,l1,tail2,tail4;
 std::array<double,4> c,w;
 int depth;
 Node():p(N*K){}
};
static std::array<E,N> exps;
static std::map<E,int> idx;
static std::array<int,N> deg;
static std::array<std::array<std::vector<std::pair<int,double>>,N>,4> mapping[2];
static std::vector<int> low2,low4;
static int constant_idx,linear_idx[4];
static int choose(int n,int k){int c=1;for(int i=1;i<=k;i++)c=c*(n-i+1)/i;return c;}
static void norms(Node&b){
 b.l1.fill(0);b.tail2.fill(0);b.tail4.fill(0);
 for(int i=0;i<N;i++)for(int j=0;j<K;j++){
  double a=fabs(b.p[i*K+j]);b.l1[j]+=a;if(deg[i]>2)b.tail2[j]+=a;if(deg[i]>4)b.tail4[j]+=a;
 }
 for(int j=0;j<K;j++){
  b.l1[j]=up(b.l1[j]+eps*(1+b.l1[j]));
  b.tail2[j]=up(b.tail2[j]+eps*(1+b.tail2[j]));
  b.tail4[j]=up(b.tail4[j]+eps*(1+b.tail4[j]));
 }
}
static void make_maps(){
 constant_idx=idx.at({0,0,0,0});
 for(int j=0;j<4;j++){E v{};v[j]=1;linear_idx[j]=idx.at(v);}
 for(int i=0;i<N;i++){
  auto e=exps[i];deg[i]=e[0]+e[1]+e[2]+e[3];
  if(deg[i]<=2)low2.push_back(i);if(deg[i]<=4)low4.push_back(i);
  for(int j=0;j<4;j++)for(int k=e[j];k<= (j==3?4:8-e[(j+1)%3]-e[(j+2)%3]);k++){
   E f=e;f[j]=k;auto it=idx.find(f);if(it==idx.end())continue;
   double a=std::ldexp((double)choose(k,e[j]),-k); // exact dyadic weight
   mapping[0][j][i].push_back({it->second,((k-e[j])%2)?-a:a});
   mapping[1][j][i].push_back({it->second,a});
  }
 }
}
static Node child(const Node&b,int j,int sign){
 Node a;a.c=b.c;a.w=b.w;a.depth=b.depth+1;
 a.w[j]*=.5;a.c[j]+=(sign?1:-1)*a.w[j];
 const auto &mp=mapping[sign][j];
 for(int i=0;i<N;i++){
  double* q=&a.p[i*K];
  for(auto [k,w]:mp[i]){
   const double* p=&b.p[k*K];
   for(int l=0;l<K;l++)q[l]+=w*p[l];
  }
 }
 // Every original monomial contributes absolute weights summing to one
 // under binomial substitution. At most nine terms per coefficient.
 // Accumulated coefficient RN error in sup norm <= gamma_20 * parent l1.
 // Old uniform approximation errors restrict unchanged to child.
 for(int k=0;k<K;k++)a.err[k]=up(b.err[k]+eps*(1+b.err[k]+b.l1[k]));
 norms(a);return a;
}
static bool inverse(const Node&b,double P[4][8]){
 const double*M=&b.p[constant_idx*K];double G[4][8]={};
 for(int i=0;i<4;i++){G[i][4+i]=1;for(int j=0;j<4;j++)for(int k=0;k<8;k++)G[i][j]+=M[k*4+i]*M[k*4+j];}
 for(int i=0;i<4;i++){
  int p=i;for(int j=i+1;j<4;j++)if(fabs(G[j][i])>fabs(G[p][i]))p=j;
  if(!std::isfinite(G[p][i])||fabs(G[p][i])<1e-25)return false;
  for(int j=0;j<8;j++)std::swap(G[i][j],G[p][j]);
  double h=G[i][i];for(int j=0;j<8;j++)G[i][j]/=h;
  for(int k=0;k<4;k++)if(k!=i){double a=G[k][i];for(int j=0;j<8;j++)G[k][j]-=a*G[i][j];}
 }
 for(int i=0;i<4;i++)for(int k=0;k<8;k++){P[i][k]=0;for(int j=0;j<4;j++)P[i][k]+=G[i][4+j]*M[k*4+j];if(!std::isfinite(P[i][k]))return false;}
 return true;
}
static double testerr(const Node&b,const double P[4][8],int order){
 double maxrow=0;
 const auto&ind=order==2?low2:low4;
 for(int i=0;i<4;i++){
  double row=0;
  for(int j=0;j<4;j++){
   double r=0,mag=1;
   for(int k=0;k<8;k++){
    int l=k*4+j;double pk=fabs(P[i][k]);
    r+=pk*(b.err[l]+(order==2?b.tail2[l]:order==4?b.tail4[l]:0));
    mag+=pk*(b.l1[l]+b.err[l]);
   }
   auto dot=[&](int d){
     double v=(d==constant_idx&&i==j)?-1.:0.;
     for(int k=0;k<8;k++)v+=P[i][k]*b.p[d*K+k*4+j];
     return fabs(v);
   };
   if(order==12)for(int d=0;d<N;d++)r+=dot(d);
   else for(int d:ind)r+=dot(d);
   // Up to N terms, dot of 8. eps comfortably exceeds RN gamma_(2N+64)
   // for positive accumulation; cancellation error included via total mag.
   row+=up(r+eps*(1+r+mag));
  }
  maxrow=std::max(maxrow,up(row+eps*(1+row)));
 }
 return maxrow;
}
static bool rankbox(const Node&b,double&lower,std::array<double,4>&score){
 double P[4][8];score.fill(0);if(!inverse(b,P))return false;
 for(int i=0;i<4;i++)for(int j=0;j<4;j++)for(int h=0;h<4;h++){
   double v=0;for(int k=0;k<8;k++)v+=P[i][k]*b.p[linear_idx[h]*K+k*4+j];score[h]+=fabs(v);
 }
 double err=testerr(b,P,2);
 if(err>=.95 && err<8)err=testerr(b,P,4);
 if(err>=.95 && err<2.5)err=testerr(b,P,12);
 if(!(err<.95)||!std::isfinite(err))return false;
 double pn=0;for(int i=0;i<4;i++){double r=0;for(int k=0;k<8;k++)r+=fabs(P[i][k]);pn=std::max(pn,up(r+eps*(1+r)));}
 double D=1;for(int j=0;j<3;j++){double e=fabs(b.c[j])+b.w[j];D+=e*e;}
 D=up(D+eps*(1+D));double den=up(128*pn*D*D*D*D*(1+eps));
 lower=std::nextafter((1-err)/den*(1-eps),0.0);
 return lower>0;
}
static int splitdim(const Node&b,const std::array<double,4>&score){
 double maxw=*std::max_element(b.w.begin(),b.w.end());int best=std::max_element(b.w.begin(),b.w.end())-b.w.begin();double s=-1;
 for(int j=0;j<4;j++)if(b.w[j]>=maxw/4 && score[j]>s){best=j;s=score[j];}
 if(s<=0)best=std::max_element(b.w.begin(),b.w.end())-b.w.begin();return best;
}
struct Res{uint64_t tested=0,passed=0;std::array<uint64_t,MAXD+1> done{},open{};double lower=1e100;};
static void explore(const Node&b,Res&r,uint64_t cap,int md){
 if(r.tested>=cap){r.open[b.depth]++;return;}r.tested++;
 double lower;std::array<double,4> score;
 if(rankbox(b,lower,score)){r.passed++;r.done[b.depth]++;r.lower=std::min(r.lower,lower);return;}
 if(b.depth==md){r.open[b.depth]++;return;}
 int j=splitdim(b,score);for(int sign=0;sign<2;sign++)explore(child(b,j,sign),r,cap,md);
}
static void tasks(const Node&b,int d,std::vector<Node>&v){if(b.depth==d){v.push_back(b);return;}for(int s=0;s<2;s++)tasks(child(b,b.depth%4,s),d,v);}
int main(int argc,char**argv){
 static_assert(std::numeric_limits<double>::is_iec559);assert(std::fegetround()==FE_TONEAREST);
 uint64_t cap=argc>1?std::strtoull(argv[1],nullptr,10):500;
 int start=argc>2?atoi(argv[2]):6,md=argc>3?atoi(argv[3]):54;
 assert(start>=0&&start<=10&&md>=start&&md<=MAXD);
 std::ifstream f("cone2919_chart_coeffs.txt");int nn,kk;f>>nn>>kk;assert(nn==N&&kk==K);
 Node root[2];
 for(int i=0;i<N;i++){for(int j=0;j<4;j++)f>>exps[i][j];idx[exps[i]]=i;for(int h=0;h<2;h++)for(int k=0;k<K;k++){long long a;f>>a;assert(f&&abs(a)<(1LL<<53));root[h].p[i*K+k]=(double)a;}}
 make_maps();std::vector<Node> v;
 for(int h=0;h<2;h++){root[h].depth=0;root[h].c={0,0,0,0};root[h].w={1,1,1,1};root[h].err.fill(0);norms(root[h]);tasks(root[h],start,v);}
 std::vector<Res> res(v.size());int count=0;
 #pragma omp parallel for schedule(dynamic)
 for(int i=0;i<(int)v.size();i++){
   explore(v[i],res[i],cap,md);
   #pragma omp critical
   {count++;if(count%16==0)std::cerr<<"tasks "<<count<<"/"<<v.size()<<" task tests "<<res[i].tested<<" task pass "<<res[i].passed<<"\n";}
 }
 Res all;
 for(const auto&r:res){all.tested+=r.tested;all.passed+=r.passed;all.lower=std::min(all.lower,r.lower);for(int d=0;d<=md;d++){all.done[d]+=r.done[d];all.open[d]+=r.open[d];}}
 long double cv=0,ov=0;
 for(int d=0;d<=md;d++){cv+=std::ldexp((long double)all.done[d],-d-1);ov+=std::ldexp((long double)all.open[d],-d-1);}
 std::cout<<std::setprecision(17)<<"tasks "<<v.size()<<" cap "<<cap<<" maxdepth "<<md<<" tests "<<all.tested<<" passed "<<all.passed<<"\n";
 std::cout<<"covered fraction "<<cv<<" unresolved fraction "<<ov<<" certified sigma lower (covered only) "<<all.lower<<"\n";
 for(int d=0;d<=md;d++)if(all.done[d]||all.open[d])std::cout<<"depth "<<d<<" pass "<<all.done[d]<<" open "<<all.open[d]<<"\n";
 std::cout<<"FULL "<<(ov==0?"YES":"NO")<<"\n";
}
