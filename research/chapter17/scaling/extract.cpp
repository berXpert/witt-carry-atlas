// Compile with -I pointing at research/chapter17 from the pinned checkout.
#define ATLAS20_NO_MAIN
#include "twenty/census.cpp"
int main(int argc,char**argv){
 assert(argc==3);
 int n=stoi(argv[1]);string w,a,b;
 while(cin>>w>>a>>b){
   int d=a.size()/3;
   assert(int(b.size())==4*d);
   D=d;H=2*d;
   for(int j=w.size();j<n;j+=2){H+=D;D*=3;}
   assert(H<=32768);
   Poly A(2*d),B(2*d);
   for(int j=0;j<2*d;j++){A[j]=a[j+d]-48;B[j]=b[j+2*d]-48;}
   step(w,d,A,B);
 }
 assert(int(words.size())==(1<<(n-2)));
 sort(words.begin(),words.end(),[](auto &a,auto &b){
   auto [x,y]=mismatch(a.row.begin(),a.row.end(),b.row.begin(),b.row.end());
   if(x==a.row.end())return y==b.row.end() && a.w<b.w;
   return y==b.row.end()||*x<*y;
 });
 int K=0;
 for(int j=1;j<int(words.size());j++)
   if((words[j-1].b==0)!=(words[j].b==0))K=max(K,first(words[j-1].row,words[j].row));
 assert(K<D+H);
 cout<<n<<" first "<<K<<endl;
 set<int> active, single;set<string> ends;
 ofstream pairs(string(argv[2])+".pairs");
 for(int group=0;group<4;group++){
   unordered_multimap<Hash,int> buckets;
   for(int j=0;j<int(words.size());j++){
     auto &x=words[j]; Hash key=0;
     for(int t:x.row)if(D+t/2<=K&&part(D+t/2)==group)key=key*1000003+(t+1);
     auto [it,last]=buckets.equal_range(key);
     for(;it!=last;it++){
       auto &y=words[it->second];if((x.b==0)==(y.b==0))continue;
       int mask=0;size_t i=0,l=0;
       array<int,4> ks{};int cnt=0;
       while(cnt<4){
         while(i<x.row.size()&&l<y.row.size()&&x.row[i]==y.row[l]){i++;l++;}
         int k=min(degree(x.row,i),degree(y.row,l));if(k>K)break;
         if(degree(x.row,i)==k)i++;
         if(degree(y.row,l)==k)l++;
         mask|=1<<part(k);ks[cnt++]=k;
       }
       assert(cnt>0);
       if(cnt==4||__builtin_ctz(15^mask)!=group)continue;
       pairs<<min(x.w,y.w)<<" "<<max(x.w,y.w);
       ends.insert(x.w);ends.insert(y.w);
       for(int r=0;r<cnt;r++){active.insert(ks[r]);pairs<<" "<<ks[r];}
       if(cnt==1)single.insert(ks[0]);
       pairs<<"\n";
     }
     buckets.emplace(key,j);
   }
 }
 cout<<ends.size()<<" endpoints, "<<active.size()<<" active:";
 for(int k:active)cout<<" "<<k<<(single.count(k)?"*":"");
 cout<<endl;
 ofstream out(string(argv[2])+".rows");
 for(auto &x:words)if(ends.count(x.w)){
   out<<x.w;
   for(int t:x.row)if(D+t/2<=K)out<<" "<<D+t/2<<":"<<1+t%2;
   out<<"\n";
 }
}
