// Direct twist by the full discriminant, independent of the screening shortcut.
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

int edge[32][32];

struct Path {
  int a, b, r, s, v;
  inline void step() {
    int q=a/b;
    int t=(r+q*s)&31;
    v+=edge[t][s];
    r=s; s=t; a-=q*b; swap(a,b);
  }
  inline void run() { while(b) step(); }
};
struct Twist {
  int d,D;
  vector<int> nums,chi;
  Twist(int d): d(d),D(d%4==1?d:4*d) {
    vector<signed char> a(D,1);
    int odd=d%2?d:d/2;
    if(D!=d) for(int u=0;u<D;u++) {
      if(!(u&1)) a[u]=0;
      if(odd%4==3 && u%4==3) a[u]=-a[u];
      if(d%2==0 && (u%8==3 || u%8==5)) a[u]=-a[u];
    }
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
    assert(n%4==0);
    for(int i=0;i<n;i+=4){
      Path p[4];
      for(int j=0;j<4;j++)p[j]=Path{a*D+b*nums[i+j],b*D,1,0,0};
      while(p[0].b && p[1].b && p[2].b && p[3].b)
        for(auto& z:p)z.step();
      for(int j=0;j<4;j++){p[j].run();sum+=p[j].v*chi[i+j];}
    }
    return sum;
  }
};
int main(int argc, char** argv){
  if(argc!=3)return 1;
  int d=stoi(argv[1]),n=stoi(argv[2]);
  assert(d>1 && d<=1300000 && (n==3 || (n==4 && d<1100000)));
  int table[48];
  for(int &v:table)if(!(cin>>v)||v>2||v< -2)return 1;
  for(int c=0;c<32;c++)for(int d=0;d<32;d++)if(c%2 || d%2){
    int inv=1;
    while(inv*(c%2?c:d)%32!=1)inv+=2;
    edge[c][d]=table[c%2?(d*inv)%32:32+(c*inv%32)/2];
  }
  Twist T(d);
  cout<<T.D<<" "<<T.nums.size()<<" "<<T.symbol(0,1)<<endl;
  int m=3;
  for(int j=1;j<=n;j++,m*=3){
    int a=1;
    for(int k=0;k<m;k++,a=4*a%(3*m))cout<<T.symbol(a,3*m)<<(k==m-1?"":" ");
    cout<<endl;
  }
}
