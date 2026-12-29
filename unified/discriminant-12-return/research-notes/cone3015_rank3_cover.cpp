// Globally certify the second-smallest static singular value by a 3D trial subspace.
// Shared audited G2939 polynomial restrictions and spectral norm majorization.
#define main old_main
#include "cone2939_target_spectral.cpp"
#undef main
static bool qr3(const Node&b,double Q[8][4],double T[4][4]){
 const double*M=&b.p[constant_idx*K];bool used[4]={};
 for(int j=0;j<3;j++){
   double best=-1,bq[8],bt[4];int bi=-1;
   for(int l=0;l<4;l++)if(!used[l]){
     double q[8],t[4];for(int i=0;i<8;i++)q[i]=M[i*4+l];for(int i=0;i<4;i++)t[i]=(i==l);
     for(int pass=0;pass<2;pass++)for(int h=0;h<j;h++){double p=0;for(int i=0;i<8;i++)p+=Q[i][h]*q[i];for(int i=0;i<8;i++)q[i]-=p*Q[i][h];for(int i=0;i<4;i++)t[i]-=p*T[i][h];}
     double n=0;for(double x:q)n+=x*x;
     if(n>best){best=n;bi=l;std::copy(q,q+8,bq);std::copy(t,t+4,bt);}
   }
   if(!(best>1e-20)||!std::isfinite(best))return false;
   used[bi]=true;double n=sqrt(best);for(int i=0;i<8;i++)Q[i][j]=bq[i]/n;for(int i=0;i<4;i++)T[i][j]=bt[i]/n;
 }
 return true;
}
static double err3(const Node&b,const Weights&W,int order){
 double E[3][3]{};
 const auto&ind=order==2?low2:order==4?low4:full;
 for(int i=0;i<3;i++)for(int j=i;j<3;j++){
  double r=0,mag=1;
  for(int l=0;l<K;l++){double pk=W.absw[i][j][l];r+=pk*(b.err[l]+(order==2?b.tail2[l]:order==4?b.tail4[l]:0));mag+=pk*(b.l1[l]+b.err[l]);}
  for(int d:ind)if(deg[d]<=b.cutoff){double v=(d==constant_idx&&i==j)?-1.:0.;for(int l=0;l<K;l++)v+=W.w[i][j][l]*b.p[d*K+l];r+=fabs(v);}
  E[i][j]=E[j][i]=up(r+eps*(1+r+mag));
 }
 double v[3]={1,1,1},best=1e100;
 for(int it=0;it<5;it++){
   double z[3]={},err=0;for(int i=0;i<3;i++){for(int j=0;j<3;j++)z[i]+=E[i][j]*v[j];err=std::max(err,up((z[i]+eps*(1+z[i]))/v[i]*(1+eps)));}
   best=std::min(best,err);double mx=*std::max_element(z,z+3);if(!(mx>0)||!std::isfinite(mx))break;for(int i=0;i<3;i++)v[i]=std::max(.0001,z[i]/mx);
 }
 return best;
}
static bool rank3box(const Node&b,double&lower,std::array<double,4>&score){
 double Q[8][4]={},T[4][4]={};score.fill(0);if(!qr3(b,Q,T))return false;
 Weights W;weights(Q,T,W);
 for(int i=0;i<3;i++)for(int j=i;j<3;j++)for(int h=0;h<4;h++){double v=0;for(int l=0;l<K;l++)v+=W.w[i][j][l]*b.p[linear_idx[h]*K+l];score[h]+=fabs(v);}
 double er=err3(b,W,2);if(er>8||!std::isfinite(er))return false;
 double qn=specupper(Q),tn=specupper(T),D=1;for(int j=0;j<3;j++){double e=fabs(b.c[j])+b.w[j];D+=e*e;}
 D=up(D+eps*(1+D));double den=up(64*qn*tn*D*D*D*D*(1+eps));
 auto gain=[&](double e){return e<1?std::nextafter((1-e)/den*(1-eps),0.):0.;};
 lower=gain(er);if(lower>=target)return true;
 if(b.cutoff>2){er=std::min(er,err3(b,W,4));lower=gain(er);if(lower>=target)return true;}
 if(b.cutoff>4&&er<2.5){er=std::min(er,err3(b,W,12));lower=gain(er);if(lower>=target)return true;}
 return false;
}
static void explore3(const Node&b,Res&r,uint64_t cap,int md){
 if(r.tested>=cap){r.open[b.depth]++;r.frontier.push_back({b.c,b.w,b.depth});return;}r.tested++;
 double lower;std::array<double,4> score;
 if(rank3box(b,lower,score)){r.passed++;r.done[b.depth]++;r.lower=std::min(r.lower,lower);return;}
 if(b.depth==md){r.open[b.depth]++;r.frontier.push_back({b.c,b.w,b.depth});return;}
 int j=splitdim(b,score);for(int s=0;s<2;s++)explore3(child(b,j,s),r,cap,md);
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
 for(int i=0;i<N;i++){for(int j=0;j<4;j++)f>>exps[i][j];idx[exps[i]]=i;for(int h=0;h<2;h++)for(int k=0;k<K;k++){long long a;f>>a;assert(f&&abs(a)<(1LL<<53));const long long ww[8]={3007,5960,3007,5960,3007,5960,2126,5960};assert(abs(a)<(1LL<<39));long long aw=a*ww[k/4];assert(abs(aw)<(1LL<<53));root[h].p[i*K+k]=std::ldexp((double)aw,-16);}}
 make_maps();std::vector<Node> v;
 for(int h=0;h<2;h++){root[h].depth=0;root[h].c={0,0,0,0};root[h].w={1,1,1,1};root[h].err.fill(0);norms(root[h]);tasks(root[h],start,v);}
 std::vector<Res> res(v.size());int count=0;
 #pragma omp parallel for schedule(dynamic)
 for(int i=0;i<(int)v.size();i++){
   explore3(v[i],res[i],cap,md);
   #pragma omp critical
   {count++;if(count%16==0)std::cerr<<"tasks "<<count<<"/"<<v.size()<<" task tests "<<res[i].tested<<" task pass "<<res[i].passed<<"\n";}
 }
 Res all;
 for(const auto&r:res){all.tested+=r.tested;all.passed+=r.passed;all.lower=std::min(all.lower,r.lower);for(int d=0;d<=md;d++){all.done[d]+=r.done[d];all.open[d]+=r.open[d];}}
 long double cv=0,ov=0;
 for(int d=0;d<=md;d++){cv+=std::ldexp((long double)all.done[d],-d-1);ov+=std::ldexp((long double)all.open[d],-d-1);}
 std::cout<<std::setprecision(17)<<"target "<<target<<" splitratio "<<splitratio<<"\n"<<"tasks "<<v.size()<<" cap "<<cap<<" maxdepth "<<md<<" tests "<<all.tested<<" passed "<<all.passed<<"\n";
 std::cout<<"covered fraction "<<cv<<" unresolved fraction "<<ov<<" certified sigma lower (covered only) "<<all.lower<<"\n";
 for(int d=0;d<=md;d++)if(all.done[d]||all.open[d])std::cout<<"depth "<<d<<" pass "<<all.done[d]<<" open "<<all.open[d]<<"\n";
 std::cout<<"FULL "<<(ov==0?"YES":"NO")<<"\n";
 for(int i=0;i<(int)res.size();i++)if(!res[i].frontier.empty()){
   std::cout<<"unresolved task "<<i<<" chart "<<(i<(int)v.size()/2?0:2)<<" tested "<<res[i].tested<<" frontier "<<res[i].frontier.size()<<"\n";
   for(const auto &b:res[i].frontier){
    std::cout<<"box "<<b.depth;for(double c:b.c)std::cout<<" "<<std::hexfloat<<c;for(double w:b.w)std::cout<<" "<<std::hexfloat<<w;std::cout<<std::defaultfloat<<"\n";
   }
 }
}
