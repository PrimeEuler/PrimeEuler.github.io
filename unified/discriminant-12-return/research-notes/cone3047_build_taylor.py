"""Generate full-retarded degree-5 analytic Taylor model from G3043.
The scalar tail bounds absolute sums of actual analytic coefficients of degree>5.
All interval operations and nonnegative tail arithmetic are outward binary80.
"""
from pathlib import Path
import sys
s=Path('cone3043_transfer_jet3.cpp').read_text()
a=s.index('constexpr int V=5')
b=s.index('J S2;',a)
s=s[:a]+r'''constexpr int V=4, DEG=5, N=126;
constexpr L scale=0x1p-8L;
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
 for(int i=0;i<N;i++)for(int j=0;j<N;j++){
  if(deg[i]+deg[j]>DEG)continue;
  Multi m{};for(int k=0;k<V;k++)m[k]=multi[i][k]+multi[j][k];
  auto it=find(multi.begin(),multi.end(),m);assert(it!=multi.end());muls[it-multi.begin()].push_back({i,j});
 }
}
''' + s[b:]
# analytic omitted exp bound applies to entire coefficient l1 sum, so add r to
# every low coefficient and r to high coefficient l1 (loose but valid).
s=s.replace('for(auto&x:z.b.a)x=x+e;}','for(auto&x:z.b.a)x=x+e;z.a.tail=nadd(z.a.tail,r);z.b.tail=nadd(z.b.tail,r);}')
# promote to Gram and determinant polynomial in C++
s=s.replace('void evaluate(array<J,5>&q){',r'''JC operator+(JC a,const JC&b){return {a.re+b.re,a.im+b.im};}
JC operator-(JC a){return {-a.re,-a.im};}
JC operator-(JC a,const JC&b){return a+-b;}
JC operator*(const JC&a,const JC&b){return {a.re*b.re-a.im*b.im,a.re*b.im+a.im*b.re};}
JC conj(JC a){return {a.re,-a.im};}
I lam;
void emit(int i,int j,const JC&z){
 for(int k=0;k<N;k++)cout<<i<<" "<<j<<" "<<k<<" "<<hexfloat<<z.re.a[k].a<<" "<<z.re.a[k].b<<" "<<z.im.a[k].a<<" "<<z.im.a[k].b<<"\n";
 cout<<i<<" "<<j<<" "<<-1<<" "<<hexfloat<<z.re.tail<<" "<<z.im.tail<<"\n";
}
void evaluate(array<J,5>&q){''')
s=s.replace(' for(int roll=0;roll<4;roll++){',' JC G[4][4];\n for(int roll=0;roll<4;roll++){',1)
a=s.index('    for(int a=0;a<4;a++)for(int k=0;k<N;k++)')
b=s.index(' cerr<<"maximum integral jet tail',a)
s=s[:a]+r'''    for(int a=0;a<4;a++)for(int b=a;b<4;b++){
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
''' + s[b:]
s=s.replace('for(int j=0;j<V;j++)q[j]=J::var(readI(cin),j);load_extra();evaluate(q);','for(int j=0;j<5;j++)q[j]=J::var(readI(cin),j);load_extra();lam=readI(cin);evaluate(q);')
s=s.replace('   P val[2][9][9][2][5];','   static P val[2][9][9][2][5];')
if '--degree6' in sys.argv:
    s=s.replace('DEG=5, N=126','DEG=6, N=210').replace('scale=0x1p-8L','scale=0x1p-7L')
    Path('cone3050_full_taylor6.cpp').write_text(s)
else:Path('cone3047_full_taylor.cpp').write_text(s)
