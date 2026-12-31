from pathlib import Path
s=Path('cone3100_bern_cover.cpp').read_text()
s=s[:s.index('int main(int argc,char**argv)')]+r'''
int main(){
 static_assert(numeric_limits<double>::is_iec559);assert(fegetround()==FE_TONEAREST);
 int k=5;for(int i=0;i<4;i++)for(int j=i;j<4;j++)ix[i][j]=ix[j][i]=k++;
 load();Box b{};b.w.fill(0);
 while(cin>>b.chart>>b.c[0]>>b.c[1]>>b.c[2]>>b.c[3]){
  for(int order:{2,6}){evaluate(b,order);cout<<setprecision(17);
   for(int i=0;i<R;i++)for(int j=0;j<K;j++)cout<<mat[i][j][0].a[0]<<" "<<mat[i][j][1].a[0]<<" "<<mat[i][j][0].r<<" "<<mat[i][j][1].r<<"\n";
  }
 }
}
'''
Path('cone3108_probe.cpp').write_text(s)
