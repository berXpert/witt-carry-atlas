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
int main(){
 Q[0]=1;for(int i=1;i<=28;i++)Q[i]=Q[i-1]*3;
 for(int k=5;k<=12;k++)for(int a=0;a<2;a++){
 N=k+3;M=Q[N+1];K=256;H h=start(a);int n=8+Q[k];
 for(int i=1;i<=k+1;i++,n/=3)h=step(h,i,n%3);
 auto y=h[k+2];for(auto&x:y)x=x/Q[k+2]%3;
 h=step(h,k+2,0);auto b=h[k+3];for(auto&x:b)x=x/Q[k+3]%3;
 auto y2=mul(y,y,3),y4=mul(y2,y2,3),y5=mul(y,y4,3);
 V u(K),v=y;
 for(int i=0;i<K;i++)u[i]=(b[i]+6-y[i]-y2[i]+y4[i])%3;
 v[0]++;auto f=mul(u,u,3),g=mul(y5,mul(v,v,3),3);
 int j=0;while(j<K&&(f[j]+g[j])%3==0)j++;
 printf("%d %d %d\n",k,a,j*(1+a));
 if(k>=6)assert(j*(1+a)==(a?8*k+16:10*k+13));
 }}
