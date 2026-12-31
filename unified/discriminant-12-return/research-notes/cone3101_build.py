from pathlib import Path
s=Path('cone3100_bern_cover.cpp').read_text()
i=s.index('int main(int argc,char**argv)')
s=s[:i]+r'''
struct Item{Box b;double key;uint64_t id;};
struct Less{bool operator()(const Item&a,const Item&b)const{return a.key!=b.key?a.key>b.key:a.b.depth!=b.b.depth?a.b.depth>b.b.depth:a.id>b.id;}};
void bestroot(Box root,Result&r,int cap,int md,int mode,double alpha){
 priority_queue<Item,vector<Item>,Less> q;uint64_t id=0;q.push({root,-INFINITY,id++});
 while(!q.empty()){
  auto item=q.top();q.pop();Box b=item.b;
  if(reserved(b)){r.hold++;r.records.push_back({b,'L',0});continue;}
  if(r.tested>=uint64_t(cap)||b.depth>=md){r.open++;r.records.push_back({b,'O',0});continue;}
  r.tested++;array<double,4>s;double e,l=ladder(b,mode,s,e,r);
  if(l>target){r.pass++;r.lo=min(r.lo,l);r.records.push_back({b,'P',l});continue;}
  int j=max_element(b.w.begin(),b.w.end())-b.w.begin();double best=-1,m=b.w[j];
  for(int k=0;k<4;k++)if(b.w[k]>=m/4&&s[k]>best){j=k;best=s[k];}
  // Child nodes inherit parent's estimated Hermitian error; scheduling only.
  double a=isfinite(e)?log2(max(e,1e-30)):1000;
  double key=a+alpha*(b.depth+1-root.depth);
  q.push({child(b,j,-1),key,id++});q.push({child(b,j,1),key,id++});
 }
}
'''+s[i:]
s=s.replace('vector<Box> v=readboxes(argv[4]);vector<Result> r(v.size());double start=omp_get_wtime();','vector<Box> v=readboxes(argv[4]);vector<Result> r(v.size());double start=omp_get_wtime();double alpha=argc>6?atof(argv[6]):-1;')
s=s.replace('for(int i=0;i<(int)v.size();i++)runroot(v[i],r[i],cap,md,mode);','for(int i=0;i<(int)v.size();i++){if(alpha<0)runroot(v[i],r[i],cap,md,mode);else bestroot(v[i],r[i],cap,md,mode,alpha);}')
s=s.replace('<<" seconds "<<omp_get_wtime()-start','<<" alpha "<<alpha<<" seconds "<<omp_get_wtime()-start')
Path('cone3101_bestfirst.cpp').write_text(s)
