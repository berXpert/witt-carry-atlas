#include <bits/stdc++.h>
using namespace std;
using U=uint64_t; using B=__uint128_t;
int first(B b){return U(b)?__builtin_ctzll(b):64+__builtin_ctzll(b>>64);}
int count(B b){return __builtin_popcountll(b)+__builtin_popcountll(b>>64);}
struct alignas(64) Bits {U w[32];};
Bits eqc[128]; B diffp[2048]; int deg[128]; int N;
struct Stats{U six=0,seven=0,eight=0,sol=0;};
void dfs(int depth,int start,Bits const &zero,Bits const &one,B sel,Stats &s){
 if(depth<5){
 for(int i=start;i<=N-(8-depth);i++){
 Bits z,o;
 for(int j=0;j<32;j++){
 U e=eqc[i].w[j];z.w[j]=zero.w[j]&e;o.w[j]=(one.w[j]&e)|(zero.w[j]&~e);
 }
 dfs(depth+1,i+1,z,o,sel|(B(1)<<i),s);
 }
 return;
 }
 s.six++;
 for(int i=start;i<N-2;i++){
 B avail=((B(1)<<N)-1) & (~B(0)<<(i+1));
 for(int j=0;j<32;j++){
 U x=zero.w[j]&eqc[i].w[j];
 while(x){
 avail&=diffp[j*64+__builtin_ctzll(x)];
 if(!avail)goto nexti;
 x&=x-1;
 }
 }
 if(!(avail&(avail-1)))continue;
 s.seven++;
 while(avail){
 int k=first(avail);avail&=avail-1;
 B final=avail;
 if(!final)break;
 for(int j=0;j<32;j++){
 U x=((one.w[j]&eqc[i].w[j])|(zero.w[j]&~eqc[i].w[j]))&eqc[k].w[j];
 while(x){
 final&=diffp[j*64+__builtin_ctzll(x)];
 if(!final)goto nextk;
 x&=x-1;
 }
 }
 s.eight++;
 while(final){
 int l=first(final);final&=final-1;
 B res=sel|(B(1)<<i)|(B(1)<<k)|(B(1)<<l);
 s.sol++;
 #pragma omp critical
 {cout<<"solution";for(int u=0;u<N;u++)if(res>>u&1)cout<<" "<<deg[u];cout<<endl;}
 }
 nextk:;
 }
 nexti:;
 }
}
int main(){
 B a[64];for(auto &x:a){string t;cin>>t;assert(t.size()==32);x=0;for(char c:t)x=x*16+stoi(string(1,c),nullptr,16);}
 vector<pair<int,int>> order;
 for(int i=0;i<128;i++){int n=0;for(B x:a)n+=x>>i&1;if(n&&n!=64)order.emplace_back(abs(32-n),i);}
 sort(order.begin(),order.end());N=order.size();assert(N==120);
 vector<B> ps;
 for(B x:a)for(B y:a)if(x<y)ps.push_back(x^y);
 sort(ps.begin(),ps.end(),[](B x,B y){return make_pair(count(x),x)<make_pair(count(y),y);});
 assert(ps.size()==2016);
 Bits all={},empty={};
 for(int j=0;j<2016;j++){
 all.w[j/64]|=U(1)<<(j%64);
 for(int i=0;i<N;i++){
 deg[i]=order[i].second;
 if(ps[j]>>deg[i]&1)diffp[j]|=B(1)<<i;
 else eqc[i].w[j/64]|=U(1)<<(j%64);
 }}
 #pragma omp parallel for schedule(dynamic,1)
 for(int i=0;i<=N-8;i++){
 Stats s;Bits one;
 for(int j=0;j<32;j++)one.w[j]=all.w[j]^eqc[i].w[j];
 dfs(1,i+1,eqc[i],one,B(1)<<i,s);
 #pragma omp critical
 {cout<<i<<" "<<deg[i]<<" "<<s.six<<" "<<s.seven<<" "<<s.eight<<" "<<s.sol<<endl;}
 }
}
