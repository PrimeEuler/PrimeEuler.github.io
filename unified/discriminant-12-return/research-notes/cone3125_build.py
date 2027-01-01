"""Exact cubic/quartic coefficient contraction before bounding the product tail."""
from pathlib import Path
s=Path('cone3117_tracefree_cover.cpp').read_text()
s=s.replace('int ix[4][4];','''int ix[4][4];
thread_local bool grouped_product=false,center_even=false;
int high_index[N][N];bool high_even[55];int high_count=0;
void init_high(){
 array<array<int,4>,N> mon{};
 for(int i=0;i<4;i++)mon[i+1][i]=1;
 for(int i=0;i<4;i++)for(int j=i;j<4;j++){mon[ix[i][j]][i]++;mon[ix[i][j]][j]++;}
 map<array<int,4>,int> ids;
 for(int i=1;i<N;i++)for(int j=1;j<N;j++){
  high_index[i][j]=-1;
  if(i<5&&j<5)continue;
  array<int,4> e;bool even=true;for(int k=0;k<4;k++){e[k]=mon[i][k]+mon[j][k];even&=e[k]%2==0;}
  auto it=ids.find(e);if(it==ids.end()){int n=ids.size();it=ids.emplace(e,n).first;high_even[n]=even;}
  high_index[i][j]=it->second;
 }
 high_count=ids.size();assert(high_count==55);
}
''')
old='z.r=guard(X[1]*Y[2]+X[2]*Y[1]+X[2]*Y[2]+x.r*yn+y.r*xn+x.r*y.r,(xn+x.r)*(yn+y.r));return z;'
new='''double r;
 if(grouped_product){
   double h[55]{};
   for(int i=1;i<5;i++)for(int j=5;j<N;j++)h[high_index[i][j]]+=x.a[i]*y.a[j]+x.a[j]*y.a[i];
   for(int i=5;i<N;i++)for(int j=5;j<N;j++)h[high_index[i][j]]+=x.a[i]*y.a[j];
   r=0.;
   for(int i=0;i<high_count;i++){
     if(center_even&&high_even[i]){z.a[0]+=h[i]*.5;r+=fabs(h[i])*.5;}
     else r+=fabs(h[i]);
   }
 }else r=X[1]*Y[2]+X[2]*Y[1]+X[2]*Y[2];
 z.r=guard(r+x.r*yn+y.r*xn+x.r*y.r,(xn+x.r)*(yn+y.r));return z;'''
assert old in s;s=s.replace(old,new)
s=s.replace('double l=0;\n tighter=', 'double l=0;\n grouped_product=mode>=20;center_even=mode>=40;if(center_even)mode-=40;else if(grouped_product)mode-=20;\n tighter=')
s=s.replace('load();assert(argc>=5);','init_high();load();assert(argc>=5);')
Path('cone3125_grouped_cover.cpp').write_text(s)
