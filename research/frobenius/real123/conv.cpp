// Exact half-grid convolution. Perform the T transform only. Other
// coordinates use ordinary polynomial multiplication before reduction.
#include <vector>
#include <algorithm>
#include <cassert>
#include <cstdint>
using namespace std;
using L=long long;
constexpr int P=23068673;
int power(int a,int n){int b=1;for(;n;n>>=1,a=L(a)*a%P)if(n&1)b=L(b)*a%P;return b;}
struct Transform {
 int N;vector<unsigned>w,q;
 static inline unsigned sh(unsigned x,unsigned y,unsigned z){
 unsigned r=x*y-unsigned((uint64_t(x)*z)>>32)*P;
 return r>=P?r-P:r;
 }
 Transform(int n):N(n),w(n),q(n){
 for(int h=1;h<N;h*=2){int z=power(3,(P-1)/(2*h));w[h]=1;
 for(int j=1;j<h;j++)w[h+j]=L(w[h+j-1])*z%P;}for(int j=1;j<N;j++)q[j]=(uint64_t(w[j])<<32)/P;}
 void run(int *x,bool inv){
 // DIF forward, DIT inverse with same roots. Reverse at end.
 for(int h=inv?1:N/2;h>=1&&h<N;h=inv?2*h:h/2)
 for(int i=0;i<N;i+=2*h){
 int *a=x+i,*b=a+h;
 for(int j=0;j<h;j++){
 int u=a[j],v=b[j];
 if(inv)v=sh(v,w[h+j],q[h+j]);
 int s=u+v,t=u-v;
 a[j]=s>=P?s-P:s;t=t<0?t+P:t;
 b[j]=inv?t:sh(t,w[h+j],q[h+j]);
 }}
 if(inv)reverse(x+1,x+N);
 }
};
// rows A,V,R,d in lexicographic order. y has r rows in R.
extern "C" void conv(int n,int r,int *x,int *y,int *out){
 int N=1;while(N<2*n-1)N*=2;
 assert(N<=2097152 && 4*81*n<P);
 Transform fft(N);
 int m=3*(2+r)*25;
 vector<int>X(81*N),Y(27*r*N);
 vector<int>xs,ys;
 auto prep=[&](int *src, vector<int>&z,vector<int>&ids,int rows){
 for(int i=0;i<rows;i++){
 auto a=src+i*n;if(!any_of(a,a+n,[](int t){return t!=0;}))continue;
 ids.push_back(i);
 copy(a,a+n,&z[i*N]);fft.run(&z[i*N],false);
 }};
 prep(x,X,xs,81);prep(y,Y,ys,27*r);
 auto key=[&](int i,int s){return ((i/(9*s)*5+i/(3*s)%3)*(r+2)+i/3%s)*5+i%3;};
 vector<vector<pair<int,int>>>pairs(25*(r+2)*5);
 for(int i:xs)for(int j:ys)pairs[key(i,3)+key(j,r)].emplace_back(i*N,j*N);
 int scale=power(N,P-2);
 #pragma omp parallel num_threads(3)
 {
 vector<L>buf(N);vector<int>a(N);
 #pragma omp for schedule(dynamic,8)
 for(int k=0;k<int(pairs.size());k++){
 if(pairs[k].empty())continue;
 fill(buf.begin(),buf.end(),0);
 for(auto [i,j]:pairs[k]){
 for(int t=0;t<N;t++)buf[t]+=L(X[i+t])*Y[j+t];}
 for(int t=0;t<N;t++)a[t]=buf[t]%P;
 fft.run(a.data(),true);
 for(int t=0;t<n;t++)out[k*n+t]=(L(a[t])*scale%P)%3;
 }}
}
