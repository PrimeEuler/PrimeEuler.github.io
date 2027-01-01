from pathlib import Path
s=Path('cone3130_selective_cover.cpp').read_text()
s=s[:s.index('int main(int argc,char**argv)')]+r'''
int main(){
 static_assert(numeric_limits<double>::is_iec559);assert(fegetround()==FE_TONEAREST);
 int k=5;for(int i=0;i<4;i++)for(int j=i;j<4;j++)ix[i][j]=ix[j][i]=k++;
 init_high();
 int mode;A x,y;
 while(cin>>mode){
  for(double &v:x.a)cin>>v;cin>>x.r;
  for(double &v:y.a)cin>>v;cin>>y.r;
  grouped_product=mode!=0;center_even=mode>=2;selective_product=mode>=3;
  A z=x*y;for(double v:z.a)cout<<setprecision(17)<<v<<" ";cout<<z.r<<"\n";
 }
}
'''
Path('cone3133_product_probe.cpp').write_text(s)
