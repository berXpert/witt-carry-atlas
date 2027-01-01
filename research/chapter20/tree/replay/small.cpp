#include <gmpxx.h>
#include <vector>
#include <algorithm>
#include <cstdio>
#include <array>
#include <cassert>
#include <string>
#include <cstdlib>
using namespace std;
using I=unsigned long;
using V=vector<I>;
using H=vector<V>;
I Q[30]; int N;thread_local int K; I M;
V mul(const V&x,const V&y,I m){
 mpz_class a,b,c;
 int bytes=double(m)*m*K<65000?2:double(m)*m*K<4.20e9?4:double(m)*m*K<1.80e19?8:16;
 V z(K);
 int i=0,j=0;while(i<K&&!x[i])++i;while(j<K&&!y[j])++j;
 if(i+j>=K)return z;
 if(i+j>K/4){
  int old=K,off=i+j;
  K-=off;
  auto u=mul(V(x.begin()+i,x.begin()+i+K),V(y.begin()+j,y.begin()+j+K),m);
  K=old;copy(u.begin(),u.end(),z.begin()+off);return z;
 }
 if(bytes==2){
  vector<unsigned short> xx(x.begin(),x.end()),yy(y.begin(),y.end());
  mpz_import(a.get_mpz_t(),K,-1,2,0,0,xx.data());mpz_import(b.get_mpz_t(),K,-1,2,0,0,yy.data());
 }else if(bytes==4){
  vector<unsigned> xx(K),yy(K);
  for(int i=0;i<K;i++){xx[i]=x[i];yy[i]=y[i];}
  mpz_import(a.get_mpz_t(),K,-1,4,0,0,xx.data());
  mpz_import(b.get_mpz_t(),K,-1,4,0,0,yy.data());
 }else if(bytes==8){
  mpz_import(a.get_mpz_t(),K,-1,8,0,0,x.data());
  mpz_import(b.get_mpz_t(),K,-1,8,0,0,y.data());
 }else{
  vector<I> xx(K*2),yy(K*2);
  for(int i=0;i<K;i++){xx[i*2]=x[i];yy[i*2]=y[i];}
  mpz_import(a.get_mpz_t(),K,-1,16,0,0,xx.data());
  mpz_import(b.get_mpz_t(),K,-1,16,0,0,yy.data());
 }
 c=a*b;
 const auto t=c.get_mpz_t();
 int size=mpz_size(t);
 auto *v=mpz_limbs_read(t);
 if(bytes==2){for(int i=0;i<min(size*4,K);i++)z[i]=((v[i/4]>>(16*(i%4)))&65535)%m;}
 if(bytes==4){for(int i=0;i<min(size*2,K);i++)z[i]=((v[i/2]>>(32*(i%2)))&0xffffffff)%m;}
 if(bytes==8){for(int i=0;i<min(size,K);i++)z[i]=v[i]%m;}
 if(bytes==16){for(int i=0;i<min(size/2,K);i++)z[i]=(((unsigned __int128)v[2*i+1]<<64)+v[2*i])%m;if(size%2 && size/2<K)z[size/2]=v[size-1]%m;}
 return z;
}
V cube(const V&x,I m){
 if(m==9||m==27||m==81){
 V a=x; for(auto &z:a)z%=m/3;
 return mul(a,mul(a,a,m),m);
 }
 return mul(x,mul(x,x,m),m);
}
H start(int a){
 if(a==1){
  int z=K;K*=2;
  V f(K);f[0]=(M+1)/2;f[1]=1;
  H h(N+1,V(z));
  for(int j=1;j<=N;j++){
   f=cube(f,M);
   for(int k=0;k<z;k++)h[j][k]=(2*M-2*f[2*k]+(k==0))%M;
  }
  K=z;return h;
 }
 V f(K),g(K); f[0]=a+1; g[0]=a;f[1]=g[1]=1;
 H h(N+1,V(K));
 for(int j=1;j<=N;j++){
  f=cube(f,M);g=cube(g,M);
  for(int k=0;k<K;k++)h[j][k]=(M+g[k]-f[k]+(k==0))%M;
 }
 return h;
}
H step(const H&h,int i,int x){
 H z(N+1);
 I m=M/Q[i]; V g=h[i];I u=x;
 for(I&v:g){assert(v%Q[i]==0);v/=Q[i];}
 g[0]=(g[0]+x)%m;
 for(int j=i+1;j<=N;j++){
  g=cube(g,m);u=(((unsigned __int128)u*u)%m)*u%m;
  z[j].resize(K);
  for(int k=0;k<K;k++)z[j][k]=(h[j][k]+(m-g[k]+(k==0?u:0))*Q[i])%M;
 }
 return z;
}
#include <map>
map<string,int> raw;
int cap[]={8,4,3,1,0};
void go(const H &h,int i,int s,int zeros,int a,string w){
 int j=0;while(j<K&&!(h[i][j]%Q[i+1]))j++;
 if(!a)raw[w]=j;
 else {
   int d=raw.at(w);
   printf("%s %d %d\n",w.size()?w.c_str():"-",d,2*j);
   assert((d>=156 && j>=63)||(d<156 && j<63 && d*4==10*j));
 }
 if(zeros<cap[s])go(step(h,i,0),i+1,s,zeros+1,a,w+'0');
 if(s<4)for(int x=1;x<=2;x++)go(step(h,i,x),i+1,s+1,0,a,w+char(48+x));
}
int main(){
 Q[0]=1;for(int i=1;i<=29;i++)Q[i]=Q[i-1]*3;
 N=28;M=Q[N+1];
 for(int a:{0,1}){K=a?63:156;H h=start(a);
 for(int i=1,w=737;i<=7;i++,w/=3)h=step(h,i,w%3);
 go(h,8,0,0,a,"");}
}
