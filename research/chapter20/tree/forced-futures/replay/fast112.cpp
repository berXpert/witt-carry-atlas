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
 for(I&v:g){assert(v%Q[i]==0);v=v/Q[i]%3;}
 g[0]=(g[0]+x)%m;
 for(int j=i+1;j<=N;j++){
  m=Q[j+1-i];g=cube(g,m);u=(((unsigned __int128)u*u)%m)*u%m;
  z[j].resize(K);
  for(int k=0;k<K;k++)z[j][k]=(h[j][k]+(m-g[k]+(k==0?u:0))*Q[i])%Q[j+1];
 }
 return z;
}
struct Node{int ord=0;bool need=true;};
thread_local vector<Node> tree;
int lim; int coef[]={0,2,2,0,2,2,0,2,2};
void go(const H&h,int i,int id){
 auto &v=tree[id]; if(!v.ord){
  for(int j=0;j<K;j++){
   assert(h[i][j]%Q[i]==0);
   if(h[i][j]%Q[i+1]){v.ord=j+1;break;}
  }
 }
 v.need=!v.ord;
 if(i==N-2){
  // y0=A; y1=Z; y2=Y. Work on the suffix before the last two choices.
  V A(K),Z(K),Y(K),S(K),A3(K),A9(K),Z3(K);
  int d=K;
  for(int t=0;t<K;t++){A[t]=h[i][t]/Q[i]%9;if(A[t]%3 && d==K)d=t;}
  S=mul(A,A,27);A3=mul(S,A,27);A9=cube(A3,27);
  for(int t=0;t<K;t++){Z[t]=(h[i+1][t]/Q[i]+27-A3[t])%27/3;Z[t]%=3;}
  Z3=cube(Z,9);
  for(int t=0;t<K;t++)Y[t]=(h[i+2][t]/Q[i]+54-A9[t]-3*Z3[t])%27/9;
  // y' = Sy+T where T=S([A]+[b]); T0=-A-bA^2
  // T1=(A^9+b^9-(A+b)^9-3*T0^3)/9
  // use integral polynomial T1, plus carry -Z*T0*(Z+T0)
  for(int t=0;t<K;t++){A[t]%=3;S[t]%=3;}
  for(int b=0;b<3;b++){
   auto &c=tree[3*id+b+1];
   if(!c.need)continue;
   V T(K),U(K),W=Y;
   for(int t=0;t<K;t++){
    T[t]=b?(6-A[t]-b*S[t])%3:0; U[t]=(Z[t]+T[t])%3;
    if(!c.ord&&U[t])c.ord=t+1;
   }
   c.need=!c.ord;
   if(b&&d<K){
    V E=mul(Z,U,3);for(int t=0;t<K;t++)E[t]=(3-E[t])%3;
    for(int t=0;t*3<K;t++)E[3*t]=(E[3*t]+b*A[t]+S[t])%3;
    auto corr=mul(T,E,3);
    for(int t=0;t<K;t++)W[t]=(W[t]+T[t]+corr[t])%3;
   }
   auto R=mul(U,U,3);
   for(int a=0;a<3;a++){
    auto &f=tree[3*(3*id+b+1)+a+1];if(!f.need)continue;
    for(int t=0;t<K;t++)if((W[t]+(a?2:0)*U[t]+(3-a)*R[t])%3){f.ord=t+1; f.need=false;break;}
    c.need|=f.need;
   }
   v.need|=c.need;
  }
  return;
 }
 if(i==N-1){
  V A(K),Z(K);int d=K;
  for(int t=0;t<K;t++){A[t]=(h[i][t]/Q[i])%3;if(A[t] && d==K)d=t;}
  V C(K),S(K);
  if(2*d<K)S=mul(A,A,9);
  if(3*d<K)C=mul(A,S,9);
  for(int t=0;t<K;t++)Z[t]=(h[N][t]/Q[i]+9-C[t])%9/3;
  for(int x=0;x<3;x++){
   auto&child=tree[id*3+x+1];
   if(!child.need)continue;
   for(int t=0;t<K;t++)if((Z[t]+(3-x)*S[t]+(x?2*A[t]:0))%3){child.ord=t+1;child.need=false;break;}
   v.need|=child.need;
  }
  return;
 }
 if(i<N)for(int x=0;x<3;x++){
   int k=3*id+x+1;
   if(tree[k].need){go(step(h,i,x),i+1,k);v.need|=tree[k].need;}
 }
}
int main(int argc,char**argv){
 Q[0]=1;for(int i=1;i<30;i++)Q[i]=Q[i-1]*3;
 assert(argc>=4 && sizeof(I)==8); lim=atoi(argv[1]);assert(lim>=0 && lim<=13);int width=atoi(argv[2]);N=lim+width+1;M=Q[N+1];assert(N<=21);
 int count=(Q[lim+1]-1)/2; vector<vector<int>> out(2*(argc-3),vector<int>(count));
 #pragma omp parallel for num_threads(8) schedule(dynamic)
 for(int job=0;job<9*2*(argc-3);job++){int r=job/9; int prefix=job%9;
  int n=atoi(argv[3+r/2]);
  vector<Node> tr(count);
  for(int k=128;tr[0].need;k*=2){
   assert(k<=65536);
   // Repeat unresolved subtrees with twice as many local coefficients.
   K=k;H h=start(r%2);
   for(int i=1,w=n;i<=width;i++,w/=3)h=step(h,i,w%3);
   tree.swap(tr);
   int id=0;
   for(int j=0;j<2;j++){
    for(int l=0;l<K;l++)if(h[width+1+j][l]%Q[width+2+j]){tree[id].ord=l+1;break;}
    int x=j?prefix%3:prefix/3;
    h=step(h,width+1+j,x);id=3*id+1+x;
   }
   go(h,width+3,id);tree[0].need=tree[id].need;tree.swap(tr);
  }
  #pragma omp critical
  {for(int j=0;j<count;j++)if(tr[j].ord)out[r][j]=(1+r%2)*(tr[j].ord-1);
    fprintf(stderr,"job %d done\n",job);}
 }
 for(int i=0;i<count;i++){
  string w;for(int j=i;j>0;j=(j-1)/3)w=to_string((j-1)%3)+w;
  printf("%s",i?w.c_str():"-");for(auto&row:out)printf(" %d",row[i]);puts("");
 }
 return 0;
}
