// Twist the odd level-32 symbol by 101 before twisting by 19*677 or 13*17*19.
#include <algorithm>
#include <atomic>
#include <cassert>
#include <iostream>
#include <thread>
#include <string>
#include <vector>
using namespace std;
constexpr int L=10201, S=L+101;
int edge[32][32], c101[101], inv[L];
atomic<int> cache[48*S];
int character(int a,int p){
  int b=1;
  for(int e=(p-1)/2;e;e/=2,a=a*a%p)if(e%2)b=b*a%p;
  return b==1?1:b==0?0:-1;
}
int inner(long long a,long long b){
  if(!b)return 0;
  int r=1,s=0,v=0,sgn=-1;
  while(b){
    long long q=a/b;
    int t=(r+q*s)&31;
    v+=sgn*edge[t][s];
    r=s;s=t;a-=q*b;swap(a,b);sgn=-sgn;
  }
  return v;
}
int level101(long long a,long long b) {
  if(!b)return 0;
  int v=0;
  for(int u=1;u<101;u++)v+=c101[u]*inner(101LL*a+1LL*b*u,101LL*b);
  return v;
}
int idx32[32][32];
int eval(long long a,long long b){
  long long h=0,k=1,r=1,s=0;int v=0,sgn=-1;
  while(b){
    long long q=a/b,z=h+q*k,t=r+q*s;
    int u=t%L,w=s%L;
    int j=S*idx32[t&31][s&31]+(u%101?inv[u]*w%L:L+u*inv[w]%L/101);
    int c=cache[j].load(memory_order_relaxed);
    if(c==0){
      c=1000000+sgn*(level101(z,t)-level101(k,s));
      assert(c>0);
      cache[j].store(c,memory_order_relaxed);
    }
    v+=sgn*(c-1000000);
    h=k;k=z;r=s;s=t;a-=q*b;swap(a,b);sgn=-sgn;
  }
  return v;
}
int main(int argc, char** argv){
  bool cubic = argc==2 && string(argv[1])=="424099";
  if(argc!=1 && !cubic)return 1;
  for(auto& c:cache)c.store(0);
  for(int c=0;c<32;c++)for(int d=0;d<32;d++)if(c%2||d%2){
    int v=1;while(v*(c%2?c:d)%32!=1)v+=2;
    idx32[c][d]=c%2?(d*v)%32:32+c*v%32/2;
  }
  for(int i=0;i<L;i++)if(i%101){
    int x=1;
    for(int a=i,e=L-102;e;e/=2,a=a*a%L)if(e%2)x=x*a%L;
    inv[i]=x;assert(x*i%L==1);
  }
  for(int i=1;i<101;i++)c101[i]=character(i,101);
  for(int i=0;i<32;i++)for(int j=0;j<32;j++)if(!(cin>>edge[i][j]))return 1;
  int D=cubic?13*17*19:19*677;
  vector<int> nums,weights;
  for(int i=1;i<D;i++)if(i%19 && (cubic?(i%17 && i%13):i%677!=0)){
    nums.push_back(i);
    int weight=cubic?character(i%17,17)*character(i%13,13):character(i%677,677);
    weights.push_back(character(i%19,19)*weight);
  }
  for(int j=1,m=3;j<=(cubic?10:11);j++,m*=3){
    vector<int> r(m),t(m);t[0]=1;
    for(int k=1;k<m;k++)t[k]=4*t[k-1]%(3*m);
    vector<thread> workers;
    for(int i=0;i<7;i++)workers.emplace_back([&,i](){
      for(int k=i;k<m;k+=7){
        long long v=0;
        for(int x=0;x<int(nums.size());x++)
          v-=weights[x]*eval(1LL*t[k]*D+3LL*m*nums[x],3LL*m*D);
        assert(abs(v)<2000000000);r[k]=int(v);
      }
    });
    for(auto& w:workers)w.join();
    for(int k=0;k<m;k++)cout<<r[k]<<(k+1==m?"":" ");
    cout<<endl;
  }
}
