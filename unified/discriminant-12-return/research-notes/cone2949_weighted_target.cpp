#define main target_root_main
#include "cone2939_target_spectral.cpp"
#undef main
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
   explore(v[i],res[i],cap,md);
   #pragma omp critical
   {count++;if(count%16==0)std::cerr<<"tasks "<<count<<"/"<<v.size()<<" task tests "<<res[i].tested<<" task pass "<<res[i].passed<<"\n";}
 }
 Res all;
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
