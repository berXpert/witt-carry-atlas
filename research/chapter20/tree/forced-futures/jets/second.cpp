#include <algorithm>
#include <array>
#include <cassert>
#include <cmath>
#include <cstdint>
#include <iostream>
#include <vector>
using namespace std;
int m(int a){return (a%3+3)%3;}
struct Point{int x,y;};
Point v(int d){return d<3?Point{1,d}:Point{0,1};}
struct Jet{int n,j[3];};
Jet step(int h,int a,int c,int z,int J,int d){
 int base=(d==1?3:9), i=J/base;
 Point p[3]={v(i),{0,0},{0,0}},q[3];
 for(int l=d;l>0;--l){
   (i<3?p[l].y:p[l].x)=J%3;J/=3;
 }
 int g=0;
 for(int l=0;l<=d;++l){
   int f=m((a-c*h*h)*p[l].x+c*h*p[l].y);
   if(z){
     q[l]={m(p[l].x+z*f+g),m(p[l].y+h*(z*f+g))};
   }else{
     q[l]={m(f+(l?p[l-1].x:0)),m(h*f+(l?p[l-1].y:0))};
   }
   g=f;
 }
 int t=(!q[0].x&&!q[0].y);
 assert(q[t].x||q[t].y);
 bool alt=!q[t].x;
 if(alt)for(int l=t;l<=d;l++)swap(q[l].x,q[l].y);
 int f[3]={};
 int out=0;
 for(int l=0;l<=d-t;l++){
   int b=q[t+l].y;
   for(int k=1;k<=l;k++)b-=q[t+k].x*f[l-k];
   f[l]=m(q[t].x*b);
   out=out*3+(!l&&alt?3:f[l]);
 }
 if(t)return {3,{out*3,out*3+1,out*3+2}};
 return {1,{out,0,0}};
}
struct State{int b,d,l,p,q;};
struct Edge{int k,n,T[9];};
struct Row{int n;Edge e[4];};
void run(int d,bool guard){
 int B=d==1?3:9,N=4*B;
 vector<int> ind(12*N*N*N,-1);vector<State>S;
 auto insert=[&](State s){
   int &j=ind[(((s.b*4+s.d)*N+s.l)*N+s.p)*N+s.q];
   if(j<0){j=S.size();S.push_back(s);}
   return j;
 };
 insert({1,3,0,0,0});
 vector<Row> R;R.reserve(ind.size());
 for(size_t idx=0;idx<S.size();idx++){
   auto [b,D,L,P,Q]=S[idx];
   Row r{};
   for(int a:{1,2})for(int c:{1,2}){
     int h=m(b-a);
     if(a==1&&(D==h||(guard&&P/B!=h)))continue;
     int D2=step(h,a,c,-1,D*B,d).j[0]/B;
     Jet l=step(h,a,c,0,L,d),p=step(h,a,c,-1,P,d),q=step(h,a,c,1,Q,d);
     Edge &e=r.e[r.n++];
     e.k=(l.n==1)-(p.n==3||q.n==3);
     for(int i=0;i<l.n;i++)for(int j=0;j<p.n;j++)for(int k=0;k<q.n;k++){
       if(guard)assert(D2!=p.j[j]/B);
       e.T[e.n++]=insert({h,D2,l.j[i],p.j[j],q.j[k]});
     }
   }
   R.push_back(r);
 }
 cerr<<d<<" "<<guard<<" states "<<S.size()<<endl;
 vector<double>x(S.size(),1),y(S.size());vector<int64_t>u(S.size());
 for(int t:{65,67,69,70,71,72,73,75,84}){
   double A=t*.01,W[]={1/A,1,A};
   for(int n=0;n<120;n++){
     double mx=0;
     for(size_t i=0;i<S.size();i++){
       const auto &r=R[i];double z=0;
       for(int j=0;j<r.n;j++){
         const auto &e=r.e[j];double a=0;
         for(int k=0;k<e.n;k++)a=max(a,x[e.T[k]]);
         z+=W[e.k+1]*a;
       }
       y[i]=z;mx=max(z,mx);
     }
     for(size_t i=0;i<S.size();i++)x[i]=max(y[i]/mx,1e-7);
   }
   for(size_t i=0;i<S.size();i++)u[i]=max(1LL,llround(x[i]*1e10));
   int64_t bound=0;int coeff[]={10000,100*t,t*t};
   for(size_t i=0;i<S.size();i++){
     const auto &r=R[i];int64_t z=0;
     for(int j=0;j<r.n;j++){
       const auto &e=r.e[j];int64_t a=0;
       for(int k=0;k<e.n;k++)a=max(a,u[e.T[k]]);
       z+=coeff[e.k+1]*a;
     }
     int64_t b=10000*z/(100*t*u[i])+1;
     bound=max(bound,b);
   }
   if(d==1&&t==84)assert(S.size()==15552 && bound<=25329);
   if(d==2&&t==72)assert(S.size()==419904 && bound<=24362);
   cout<<d<<" "<<guard<<" "<<S.size()<<" "<<t<<" "<<bound<<" "<<log(bound/1e4)/(2*log(3.))<<endl;
 }
}
int main(){run(1,true);run(2,true);}
