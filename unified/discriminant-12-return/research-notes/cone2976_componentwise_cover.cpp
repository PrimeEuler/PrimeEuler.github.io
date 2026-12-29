// Global direct weighted cover, componentwise majorant inverse plus prior symmetric QR.
// Guarded polynomial restriction, QR proposal and specupper inherited from audited G2939.
#define main old_main
#include "cone2939_target_spectral.cpp"
#undef main
#include <sstream>
static uint64_t componentpass=0; // accumulated via atomic only, reproducible total
// Entrywise bounds of H=I-Q^T P T. Dot construction and accumulated coefficient
// guard same termwise absolute weights and eps as G2939 (without symmetrization).
static void maj(const Node&b,const double Q[8][4],const double T[4][4],double E[4][4],int order){
 const auto& ind=order==2?low2:order==4?low4:full;
 for(int i=0;i<4;i++) for(int j=0;j<4;j++){
  double w[K],aw[K],mag=1,r=0;
  for(int k=0;k<8;k++)for(int l=0;l<4;l++){
   int z=k*4+l;w[z]=Q[k][i]*T[l][j];aw[z]=up(fabs(w[z])*(1+eps)+eps);
   r+=aw[z]*(b.err[z]+(order==2?b.tail2[z]:order==4?b.tail4[z]:0));
   mag+=aw[z]*(b.l1[z]+b.err[z]);
  }
  for(int d:ind)if(deg[d]<=b.cutoff){
   double v=(d==constant_idx&&i==j)?-1:0;
   for(int k=0;k<K;k++)v+=w[k]*b.p[d*K+k];
   r+=fabs(v);
  }
  E[i][j]=up(r+eps*(1+r+mag));
 }
}
// Numerical Gaussian elimination merely proposes V. Solve with positive RHS I+delta J;
// then verify V>=0 and (I-E)V>=I with guard. Row sum makes a positive PF vector.
static bool supersolution(const double E[4][4],double V[4][4]){
 double M[4][8];
 for(int i=0;i<4;i++)for(int j=0;j<4;j++){
 M[i][j]=(i==j?1.:0.)-E[i][j];M[i][4+j]=(i==j?1.:0.)+1e-5;
 }
 for(int k=0;k<4;k++){
  int p=k;for(int i=k+1;i<4;i++)if(fabs(M[i][k])>fabs(M[p][k]))p=i;
  if(!(fabs(M[p][k])>1e-14))return false;
  for(int j=0;j<8;j++)std::swap(M[p][j],M[k][j]);
  double v=M[k][k];for(int j=0;j<8;j++)M[k][j]/=v;
  for(int i=0;i<4;i++)if(i!=k){double v=M[i][k];for(int j=0;j<8;j++)M[i][j]-=v*M[k][j];}
 }
 for(int i=0;i<4;i++)for(int j=0;j<4;j++){V[i][j]=M[i][4+j];if(!(V[i][j]>0)||!std::isfinite(V[i][j]))return false;}
 for(int i=0;i<4;i++)for(int j=0;j<4;j++){
   double q=0;for(int k=0;k<4;k++)q+=E[i][k]*V[k][j];
   double upper=up(q+eps*(1+q));
   double low=std::nextafter(V[i][j]-upper-eps*(1+V[i][j]+upper),-std::numeric_limits<double>::infinity());
   if(!(low>=(i==j?1.:0.)))return false;
 }
 return true;
}
static bool compbox(const Node&b,double&lower,std::array<double,4>&score){
 // Existing symmetric QR certificate (also sets the split proposal).
 if(rankbox(b,lower,score)) return true;
 double Q[8][4],T[4][4];if(!qr(b,Q,T))return false;
 // Too-wide boxes cannot use the local majorant. Diagonal test is cheap after construction.
 for(int order:{2,4,12}){
  if(order!=2&&b.cutoff<order)break;
  double E[4][4],V[4][4];maj(b,Q,T,E,order);
  bool usable=true;for(int i=0;i<4;i++)if(!(E[i][i]<1))usable=false;
  if(!usable){if(order==2&&b.cutoff==2)return false;continue;}
  if(!supersolution(E,V))continue;
  double A[4][4],F[4][4];
  // |T B^{-1}| <= |T| V, alternative norm(T)+norm(|T| E V).
  // E V <= V-I from verified supersolution.
  for(int i=0;i<4;i++)for(int j=0;j<4;j++){
   double a=0,f=0;
   for(int k=0;k<4;k++){
    a+=fabs(T[i][k])*V[k][j];
    double z=up(V[k][j]-(k==j?1.:0.));
    f+=fabs(T[i][k])*z;
   }
   A[i][j]=up(a+eps*(1+a));F[i][j]=up(f+eps*(1+f));
  }
  double tn=std::min(specupper(A),up(specupper(T)+specupper(F)));
  double qn=specupper(Q),D=1;for(int j=0;j<3;j++){double e=fabs(b.c[j])+b.w[j];D+=e*e;}
  D=up(D+eps*(1+D));
  double den=up(64*qn*tn*D*D*D*D*(1+eps));
  lower=std::nextafter(1/den*(1-eps),0.);
  if(lower>=target){
    #pragma omp atomic update
    componentpass++;
    return true;
  }
 }
 return false;
}
static void comp_explore(const Node&b,Res&r,uint64_t cap,int md){
 if(r.tested>=cap){r.open[b.depth]++;r.frontier.push_back({b.c,b.w,b.depth});return;}r.tested++;
 double lower;std::array<double,4> score;
 if(compbox(b,lower,score)){r.passed++;r.done[b.depth]++;r.lower=std::min(r.lower,lower);return;}
 if(b.depth==md){r.open[b.depth]++;r.frontier.push_back({b.c,b.w,b.depth});return;}
 int j=splitdim(b,score);for(int sign=0;sign<2;sign++)comp_explore(child(b,j,sign),r,cap,md);
}
int main(int argc,char**argv){
 static_assert(std::numeric_limits<double>::is_iec559);assert(std::fegetround()==FE_TONEAREST);
 uint64_t cap=argc>1?std::strtoull(argv[1],nullptr,10):500;
 int start=argc>2?atoi(argv[2]):6,md=argc>3?atoi(argv[3]):54;
 if(argc>4)target=atof(argv[4]);if(argc>5)splitratio=atof(argv[5]);
 assert(target>0&&splitratio>=4&&splitratio<=64);
 assert(start>=0&&start<=10&&md>=start&&md<=MAXD);
 std::ifstream f("cone2919_chart_coeffs.txt");int nn,kk;f>>nn>>kk;assert(nn==N&&kk==K);
 Node root[2];
 for(int i=0;i<N;i++){for(int j=0;j<4;j++)f>>exps[i][j];idx[exps[i]]=i;for(int h=0;h<2;h++)for(int k=0;k<K;k++){long long a;f>>a;assert(f&&abs(a)<(1LL<<53));// Exact positive dyadic lower row factors, checked separately in Python.
 const long long weights[8]={3007,5960,3007,5960,3007,5960,2126,5960};
 assert(abs(a)<(1LL<<39));long long aw=a*weights[k/4];assert(abs(aw)<(1LL<<53));
 root[h].p[i*K+k]=std::ldexp((double)aw,-16);}}
 make_maps();std::vector<Node> v;std::vector<int> charts;
 for(int h=0;h<2;h++){root[h].depth=0;root[h].c={0,0,0,0};root[h].w={1,1,1,1};root[h].err.fill(0);norms(root[h]);}
 if(argc<7){
 for(int h=0;h<2;h++){auto n=v.size();tasks(root[h],start,v);charts.insert(charts.end(),v.size()-n,2*h);}
 }else{
 std::ifstream in(argv[6]);assert(in);std::string line;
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
    for(auto&a:work){v.push_back(std::move(a));charts.push_back(chart);}
   }
 }
 std::cout<<std::setprecision(17)<<"resuming boxes "<<boxes<<" input fraction "<<inputvol<<"\n";
 }
 std::vector<Res> res(v.size());int count=0;
 #pragma omp parallel for schedule(dynamic)
 for(int i=0;i<(int)v.size();i++){
   comp_explore(v[i],res[i],cap,md);
   #pragma omp critical
   {count++;if(count%16==0)std::cerr<<"tasks "<<count<<"/"<<v.size()<<" task tests "<<res[i].tested<<" task pass "<<res[i].passed<<"\n";}
 }
 std::cout<<"componentwise accepted "<<componentpass<<"\n";Res all;
 for(const auto&r:res){all.tested+=r.tested;all.passed+=r.passed;all.lower=std::min(all.lower,r.lower);for(int d=0;d<=md;d++){all.done[d]+=r.done[d];all.open[d]+=r.open[d];}}
 long double cv=0,ov=0;
 for(int d=0;d<=md;d++){cv+=std::ldexp((long double)all.done[d],-d-1);ov+=std::ldexp((long double)all.open[d],-d-1);}
 std::cout<<std::setprecision(17)<<"row factors numerators 3007 5960 3007 5960 3007 5960 2126 5960 denominator 65536\n"<<"target "<<target<<" splitratio "<<splitratio<<"\n"<<"tasks "<<v.size()<<" cap "<<cap<<" maxdepth "<<md<<" tests "<<all.tested<<" passed "<<all.passed<<"\n";
 std::cout<<"covered fraction "<<cv<<" unresolved fraction "<<ov<<" certified sigma lower (covered only) "<<all.lower<<"\n";
 for(int d=0;d<=md;d++)if(all.done[d]||all.open[d])std::cout<<"depth "<<d<<" pass "<<all.done[d]<<" open "<<all.open[d]<<"\n";
 std::cout<<"FULL "<<(ov==0?"YES":"NO")<<"\n";
 for(int i=0;i<(int)res.size();i++)if(!res[i].frontier.empty()){
   std::cout<<"unresolved task "<<i<<" chart "<<charts[i]<<" tested "<<res[i].tested<<" frontier "<<res[i].frontier.size()<<"\n";
   for(const auto &b:res[i].frontier){
    std::cout<<"box "<<b.depth;for(double c:b.c)std::cout<<" "<<std::hexfloat<<c;for(double w:b.w)std::cout<<" "<<std::hexfloat<<w;std::cout<<std::defaultfloat<<"\n";
   }
 }
}
