// Local 4D weighted collar certificate using a three-row kernel and projected weak readout.
// Reuses the chart hypothesis and guarded dyadic polynomial restriction of G2939 (Round827 independently replayed and confirmed).
// Every NEW determinant/norm bound uses explicit outward binary64 interval arithmetic.
#define main old_root_main
#include "cone2939_target_spectral.cpp"
#undef main
#include <numeric>
struct I {
 double l,h;
 I(double x=0):l(x),h(x){}
 I(double a,double b):l(a),h(b){assert(a<=b);}
};
static double dn(double x){return std::nextafter(x,-std::numeric_limits<double>::infinity());}
static I add(I a,I b){return I(dn(a.l+b.l),up(a.h+b.h));}
static I neg(I a){return I(-a.h,-a.l);}
static I sub(I a,I b){return add(a,neg(b));}
static I mul(I a,I b){double p[]={a.l*b.l,a.l*b.h,a.h*b.l,a.h*b.h};return I(dn(*std::min_element(p,p+4)),up(*std::max_element(p,p+4)));}
static I divp(I a,I b){assert(b.l>0);return mul(a,I(dn(1/b.h),up(1/b.l)));}
static double absup(I a){return std::max(fabs(a.l),fabs(a.h));}
static double abslo(I a){return a.l<=0&&a.h>=0?0:std::min(fabs(a.l),fabs(a.h));}
static I sq(I a){double l=abslo(a),h=absup(a);return I(std::max(0.,dn(l*l)),up(h*h));}
static I rt(I a){assert(a.h>=0);return I(std::max(0.,dn(sqrt(std::max(0.,a.l)))),up(sqrt(a.h)));}
static double uadd(double a,double b){return up(a+b);}
static double umul(double a,double b){return up(a*b);}
static I normI(const std::vector<I>&a){I s;for(I x:a)s=add(s,sq(x));return rt(s);}
struct Entry {std::array<I,5> p;double rem=0;};
using Row=std::vector<Entry>;
using Mat=std::vector<Row>;
static I detI(const std::vector<std::vector<I>>&M){
 int n=M.size();std::vector<int> p(n);std::iota(p.begin(),p.end(),0);I ans;
 do{I x(1);int cnt=0;for(int i=0;i<n;i++){x=mul(x,M[i][p[i]]);for(int j=i+1;j<n;j++)cnt+=p[i]>p[j];}
 ans=add(ans,cnt%2?neg(x):x);}while(std::next_permutation(p.begin(),p.end()));
 return ans;
}
static double detp(const std::vector<std::vector<I>>&M){I x=detI(M);return (x.l+x.h)*.5;}
// Return determinant enclosure using first-order multilinearity with higher terms via Hadamard.
static I detbound(const Mat&M){
 const int n=M.size();std::vector<std::vector<I>> M0(n,std::vector<I>(n));
 std::vector<double> r0(n),delta(n),rr(n);
 for(int i=0;i<n;i++){
  std::vector<I> a,b,c;
  for(int j=0;j<n;j++){auto &x=M[i][j];M0[i][j]=x.p[0];a.push_back(x.p[0]);double dd=x.rem;for(int h=1;h<=4;h++)dd=uadd(dd,absup(x.p[h]));b.emplace_back(dd);c.emplace_back(x.rem);}
  r0[i]=normI(a).h;delta[i]=normI(b).h;rr[i]=normI(c).h;
 }
 I out=detI(M0);double rad=0;
 for(int h=1;h<=4;h++){
  I deriv;for(int i=0;i<n;i++){auto B=M0;for(int j=0;j<n;j++)B[i][j]=M[i][j].p[h];deriv=add(deriv,detI(B));}
  rad=uadd(rad,absup(deriv));
 }
 // Single-row terms from the remainder and every multilinear higher-order row change.
 for(int i=0;i<n;i++){double x=rr[i];for(int j=0;j<n;j++)if(j!=i)x=umul(x,r0[j]);rad=uadd(rad,x);}
 for(int mask=1;mask<(1<<n);mask++)if(__builtin_popcount((unsigned)mask)>=2){
  double x=1;for(int i=0;i<n;i++)x=umul(x,(mask&(1<<i))?delta[i]:r0[i]);rad=uadd(rad,x);
 }
 return add(out,I(-rad,rad));
}
static Mat omit(const Mat&K,int j){Mat O(3);for(int i=0;i<3;i++)for(int h=0;h<4;h++)if(h!=j)O[i].push_back(K[i][h]);return O;}
static std::vector<std::vector<I>> center(const Mat&M){std::vector<std::vector<I>> c;for(auto &r:M){std::vector<I> x;for(auto &e:r)x.push_back(e.p[0]);c.push_back(x);}return c;}
static I rownorm(const Row&r){std::vector<I> v;for(auto &x:r){double e=x.rem;for(int h=1;h<5;h++)e=uadd(e,absup(x.p[h]));v.push_back(add(x.p[0],I(-e,e)));}return normI(v);}
static bool structural(const Node&b,double&lower,double&hval,double&aval,double&bval){
 Mat M(8,Row(4));for(int i=0;i<8;i++)for(int j=0;j<4;j++){
   auto &x=M[i][j];int k=i*4+j;x.p[0]=I(b.p[constant_idx*K+k]);
   for(int h=0;h<4;h++)x.p[h+1]=I(b.p[linear_idx[h]*K+k]);x.rem=b.err[k];
   for(int z:active(b.cutoff))if(deg[z]>=2)x.rem=uadd(x.rem,fabs(b.p[z*K+k]));
 }
 Mat K0={M[2],M[3],M[5]},L={M[0],M[1],M[6],M[7]};
 double nn[4],vv[4],vmax=0;
 for(int i=0;i<4;i++)nn[i]=(i%2?-1:1)*detp(center(omit(K0,i)));
 for(int i=0;i<4;i++){vv[i]=0;for(int j=0;j<4;j++)vv[i]+=L[i][j].p[0].l*nn[j];vmax=std::max(vmax,fabs(vv[i]));}
 if(!(vmax>0)||!std::isfinite(vmax))return false;
 std::vector<I> vp;for(double &x:vv){x/=vmax;vp.emplace_back(x);}I vn=normI(vp);if(!(vn.l>0))return false;
 Row R(4);for(int j=0;j<4;j++)for(int i=0;i<4;i++){
   for(int h=0;h<5;h++)R[j].p[h]=add(R[j].p[h],mul(I(vv[i]),L[i][j].p[h]));
   R[j].rem=uadd(R[j].rem,umul(fabs(vv[i]),L[i][j].rem));
 }
 Mat F=K0;F.push_back(R);
 double detlo=abslo(detbound(F));if(!(detlo>0))return false;
 std::vector<I> cf;for(int i=0;i<4;i++)cf.push_back(detbound(omit(K0,i)));
 I cn=normI(cf);if(!(cn.l>0))return false;
 I tr;for(auto &r:K0)tr=add(tr,sq(rownorm(r)));
 // a lower bound on nonzero min singular of K: product of singulars / (trace/2)
 double a=divp(mul(I(2),I(cn.l)),I(tr.h)).l;
 double h=divp(I(detlo),mul(I(cn.h),I(vn.h))).l;
 double bb=divp(I(rownorm(R).h),I(vn.l)).h;
 if(!(a>0&&h>0&&bb>=0))return false;
 // projection-based kernel-complement bound; monotone in a,h increasing, b decreasing.
 double sigma=divp(mul(I(a),I(h)),rt(add(add(sq(I(a)),sq(I(h))),sq(I(bb))))).l;
 I D(1);for(int j=0;j<3;j++)D=add(D,sq(add(I(b.c[j]),I(-b.w[j],b.w[j]))));
 I den=mul(I(64),sq(sq(D)));
 lower=divp(I(sigma),den).l;hval=divp(I(h),den).l;aval=divp(I(a),den).l;bval=divp(I(bb),den).h;
 return lower>=target;
}
struct LocalRes{uint64_t done=0,tests=0,open=0;std::array<uint64_t,MAXD+1> leaves{},unresolved{};double lo=1e100,h=1e100,a=1e100,bb=0;};
static void walk(const Node&b,LocalRes&r,int md,uint64_t cap){
 if(r.tests>=cap){r.open++;r.unresolved[b.depth]++;return;}r.tests++;
 double lo,h,a,bb;if(structural(b,lo,h,a,bb)){r.done++;r.leaves[b.depth]++;r.lo=std::min(r.lo,lo);r.h=std::min(r.h,h);r.a=std::min(r.a,a);r.bb=std::max(r.bb,bb);return;}
 if(b.depth>=md){r.open++;r.unresolved[b.depth]++;return;}
 int j=std::max_element(b.w.begin(),b.w.end())-b.w.begin();
 for(int s=0;s<2;s++)walk(child(b,j,s),r,md,cap);
}
int main(int argc,char**argv){
 static_assert(std::numeric_limits<double>::is_iec559);assert(std::fegetround()==FE_TONEAREST);
 int bits=argc>1?atoi(argv[1]):8;target=argc>2?atof(argv[2]):8e-5;int extra=argc>3?atoi(argv[3]):16;
 uint64_t cap=argc>4?std::strtoull(argv[4],nullptr,10):50000;
 assert(bits>=4&&bits<=13&&4*bits+extra<=MAXD);
 std::ifstream f("cone2919_chart_coeffs.txt");int n,k;f>>n>>k;assert(n==N&&k==K);Node root;
 const long long w[8]={3007,5960,3007,5960,3007,5960,2126,5960};
 for(int i=0;i<N;i++){for(int j=0;j<4;j++)f>>exps[i][j];idx[exps[i]]=i;for(int c=0;c<2;c++)for(int j=0;j<K;j++){long long a;f>>a;if(c==1){assert(f&&abs(a)<(1LL<<39));root.p[i*K+j]=std::ldexp((double)(a*w[j/4]),-16);}}}
 make_maps();root.depth=0;root.c={0,0,0,0};root.w={1,1,1,1};root.err.fill(0);norms(root);
 // Restrict to exact dyadic collar containing previous weak witness, t=1 boundary.
 std::array<double,4> point={.06719726,-.09435163,-.71401805,1.};
 for(int j=0;j<4;j++)for(int i=0;i<bits;i++)root=child(root,j,point[j]>root.c[j]?1:0);
 std::cout<<std::setprecision(17)<<"chart 2 collar center";for(double x:root.c)std::cout<<" "<<x;std::cout<<" halfwidth";for(double x:root.w)std::cout<<" "<<x;
 std::cout<<" target "<<target<<" max extra depth "<<extra<<"\n"<<std::flush;
 // Parallel fixed initial subdivision, four extra levels.
 std::vector<Node> v;tasks(root,root.depth+4,v);std::vector<LocalRes> rs(v.size());
 #pragma omp parallel for schedule(dynamic)
 for(int i=0;i<(int)v.size();i++)walk(v[i],rs[i],4*bits+extra,cap);
 LocalRes R;for(auto &r:rs){R.done+=r.done;R.tests+=r.tests;R.open+=r.open;R.lo=std::min(R.lo,r.lo);R.h=std::min(R.h,r.h);R.a=std::min(R.a,r.a);R.bb=std::max(R.bb,r.bb);
 for(int d=0;d<=MAXD;d++){R.leaves[d]+=r.leaves[d];R.unresolved[d]+=r.unresolved[d];}}
 uint64_t test=R.tests;std::cout<<"tests "<<test<<" pass "<<R.done<<" open "<<R.open<<" lower "<<R.lo<<" h "<<R.h<<" a "<<R.a<<" b upper "<<R.bb<<"\n";
 for(int d=0;d<=MAXD;d++)if(R.leaves[d]||R.unresolved[d])std::cout<<"depth "<<d<<" pass "<<R.leaves[d]<<" open "<<R.unresolved[d]<<"\n";
 std::cout<<"FULL "<<(R.open==0?"YES":"NO")<<"\n";
}
