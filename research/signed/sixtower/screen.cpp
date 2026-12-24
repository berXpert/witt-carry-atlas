// Screening only. Candidates require independent rank and all-entry checks.
#include <algorithm>
#include <atomic>
#include <cassert>
#include <chrono>
#include <cmath>
#include <iostream>
#include <string>
#include <thread>
#include <mutex>
#include <vector>
using namespace std;

int edge[64][64],raw[32][32],parity;
int base(int a,int b) {
  int r=1,s=0,v=0;
  if(!b)return 0;
  a=(a%b+b)%b;
  while(b) {
    int q=a/b,t=(r+q*s)&31;
    v+=raw[t][s];
    r=s;s=t;a-=q*b;swap(a,b);
  }
  return v;
}
int shifted(int c,int s,int tag) {
  if(!s)return 0;
  if(tag==1)return base(c,s);
  if(tag==3)return base(4*c+s,4*s)-base(4*c+3*s,4*s);
  return base(8*c+s,8*s)-base(8*c+3*s,8*s)-base(8*c+5*s,8*s)+base(8*c+7*s,8*s);
}

struct Path {
  long long a,b; int r,s,v;
  int direction;
  inline void step() {
    long long q=a/b;
    int t=(r+q*s)&63;
    v+=direction*edge[t][s];direction*=parity;
    r=s; s=t; a-=q*b; swap(a,b);
  }
  inline void run() { while(b) step(); }
};
struct Twist {
  int d,D;
  vector<int> nums,chi;
  Twist(int d): d(d),D(d%2?d:d/2) {
    vector<signed char> a(D,1);
    int odd=d%2?d:d/2;
    for(int p=3;odd>1;p+=2) {
      if(p*p>odd)p=odd;
      if(odd%p==0) {
        vector<signed char> b(p,-1); b[0]=0;
        for(int i=1,j=1;i<=p/2;i++,j=(j+(i*2-1))%p)b[j]=1;
        for(int i=0;i<D;i+=p)for(int j=0;j<p;j++)a[i+j]*=b[j];
        odd/=p;
      }
    }
    nums.reserve(D);chi.reserve(D);
    for(int u=0;u<D;u++)if(a[u]){nums.push_back(u);chi.push_back(a[u]);}
  }
  int symbol(int a,int b){
    int n=int(nums.size()),sum=0;
    int i=0;
    for(;i+3<n;i+=4){
      Path p[4];
      for(int j=0;j<4;j++)p[j]=Path{1LL*a*D+1LL*b*nums[i+j],1LL*b*D,1,0,0,parity};
      while(p[0].b && p[1].b && p[2].b && p[3].b)
        for(auto& z:p)z.step();
      for(int j=0;j<4;j++){p[j].run();sum+=p[j].v*chi[i+j];}
    }
    for(;i<n;i++){Path p{1LL*a*D+1LL*b*nums[i],1LL*b*D,1,0,0,parity};p.run();sum+=p.v*chi[i];}
    return sum;
  }

  int order(int m) {
    int a=1;
    vector<int> row(m);
    for(int i=0;i<m;i++,a=4*a%(3*m))row[i]=symbol(a,3*m);
    for(int i=0;i<m;i++){
      int s=0;
      for(int j=0;j<m-i;j++)s+=row[j];
      if(s%3)return i;
      for(int j=1;j<m-i;j++)row[j]=(row[j]+row[j-1])%3;
    }
    return m;
  }
  int check(){
    if(symbol(1,9))return 0;
    if(symbol(4,9))return 0;
    int k=order(9)-2;
    if(k<=2)return 1;
    int j=order(27)-6;
    return j*100+k;
  }
};
vector<int> candidates(int begin, int end,int tag){
  vector<bool> sq(end+1,true);
  for(int i=2;i*i<=end;i++)for(int j=i*i;j<=end;j+=i*i)sq[j]=false;
  vector<int> rep(end+1),count(end+1),v;
  int A=tag==2?8:2, B=tag==2?2:1, C=tag==2?16:8;
  for(int x=0;x*x*A<=end;x++)
    for(int y=0;x*x*A+y*y*B<=end;y++)rep[x*x*A+y*y*B]+=(x?2:1)*(y?2:1);
  for(int m=0;m<=end;m++)if(rep[m])
    for(int z=0;m+z*z*C<=end;z++)count[m+z*z*C]+=rep[m]*(z?2:1)*(z%2?-1:1);
  for(int i=begin;i<=end;i++)
    if(i%8==tag && i%3 && sq[i] && !count[i])v.push_back(i);
  return v;
}

int main(int argc,char**argv){
  if(argc!=5)return 1;
  int begin=stoi(argv[1]),end=stoi(argv[2]),tag=stoi(argv[3]),threads=stoi(argv[4]);
  assert(begin>=5 && end>=begin && end<=1000000 && threads>0);
  int table[48];
  for(int &v:table)if(!(cin>>v))return 1;
  for(int c=0;c<32;c++)for(int d=0;d<32;d++)if(c%2 || d%2){
    int inv=1;
    while(inv*(c%2?c:d)%32!=1)inv+=2;
    raw[c][d]=table[c%2?(d*inv)%32:32+(c*inv%32)/2];
  }
  parity=tag==3?-1:1;
  for(int c=0;c<64;c++)for(int d=0;d<64;d++)if(c%2 || d%2) {
    int inv=1;
    while(inv*(c%2?c:d)%64!=1)inv+=2;
    edge[c][d]=c%2?shifted(0,1,tag)-shifted(-1,d*inv%64,tag):shifted(1,c*inv%64,tag)-shifted(0,1,tag);
  }
  for(int a=0;a<17;a++)for(int b=1;b<125;b++){
    Path p{a,b,1,0,0,parity};p.run();assert(p.v==shifted(a,b,tag));
  }
  assert(tag==1 || tag==2 || tag==3);
  auto v=candidates(begin,end,tag);
  cerr<<v.size()<<" candidates"<<endl;
  mutex io;
  vector<thread> pool;
  atomic<int> pos(0);
  auto start=chrono::steady_clock::now();
  for(int j=0;j<threads;j++)pool.emplace_back([&](){
    while(true){
      int i=pos++;
      if(i>=int(v.size()))return;
      int d=v[i],k=Twist(d).check();
      lock_guard<mutex> lock(io);
      if(i%500==0)cerr<<i<<" "<<d<<" "<<chrono::duration<double>(chrono::steady_clock::now()-start).count()<<"s"<<endl;
      if(k>=604)cout<<d<<" "<<k<<endl;
    }
  });
  for(auto& t:pool)t.join();
}
