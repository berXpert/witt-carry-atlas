#include <bits/stdc++.h>
using namespace std;
using ll=long long;
using W=pair<int,int>;
using P=vector<W>;
using State=array<P,24>;
int K,M,S,L;
int ord(const P&p){return p.empty()?K+1:p.front().first;}
int mod(ll z){return (z%M+M)%M;}
ll pw(int k){ll x=1;while(k--)x*=3;return x;}
int inv(int a){ll x=a%3;for(int i=0;i<6;i++)x=mod(x*(2LL-a*x%M));assert(a*x%M==1);return x;}
using Coef=array<vector<int>,24>;
Coef f[3];vector<vector<W>> nons[3];
void init(int k){
 K=k;S=1;L=1;while(3*S<=K){L+=2;S*=3;}M=S*3;assert(L<24);
 for(int b=0;b<3;b++){for(auto&v:f[b])v.assign(K+1,0);nons[b].assign(K+1,{});}
 for(int r=1;r<=L;r++){
    ll n=pw(r),u=1;int e=0;
    // scaled normalized binomial coefficient
    for(int i=1;i<=min((ll)K,n);i++){
        int h=1;ll a=i;while(a%3==0)h*=3,a/=3;
        int ia=inv(a);
        int c=mod(u*pw(e)%M*(S/h)%M*ia);
        f[1][r-1][i]=c;f[2][r-1][i]=(i%2?c:mod(-c));if(n==i)f[0][r-1][i]=c;
        if(i<n){ll t=n-i;while(t%3==0)t/=3,++e;for(;h>1;h/=3)--e;u=u*(t%M)%M*ia%M;}
    }
 }
 for(int b=0;b<3;b++)for(int r=L-1;r>=0;r--)for(int i=1;i<=K;i++){
   int c=f[b][r][i]=mod(f[b][r][i]-(r?f[b][r-1][i]:(i==1?S:0)));
   if(c)nons[b][i].emplace_back(r,c);
 }
}
State start(){State a;
 for(int j=0;j<L;j++)for(int i=1;i<=K;i++){
 int c=mod(f[0][j][i]-f[1][j][i]);if(c)a[j].emplace_back(i,c);}
 return a;
}
void add(P &v,const P&u,int c){
 if(u.empty())return;
 P z;z.reserve(v.size()+u.size());unsigned i=0,j=0;
 while(i<v.size()||j<u.size()){
    if(j>=u.size()||(i<v.size()&&v[i].first<u[j].first)){z.push_back(v[i++]);continue;}
    int a=u[j].first;int x=i<v.size()&&v[i].first==a?v[i++].second:0;
    x=mod(x-ll(c)*u[j++].second);if(x)z.emplace_back(a,x);
 }v.swap(z);
}
static ll tmp[100000];
void children(const State&a,State*z,int mask=7){
 int d=ord(a[0]);
 for(int b=0;b<3;b++)if(mask>>b&1){
   for(int j=0;j<L;j++)z[b][j]=a[j+1];
 }
 if(d>K)return;
 P p=a[0];for(auto &x:p){assert(x.second%S==0);x.second/=S;}
 P v=p;
 for(int k=1;k*d<=K;k++){
  if(k>=2){
   for(auto [i,c]:v)for(auto [j,x]:p){if(i+j>K)break;tmp[i+j]+=ll(x)*c;}
   v.clear();
   for(int i=k*d;i<=K;i++)if(tmp[i]){int c=tmp[i]%M;tmp[i]=0;if(c)v.emplace_back(i,c);}
  }
  for(int b=0;b<3;b++)if(mask>>b&1)for(auto[r,c]:nons[b][k])add(z[b][r],v,c);
 }
}
State step(State a,string w){
 for(auto c:w){State z[3];children(a,z,1<<(c-48)); a=move(z[c-48]);}return a;
}
