"""Generate sparse order-ladder evaluator from audited G3028.
The numerical Taylor algebra is unchanged; only sparse monomial scheduling,
tail choice, bound tests and traversal are added."""
from pathlib import Path
s=Path('cone3028_taylor_cover.cpp').read_text()
s=s.replace('#include <omp.h>','#include <omp.h>\n#include <queue>\n#include <map>\n#include <sstream>')
a=s.index('vector<Term> terms;');b=s.index('struct Box',a)
s=s[:a]+'''vector<Term> sets[7];array<int,3> mx[7];double tail[7];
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
 ifstream g("cone3098_order_tail_results.txt");assert(g);long long v;double tmp;int n,cnt;
 for(int k=0;k<7;k++){g>>n>>v>>tmp>>cnt;assert(g&&n==k&&v>=0);tail[k]=up(ldexp((double)v,-60));}
}
''' +s[b:]
s=s.replace('void evaluate(const Box&b){','void evaluate(const Box&b,int order=6){\n const auto&terms=sets[order];')
s=s.replace('for(int j=2;j<9;j++)pw[i][j]=pw[i][j-1]*k[i];','for(int j=2;j<=mx[order][i];j++)pw[i][j]=pw[i][j-1]*k[i];')
s=s.replace('for(int i=0;i<=8;i++)for(int j=0;j<=8-i;j++){mon[i][j][0]=pw[0][i]*pw[1][j];if(i+j<8)mon[i][j][1]=mon[i][j][0]*pw[2][1];}','bool mr[9][9][2]{};')
s=s.replace('if(!ready[t.x][t.y][t.z][t.e]){','if(!mr[t.x][t.y][t.z]){mon[t.x][t.y][t.z]=pw[0][t.x]*pw[1][t.y];if(t.z)mon[t.x][t.y][t.z]=mon[t.x][t.y][t.z]*pw[2][1];mr[t.x][t.y][t.z]=true;}\n   if(!ready[t.x][t.y][t.z][t.e]){')
s=s.replace('double lower(const Box&b,array<double,4>&score,double &err){\n evaluate(b);','double lower(const Box&b,array<double,4>&score,double &err,int order=6){\n evaluate(b,order);')
s=s.replace('*(1-eps)-1.2e-9,-INFINITY)','*(1-eps)-up(1.2e-9+tail[order]),-INFINITY)')
# Replace driver after tasks with a matched, hash-pinned frontier input and per-root accounting.
s=s[:s.index('int main(int argc,char**argv)')]+r'''
vector<Box> readboxes(string fn){vector<Box> v;ifstream f(fn);assert(f);Box b;string z;while(f>>b.chart>>b.depth){for(double&x:b.c){f>>z;x=stod(z);}for(double&x:b.w){f>>z;x=stod(z);}assert(f);v.push_back(b);}return v;}
struct Rec{Box b;char kind;double low;};
struct Result{uint64_t tested=0,pass=0,open=0,hold=0;array<uint64_t,7> tried{},hits{};double lo=INFINITY;vector<Rec> records;};
double ladder(const Box&b,int mode,array<double,4>&s,double &e,Result&r){
 double l=0;
 vector<int> orders= mode==0?vector<int>{6}:mode==1?vector<int>{2}:mode==2?vector<int>{3}:mode==3?vector<int>{2,3,6}:mode==4?vector<int>{1,2,3,6}:vector<int>{0,1,2,3,6};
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
int main(int argc,char**argv){
 static_assert(numeric_limits<double>::is_iec559);assert(fegetround()==FE_TONEAREST);
 int k=5;for(int i=0;i<4;i++)for(int j=i;j<4;j++)ix[i][j]=ix[j][i]=k++;
 load();assert(argc>=5);
 int mode=atoi(argv[1]),cap=atoi(argv[2]),md=atoi(argv[3]);assert(md<=60);
 vector<Box> v=readboxes(argv[4]);vector<Result> r(v.size());double start=omp_get_wtime();
 #pragma omp parallel for schedule(dynamic)
 for(int i=0;i<(int)v.size();i++)runroot(v[i],r[i],cap,md,mode);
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
 cout<<setprecision(17)<<"mode "<<mode<<" roots "<<v.size()<<" tests "<<tested<<" pass "<<pass<<" open "<<open<<" local "<<hold<<" min "<<low<<" volume P "<<p<<" O "<<o<<" L "<<h<<" seconds "<<omp_get_wtime()-start<<"\n";
 for(int j=0;j<=6;j++)cout<<"order "<<j<<" calls "<<tried[j]<<" hits "<<hits[j]<<"\n";
}
'''
Path('cone3099_sparse_cover.cpp').write_text(s)
