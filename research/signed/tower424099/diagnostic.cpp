// Numerical search diagnostic for the twisted complex central derivative.
#include <cmath>
#include <complex>
#include <cstdlib>
#include <iostream>
#include <iomanip>
#include <vector>
using namespace std;
using C=complex<long double>;
constexpr int L=35, H=8192;
double vals[L*H+1],slopes[L*H+1];
void setup(){
  // Work down to 1 by Simpson integration, with the tail beyond L omitted.
  long double s=0;
  auto g=[](long double x){return expl(-x)/x;};
  for(int k=L*H;k>=H;k--){
    long double x=(long double)k/H;
    if(k<L*H)s+=(g(x)+4*g(x+0.5L/H)+g(x+1.L/H))/(6*H);
    vals[k]=s;slopes[k]=-g(x)/H;
  }
}
double weight(double x){
  if(x>=L)return 0;
  if(x<1){
    double v=0;
    for(int k=16;k>=1;k--)v=x*(1./k-v)/k;
    return v-log(x)-0.5772156649015328606;
  }
  int i=int(x*H);double u=x*H-i,v=1-u;
  return (1+2*u)*v*v*vals[i]+(1+2*v)*u*u*vals[i+1]+u*v*(v*slopes[i]-u*slopes[i+1]);
}
void check(int d){
  int m=d%2?d:d/2;
  vector<int> chi(m,1);
  for(int p=3,b=m;b>1;p+=2){
    if(p*p>b)p=b;
    if(b%p)continue;
    vector<int> leg(p,-1);leg[0]=0;
    for(long long j=1;j<p;j++)leg[j*j%p]=1;
    for(int j=0;j<m;j++)chi[j]*=leg[j%p];
    b/=p;
  }
  const long double pi=acosl(-1);
  long long N=(d%2?32LL:16LL)*d*d;
  double A=9*sqrt(double(N))/(2*pi);
  int top=int(A*L);
  C ch[9]={},tau=0;
  for(int j=0,a=1;j<3;j++,a=a*4%9)ch[a]=ch[9-a]=polar(1.L,2*pi*j/3);
  for(int j=0;j<9;j++)tau+=ch[j]*polar(1.L,2*pi*j/9);
  C w=ch[N%9]*tau*tau/9.L;
  long double total[9]={},der[9]={};
  for(int x=1;x*x<top;x+=2){
    for(int y=0,n=x*x;n<top;y+=2,n=x*x+y*y){
      if(n%3==0)continue;
      // choose primary x, sum the two signs of a nonzero even y
      int a=((x+y)%4==1?x:-x)*(y?2:1)*chi[n%m];
      if(d%2==0 && n%8==5)a=-a;
      double coeff=double(a)/n, u=n/A;
      total[n%9]+=coeff*exp(-u);
      der[n%9]+=coeff*weight(u);
    }
  }
  C z=0,h=0;
  for(int i=0;i<9;i++){z+=total[i]*ch[i];h+=der[i]*ch[i];}
  cout<<d<<" "<<setprecision(9)<<double(abs(z+w*conj(z)))<<" "<<double(abs(h-w*conj(h)))<<endl;
}
int main(int argc,char**argv){
  setup();
  for(int i=1;i<argc;i++){
    int d=atoi(argv[i]);
    if(d<1 || d>1000000 || d%3==0)return 1;
    for(int j=2;j*j<=d;j++)if(d%(j*j)==0)return 1;
    check(d);
  }
}
