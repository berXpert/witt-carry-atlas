// Twist the odd level-32 symbol by 37 before twisting by 73*271.
#include <algorithm>
#include <cassert>
#include <iostream>
#include <vector>
using namespace std;
constexpr int L=1369, S=L+37;
int edge[32][32], c37[37], inv[L];
int cache[48*S];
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
int level37(long long a,long long b) {
  if(!b)return 0;
  int v=0;
  for(int u=1;u<37;u++)v+=c37[u]*inner(37LL*a+1LL*b*u,37LL*b);
  return v;
}
int idx32[32][32];
int eval(long long a,long long b){
  long long h=0,k=1,r=1,s=0;int v=0,sgn=-1;
  while(b){
    long long q=a/b,z=h+q*k,t=r+q*s;
    int u=t%L,w=s%L;
    int j=S*idx32[t&31][s&31]+(u%37?inv[u]*w%L:L+u*inv[w]%L/37);
    int c=cache[j];
    if(c==0){
      c=1000000+sgn*(level37(z,t)-level37(k,s));
      assert(c>0);
      cache[j]=c;
    }
    v+=sgn*(c-1000000);
    h=k;k=z;r=s;s=t;a-=q*b;swap(a,b);sgn=-sgn;
  }
  return v;
}
int main(){
  for(int c=0;c<32;c++)for(int d=0;d<32;d++)if(c%2||d%2){
    int v=1;while(v*(c%2?c:d)%32!=1)v+=2;
    idx32[c][d]=c%2?(d*v)%32:32+c*v%32/2;
  }
  for(int i=0;i<L;i++)if(i%37){
    int x=1;
    for(int a=i,e=L-38;e;e/=2,a=a*a%L)if(e%2)x=x*a%L;
    inv[i]=x;assert(x*i%L==1);
  }
  for(int i=1;i<37;i++)c37[i]=character(i,37);
  for(int i=0;i<32;i++)for(int j=0;j<32;j++)if(!(cin>>edge[i][j]))return 1;
  int D=73*271;
  vector<int> nums,weights;
  for(int i=1;i<D;i++)if(i%73 && i%271){
    nums.push_back(i);weights.push_back(character(i%73,73)*character(i%271,271));
  }
  for(int j=1,m=3;j<=7;j++,m*=3){
    vector<int> r(m),t(m);t[0]=1;
    for(int k=1;k<m;k++)t[k]=4*t[k-1]%(3*m);
    for(int k=0;k<m;k++){
        long long v=0;
        for(int x=0;x<int(nums.size());x++)
          v-=weights[x]*eval(1LL*t[k]*D+3LL*m*nums[x],3LL*m*D);
        assert(abs(v)<2000000000);r[k]=int(v);
    }
    for(int k=0;k<m;k++)cout<<r[k]<<(k+1==m?"":" ");
    cout<<endl;
  }
}
