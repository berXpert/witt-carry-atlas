#include <algorithm>
// Rows are grouped by the last nonzero coordinate K.
// Each six-trit chunk indexes a precomputed partial sum.
#include <vector>
#include <iostream>
#include <random>
using namespace std;
using U=unsigned;
struct Rule{U a,b,c,d;};
int plus3[27][27],neg[27],v[23],pre[4][729];
vector<Rule> rules[22];
long long ct[23];
mt19937 gen(398);
template<int K>bool dfs(int span){
 ++ct[K];
 if constexpr(K==22)return true;
 else{
 U mask=(1u<<27)-1;
 for(auto r:rules[K]){
 int a=pre[0][r.a];
 if constexpr(K>6)a=plus3[a][pre[1][r.b]];
 if constexpr(K>12)a=plus3[a][pre[2][r.c]];
 if constexpr(K>18)a=plus3[a][pre[3][r.d]];
 mask&=~(1u<<a);
 if(!mask)return false;
 }
 // Include every point in the current span and one new basis vector.
 if(span<27) mask&=(1u<<(span+1))-1;
 while(mask){
 int i=__builtin_ctz(mask);mask&=mask-1;
 v[K]=i;int h=1;for(int j=0;j<K%6;j++)h*=3;
 auto p=pre[K/6];
 for(int j=0;j<h;j++){p[j+h]=plus3[i][p[j]];p[j+2*h]=plus3[neg[i]][p[j]];}
 if(dfs<K+1>(i==span?3*span:span))return true;
 }
 return false;}
}
int main(){
 for(int i=0;i<27;i++)for(int j=0;j<27;j++)for(int k=1;k<27;k*=3)plus3[i][j]+=((i/k+j/k)%3)*k;
 for(int i=0;i<27;i++)neg[i]=plus3[i][i];
 int d[22];while(cin>>d[0]){
 int k=0;for(int i=1;i<22;i++){cin>>d[i];if(d[i])k=i;}
 U b[4]={};for(int j=k-1;j>=0;j--)b[j/6]=3*b[j/6]+(2*d[j]*d[k])%3;
 rules[k].push_back({b[0],b[1],b[2],b[3]});}
 for(auto&r:rules)shuffle(r.begin(),r.end(),gen);
 if(dfs<0>(1)){for(int i=0;i<22;i++)cout<<v[i]<<" ";cout<<endl;}
 for(int j=0;j<23;j++)cout<<(j?" ":"")<<ct[j];cout<<endl;
}
