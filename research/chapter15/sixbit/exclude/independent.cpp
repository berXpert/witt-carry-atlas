#include <bits/stdc++.h>
using namespace std;
using U=uint64_t;using B=__uint128_t;
B row[64]; U col[121];
int first(B x){return U(x)?__builtin_ctzll(x):64+__builtin_ctzll(x>>64);}
struct Audit{
 U visited=0,small=0,tested=0,valid=0;
 void check(U *groups,int size,B selected,int start){
 visited++;
 for(int i=0;i<size;i++)if(__builtin_popcountll(groups[i])>4)return;
 small++;
 B pairs[96];int n=0;
 for(int i=0;i<size;i++)for(U x=groups[i];x;x&=x-1)
 for(U y=x&(x-1);y;y&=y-1)pairs[n++]=row[__builtin_ctzll(x)]^row[__builtin_ctzll(y)];
 // For each sixth probe, any pair it misses forces BOTH remaining probes.
 for(int d=start;d<=118;d++){
 B pool=((B(1)<<121)-1)&(~B(0)<<(d+1));
 for(int i=0;i<n;i++)if(!(pairs[i]>>d&1)){
 pool&=pairs[i];if(!pool)break;
 }
 while(pool){
 int e=first(pool);pool&=pool-1;
 for(B f=pool;f;f&=f-1){
 tested++;
 B set=selected|(B(1)<<d)|(B(1)<<e)|(f&-f);
 bool ok=true;
 for(int a=0;a<64&&ok;a++)for(int b=0;b<a;b++){
 B hits=set&(row[a]^row[b]);
 if(!(hits&(hits-1))){ok=false;break;}
 }
 valid+=ok;
 }
 }
 }
 }
 void visit(int k,int start,U *groups,int n,B selected){
 if(k==5){check(groups,n,selected,start);return;}
 for(int i=start;i<=113+k;i++){
 U next[32];int m=0;
 for(int j=0;j<n;j++){
 U x=groups[j]&col[i],y=groups[j]^x;
 if(x)next[m++]=x;
 if(y)next[m++]=y;
 }
 visit(k+1,i+1,next,m,selected|(B(1)<<i));
 }
 }
};
int main(){
 for(int i=0;i<64;i++){
 string s;cin>>s;assert(s.size()==32);
 for(char c:s)row[i]=16*row[i]+stoi(string(1,c),nullptr,16);
 for(int d=1;d<=120;d++)col[d]|=U(row[i]>>d&1)<<i;
 }
 #pragma omp parallel for schedule(dynamic)
 for(int i=1;i<=113;i++){
 Audit a;U g[]={col[i],~col[i]};a.visit(1,i+1,g,2,B(1)<<i);
 #pragma omp critical
 {cout<<i<<" "<<a.visited<<" "<<a.small<<" "<<a.tested<<" "<<a.valid<<endl;}
 }
}
