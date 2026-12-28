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
#include <sstream>
#include <omp.h>
static constexpr double eps=0x1p-40;
static constexpr int N=825,K=32,MAXD=64;
static inline double up(double x){return std::nextafter(x,std::numeric_limits<double>::infinity());}
using E=std::array<int,4>;
struct Node{
 std::vector<double> p;
 std::array<double,K> err,l1,tail2,tail4;
 std::array<double,4> c,w;
 int depth,chart;int cutoff=12;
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
 for(int i=0;i<N;i++)if(deg[i]<=b.cutoff)for(int j=0;j<K;j++){
  double a=fabs(b.p[i*K+j]);b.l1[j]+=a;if(deg[i]>2)b.tail2[j]+=a;if(deg[i]>4)b.tail4[j]+=a;
 }
 for(int j=0;j<K;j++){
  b.l1[j]=up(b.l1[j]+eps*(1+b.l1[j]));
  b.tail2[j]=up(b.tail2[j]+eps*(1+b.tail2[j]));
  b.tail4[j]=up(b.tail4[j]+eps*(1+b.tail4[j]));
 }
 // Transfer full discarded Taylor tail to uniform error before dropping.
 int cut=b.cutoff;
 if(cut>4 && *std::max_element(b.tail4.begin(),b.tail4.end())<1e-6)cut=4;
 if(cut>2 && *std::max_element(b.tail2.begin(),b.tail2.end())<1e-8)cut=2;
 if(cut<b.cutoff){
  const auto &tail=cut==2?b.tail2:b.tail4;
  for(int j=0;j<K;j++)b.err[j]=up(b.err[j]+tail[j]+eps*(1+b.err[j]+tail[j]));
  b.cutoff=cut;norms(b);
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
 Node a;a.c=b.c;a.w=b.w;a.depth=b.depth+1;a.chart=b.chart;a.cutoff=b.cutoff;
 a.w[j]*=.5;a.c[j]+=(sign?1:-1)*a.w[j];
 const auto &mp=mapping[sign][j];
 for(int i=0;i<N;i++)if(deg[i]<=b.cutoff){
  double* q=&a.p[i*K];
  for(auto [k,w]:mp[i])if(deg[k]<=b.cutoff){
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
// Modified Gram-Schmidt with reorthogonalization. Q and T are only proposed
// real floating coefficients; no numerical orthogonality assertion used.
static bool qr(const Node&b,double Q[8][4],double T[4][4]){
 const double *M=&b.p[constant_idx*K];
 for(int j=0;j<4;j++){
  for(int k=0;k<8;k++)Q[k][j]=M[k*4+j];
  for(int k=0;k<4;k++)T[k][j]=(k==j?1.:0.);
  for(int pass=0;pass<2;pass++)for(int i=0;i<j;i++){
   double p=0;for(int k=0;k<8;k++)p+=Q[k][i]*Q[k][j];
   for(int k=0;k<8;k++)Q[k][j]-=p*Q[k][i];
   for(int k=0;k<4;k++)T[k][j]-=p*T[k][i];
  }
  double norm=0;for(int k=0;k<8;k++)norm+=Q[k][j]*Q[k][j];norm=sqrt(norm);
  if(!(norm>1e-15)||!std::isfinite(norm))return false;
  for(int k=0;k<8;k++)Q[k][j]/=norm;for(int k=0;k<4;k++)T[k][j]/=norm;
 }
 return true;
}
struct Weights{double w[4][4][K],absw[4][4][K];};
static void weights(const double Q[8][4],const double T[4][4],Weights& W){
 for(int i=0;i<4;i++)for(int j=i;j<4;j++)for(int k=0;k<8;k++)for(int l=0;l<4;l++){
  double a=Q[k][i]*T[l][j],b=Q[k][j]*T[l][i];
  W.w[i][j][k*4+l]=(a+b)*.5;
  W.absw[i][j][k*4+l]=up((fabs(a)+fabs(b))*.5*(1+eps)+eps);
 }
}
static double testerr(const Node&b,const Weights&W,int order){
 double E[4][4]{};
 const auto&ind=order==2?low2:low4;
 for(int i=0;i<4;i++)for(int j=i;j<4;j++){
   double r=0,mag=1;
   for(int l=0;l<K;l++){
    double pk=W.absw[i][j][l];
    r+=pk*(b.err[l]+(order==2?b.tail2[l]:order==4?b.tail4[l]:0));
    mag+=pk*(b.l1[l]+b.err[l]);
   }
   auto dot=[&](int d){
     double v=(d==constant_idx&&i==j)?-1.:0.;
     for(int l=0;l<K;l++)v+=W.w[i][j][l]*b.p[d*K+l];
     return fabs(v);
   };
   if(order==12){for(int d=0;d<N;d++)if(deg[d]<=b.cutoff)r+=dot(d);}
   else for(int d:ind)if(deg[d]<=b.cutoff)r+=dot(d);
   // All rounding includes weight construction and sum of 825 dots.
   E[j][i]=E[i][j]=up(r+eps*(1+r+mag));
 }
 // E entrywise bounds error of symmetric part of Q^T P_chart T-I.
 // Use certified positive scaling of rows; power iteration only proposes v.
 double v[4]={1,1,1,1},best=1e100;
 for(int it=0;it<5;it++){
   double z[4]={},err=0;
   for(int i=0;i<4;i++){
    for(int j=0;j<4;j++)z[i]+=E[i][j]*v[j];
    err=std::max(err,up((z[i]+eps*(1+z[i]))/v[i]*(1+eps)));
   }
   best=std::min(best,err);double mx=*std::max_element(z,z+4);
   if(!(mx>0)||!std::isfinite(mx))break;
   for(int i=0;i<4;i++)v[i]=std::max(.0001,z[i]/mx);
 }
 return best;
}
static bool rankbox(const Node&b,double&lower,std::array<double,4>&score){
 double Q[8][4],T[4][4];score.fill(0);if(!qr(b,Q,T))return false;
 Weights W;weights(Q,T,W);
 for(int i=0;i<4;i++)for(int j=i;j<4;j++)for(int h=0;h<4;h++){
   double v=0;for(int l=0;l<K;l++)v+=W.w[i][j][l]*b.p[linear_idx[h]*K+l];score[h]+=fabs(v);
 }
 double err=testerr(b,W,2);
 if(err>=.95 && err<8)err=testerr(b,W,4);
 if(err>=.95 && err<2.5)err=testerr(b,W,12);
 if(!(err<.95)||!std::isfinite(err))return false;
 // For x=T y, (1-err)||y||² <= y^T Q^T P_chart T y.
 // T invertible follows from this strict positivity; Frobenius norms bound gains.
 double qn=0,tn=0;for(int i=0;i<8;i++)for(int j=0;j<4;j++)qn+=Q[i][j]*Q[i][j];
 for(int i=0;i<4;i++)for(int j=0;j<4;j++)tn+=T[i][j]*T[i][j];
 qn=up(sqrt(qn+eps*(1+qn))*(1+eps));tn=up(sqrt(tn+eps*(1+tn))*(1+eps));
 double D=1;for(int j=0;j<3;j++){double e=fabs(b.c[j])+b.w[j];D+=e*e;}
 D=up(D+eps*(1+D));double den=up(64*qn*tn*D*D*D*D*(1+eps));
 lower=std::nextafter((1-err)/den*(1-eps),0.0);
 return lower>0;
}
static int splitdim(const Node&b,const std::array<double,4>&score){
 double maxw=*std::max_element(b.w.begin(),b.w.end());int best=std::max_element(b.w.begin(),b.w.end())-b.w.begin();double s=-1;
 for(int j=0;j<4;j++)if(b.w[j]>=maxw/4 && score[j]>s){best=j;s=score[j];}
 if(s<=0)best=std::max_element(b.w.begin(),b.w.end())-b.w.begin();return best;
}
struct Frontier{std::array<double,4> c,w;int depth;};
struct Res{std::vector<Frontier> frontier;uint64_t tested=0,passed=0;std::array<uint64_t,MAXD+1> done{},open{};double lower=1e100;};
static void explore(const Node&b,Res&r,uint64_t cap,int md){
 if(r.tested>=cap){r.open[b.depth]++;r.frontier.push_back({b.c,b.w,b.depth});return;}r.tested++;
 double lower;std::array<double,4> score;
 if(rankbox(b,lower,score)){r.passed++;r.done[b.depth]++;r.lower=std::min(r.lower,lower);return;}
 if(b.depth==md){r.open[b.depth]++;r.frontier.push_back({b.c,b.w,b.depth});return;}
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
 for(int h=0;h<2;h++){root[h].depth=0;root[h].chart=2*h;root[h].c={0,0,0,0};root[h].w={1,1,1,1};root[h].err.fill(0);norms(root[h]);}
 if(argc<5){std::cerr<<"need input frontier file\n";return 1;}
 std::ifstream in(argv[4]);assert(in);std::string line;
 int chart=-1;uint64_t boxes=0;long double inputvol=0;
 while(std::getline(in,line)){
   std::istringstream ss(line);std::string key;ss>>key;
   if(key=="unresolved"){std::string tmp;int id;ss>>tmp>>id>>tmp>>chart;assert(chart==0||chart==2);}
   else if(key=="box"){
    int depth;std::array<double,4> c,w;ss>>depth;
    for(int i=0;i<8;i++){std::string tok;ss>>tok;assert(ss);(i<4?c[i]:w[i-4])=std::strtod(tok.c_str(),nullptr);}
    assert(chart==0||chart==2);Node b=root[chart==0?0:1];
    for(int j=0;j<4;j++){while(b.w[j]>w[j])b=child(b,j,c[j]>b.c[j]?1:0);assert(b.c[j]==c[j]&&b.w[j]==w[j]);}
    assert(b.depth==depth);boxes++;inputvol+=std::ldexp((long double)1,-depth-1);
    // Repartition each frontier into start extra levels along longest dimension.
    std::vector<Node> work;work.push_back(std::move(b));
    for(int l=0;l<start;l++){std::vector<Node> next;for(auto& a:work){
      int j=std::max_element(a.w.begin(),a.w.end())-a.w.begin();
      next.push_back(child(a,j,0));next.push_back(child(a,j,1));
    }work=std::move(next);}
    for(auto&a:work)v.push_back(std::move(a));
   }
 }
 std::cout<<std::setprecision(17)<<"resuming boxes "<<boxes<<" input fraction "<<inputvol<<"\n";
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
 for(int i=0;i<(int)res.size();i++)if(!res[i].frontier.empty()){
   std::cout<<"unresolved task "<<i<<" chart "<<v[i].chart<<" tested "<<res[i].tested<<" frontier "<<res[i].frontier.size()<<"\n";
   for(const auto &b:res[i].frontier){
    std::cout<<"box "<<b.depth;for(double c:b.c)std::cout<<" "<<std::hexfloat<<c;for(double w:b.w)std::cout<<" "<<std::hexfloat<<w;std::cout<<std::defaultfloat<<"\n";
   }
 }
}
