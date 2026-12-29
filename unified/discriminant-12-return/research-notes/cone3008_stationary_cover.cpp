// Validated polynomial range cover; no fast-math; binary64 outward nextafter.
// Boundary and interior covers distinct: normal derivative only excludes interior minima.
#include <algorithm>
#include <array>
#include <cassert>
#include <cmath>
#include <fstream>
#include <iostream>
#include <iomanip>
#include <vector>
#include <map>
#include <string>
#include <cstdlib>
#include <omp.h>
using namespace std;
double up(double x){return nextafter(x,INFINITY);}
double dn(double x){return nextafter(x,-INFINITY);}
struct I{double a=0,b=0;};
I add(I a,I b){if(!a.a&&!a.b)return b;if(!b.a&&!b.b)return a;return {dn(a.a+b.a),up(a.b+b.b)};}
I scale(I a,double s){if(!s||(!a.a&&!a.b))return {};if(s==1)return a;if(s==-1)return {-a.b,-a.a};return s>0?I{dn(a.a*s),up(a.b*s)}:I{dn(a.b*s),up(a.a*s)};}
double ab(I a){return max(abs(a.a),abs(a.b));}
using E=array<int,4>;using V=array<I,5>;
vector<E> es;map<E,int> idx;int D,n;array<double,5> tail;
vector<vector<pair<int,double>>> shift[4][2];int linear[4];
struct Box{array<double,4> c={0,0,0,0},w={1,1,1,1};vector<V> p;int depth=0;};
double rho(const Box&b){double r=0;for(int j=0;j<4;j++)r=max(r,abs(b.c[j])+b.w[j]);assert(r<=1);return r;}
Box child(const Box&b,int j,int side){
 Box a=b;a.w[j]*=.5;a.c[j]+=(side?1:-1)*a.w[j];a.depth++;assert(a.c[j]-b.c[j]==(side?1:-1)*a.w[j]);assert(a.w[j]>=ldexp(1.,-50));a.p.assign(n,{});
 for(int k=0;k<n;k++) for(auto [l,s]:shift[j][side][k])
 for(int i=0;i<5;i++)a.p[l][i]=add(a.p[l][i],scale(b.p[k][i],s));
 return a;
}
int choose(const Box&b,bool face,int &dim){
 static const double low[]={-.625,-.9375,-.625,-1},hi[]={.5,.125,.5,0};
 for(int j=0;j<4;j++)if(b.c[j]+b.w[j]<low[j]||b.c[j]-b.w[j]>hi[j])return 0;
 double r=rho(b);if(r<=1./256)return 1;
 double q=1;for(int k=0;k<D;k++)q=up(q*r);
 double best=-1;int chosen=0;
 for(int i=0;i<(face?4:5);i++){
   double radius=up(tail[i]*q); if(i==0)radius=up(radius*r);
   for(int k=1;k<n;k++){double z=ab(b.p[k][i]);if(z)radius=up(radius+z);}
   I v=b.p[0][i];
   if(v.a>radius)return i==0?2:3;
   if(i&&v.b<-radius)return 3;
   double score=(i?max(v.a,-v.b):v.a)/max(radius,1e-300);
   if(score>best){best=score;chosen=i;}
 }
 double wmax=*max_element(b.w.begin(),b.w.end());dim=int(max_element(b.w.begin(),b.w.end())-b.w.begin());
 double mx=-1;for(int j=0;j<4;j++)if(b.w[j]>=wmax/16&&b.w[j]>0){
 double z=ab(b.p[linear[j]][chosen]);if(z>mx){mx=z;dim=j;}}
 return -1;
}
struct Stats{long long test=0;array<long long,4> pass{};map<int,long long> depths,opens;vector<array<double,8>> frontier;};
void save(Stats&s,const Box&b){s.opens[b.depth]++;array<double,8>a;for(int j=0;j<4;j++){a[j]=b.c[j];a[j+4]=b.w[j];}s.frontier.push_back(a);}
void run(Box b,bool face,long long cap,int md,Stats&s){
 vector<Box> todo;todo.push_back(move(b));
 while(!todo.empty()){
 Box cur=move(todo.back());todo.pop_back();
 if(s.test>=cap){save(s,cur);continue;}
 s.test++;int dim=0,v=choose(cur,face,dim);
 if(v>=0){s.pass[v]++;s.depths[cur.depth]++;continue;}
 if(cur.depth>=md){save(s,cur);continue;}
 todo.push_back(child(cur,dim,1));todo.push_back(child(cur,dim,0));
 }
}
int main(int argc,char**argv){
 assert(argc>=5);ifstream f(argv[1]);bool face=atoi(argv[2]);long long cap=atoll(argv[3]);int md=atoi(argv[4]);int seed=argc>5?atoi(argv[5]):6;
 f>>D>>n;for(double&x:tail){string s;f>>s;x=strtod(s.c_str(),nullptr);assert(x>=0&&isfinite(x));}
 Box root;root.p.resize(n);es.resize(n);for(int k=0;k<n;k++){for(int&j:es[k])f>>j;idx[es[k]]=k;for(auto&v:root.p[k]){string a,b;f>>a>>b;v={strtod(a.c_str(),nullptr),strtod(b.c_str(),nullptr)};assert(v.a<=v.b&&isfinite(v.a)&&isfinite(v.b));}}assert(f&&idx[E{}]==0);
 for(int j=0;j<4;j++){E e{};e[j]=1;linear[j]=idx.at(e);
 for(int s=0;s<2;s++){shift[j][s].resize(n);for(int k=0;k<n;k++){int m=es[k][j],bin=1;for(int l=0;l<=m;l++){E e=es[k];e[j]=l;double z=ldexp(double(bin),-m);if(!s&&(m-l)%2)z=-z;shift[j][s][k].push_back({idx.at(e),z});bin=bin*(m-l)/(l+1);}}}}
 if(face){root.w[3]=0;for(int k=0;k<n;k++)if(es[k][3])root.p[k]={};}
 else{root=child(root,3,0);root.depth=0;}
 vector<Box> tasks;tasks.push_back(move(root));
 for(int k=0;k<seed;k++){vector<Box> t;for(auto&b:tasks){int j=int(max_element(b.w.begin(),b.w.end())-b.w.begin());t.push_back(child(b,j,0));t.push_back(child(b,j,1));}tasks=move(t);}
 vector<Stats> ss(tasks.size());
 #pragma omp parallel for schedule(dynamic,1)
 for(size_t k=0;k<tasks.size();k++){run(move(tasks[k]),face,cap,md,ss[k]);}
 Stats total;for(auto&s:ss){total.test+=s.test;for(int i=0;i<4;i++)total.pass[i]+=s.pass[i];for(auto [d,z]:s.depths)total.depths[d]+=z;for(auto [d,z]:s.opens)total.opens[d]+=z;}
 cout<<"face "<<face<<" degree "<<D<<" tasks "<<tasks.size()<<" tests "<<total.test<<" cap "<<cap<<" maxdepth "<<md<<"\n";
 cout<<"outside local positive stationary-excluded ";for(int i=0;i<4;i++)cout<<total.pass[i]<<" ";cout<<"\n";
 map<int,long long> all=total.depths;for(auto [d,z]:total.opens)all[d]+=0;for(auto [d,z]:all)cout<<"depth "<<d<<" pass "<<total.depths[d]<<" open "<<total.opens[d]<<"\n";
 cout<<"FULL "<<(all_of(total.opens.begin(),total.opens.end(),[](auto x){return x.second==0;})?"YES":"NO")<<"\n";
 for(auto&s:ss)for(auto&b:s.frontier){cout<<"box";for(double x:b)cout<<" "<<hexfloat<<x;cout<<defaultfloat<<"\n";}
}
