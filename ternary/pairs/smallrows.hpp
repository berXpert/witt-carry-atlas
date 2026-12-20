#include <bits/stdc++.h>
using namespace std;
#ifndef EX
#define EX 4
#endif
constexpr int p3(int s){return s?p3(s-1)*3:1;}
constexpr int m=5,L=2*m+1,K=270,S=p3(m),M=S*3;
using P=array<int,K+1>;using State=array<P,L>;using Req=array<int,L>;
State f[3];Req cost[3]; // row 0 is R0, the remaining rows are R_i - R_{i-1}
int mod(int a){return (a%M+M)%M;}
void init(){
  int64_t modulus=int64_t(M)*p3(L);
  array<int64_t,K+1> a{};a[0]=1;
  for(int n=1,r=0;n<=p3(L);n++){
    for(int i=min(n,K);i>=1;i--)a[i]=(a[i]+a[i-1])%modulus;
    if(n==p3(r+1)){
      for(int i=1;i<=K;i++){
        assert((a[i]*S)%n==0);
        int c=a[i]*S/n%M;
        f[1][r][i]=c; f[2][r][i]=i%2?c:mod(-c);f[0][r][i]=(n==i?c:0);
      }++r;
    }
  }
  for(int b=0;b<3;b++){
    for(int j=L-1;j>=1;j--)for(int i=1;i<=K;i++)f[b][j][i]=mod(f[b][j][i]-f[b][j-1][i]);
    f[b][0][1]=mod(f[b][0][1]-S);
    for(int j=0;j<L;j++){
      int e=1;while(e<=K&&!f[b][j][e])++e;cost[b][j]=e-1;
    }
  }
}
State start(){
    State a{};
    for(int j=0;j<L;j++)for(int k=1;k<=K;k++)a[j][k]=mod(f[0][j][k]-f[1][j][k]);
    return a;
}
void children(const State& a,int d,State *t){
    for(int b=0;b<3;b++){
        for(int i=0;i<L-1;i++)t[b][i]=a[i+1];
        t[b][L-1]={};
    }
    if(d>K)return;
    P u{},v{};
    for(int i=d;i<=K;i++){assert(a[0][i]%S==0);v[i]=u[i]=a[0][i]/S;}
    for(int k=1;k*d<=K;k++){
        if(k>1){
            P temp{};
            for(int i=(k-1)*d;i<=K-d;i++)if(v[i])
                for(int j=d;j<=K-i;j++)temp[i+j]+=v[i]*u[j];
            for(int i=k*d;i<=K;i++)v[i]=temp[i]%M;
        }
        for(int b=0;b<3;b++)for(int j=0;j<L;j++)if(int c=f[b][j][k]){
            for(int i=k*d;i<=K;i++)t[b][j][i]=mod(t[b][j][i]-c*v[i]);
        }
    }
}
array<array<array<int,K+1>,L>,3> first;
void init_req(){
    int pas[K+1][K+1]={};pas[0][0]=1;
    for(int k=1;k<=K;k++){
        pas[k][0]=1;
        for(int i=1;i<=k;i++)pas[k][i]=(pas[k-1][i-1]+pas[k-1][i])%M;
    }
    for(int b=0;b<3;b++)for(int j=0;j<L;j++)for(int i=1;i<=K;i++){
        int k=i;
        while(k<=K && f[b][j][k]*pas[k][i]%M==0)k++;
        first[b][j][i]=k;
    }
}
void require(Req&r,const Req&h,int b,int d){
    for(int j=0;j<L;j++){
        for(int i=1;i*(r[0]+1)<=h[j];i++){
            int k=first[b][j][i];
            if(k*d<=h[j])r[0]=max(r[0],(h[j]-(k-i)*d)/i);
        }
        if(j+1<L)r[j+1]=max(r[j+1],h[j]);
    }
}
