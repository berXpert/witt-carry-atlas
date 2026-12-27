// c++ -std=c++17 -O3 width.cpp -o width && ./width < data/12.tsv
#include <array>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <vector>
#include <string>
#include <algorithm>
using namespace std;
using U=uint64_t;
struct T{
 U p=0,n=0;
 void put(int i,int a){if(a==1)p|=1ULL<<i;if(a==2)n|=1ULL<<i;}
 T operator-()const{return {n,p};}
 T operator+(T b)const{
  U z=~(p|n),w=~(b.p|b.n);
  return {(p&w)|(z&b.p)|(n&b.n),(n&w)|(z&b.n)|(p&b.p)};
 }
 T operator*(T b)const{return {(p&b.p)|(n&b.n),(p&b.n)|(n&b.p)};}
 U eq(T b)const{return ~((p^b.p)|(n^b.n));}
};
struct Vec{
 T a,b;
 Vec operator+(Vec v)const{return {a+v.a,b+v.b};}
 Vec operator*(Vec v)const{return {a*v.a,b*v.b};}
 T diff()const{return a+(-b);}
};
struct Ch{U mask;int k;};
int main(){
 string line,a,b,x,y;
 getline(cin,line);
 vector<Vec> L(8);
 U m1=0,m2=0,m=0;
 int c=0;
 while(cin>>a>>b>>x>>y){
  int w=0;bool ok=true;
  for(int i=0;i<8;i++)if(x[i]!=y[i]){++w;if(i!=0&&i!=2&&i!=5&&i!=7)ok=false;}
  if(!ok)continue;
  if(w==1)m1|=1ULL<<c;
  if(w==2)m2|=1ULL<<c;
  m|=1ULL<<c;
  for(int i=0;i<8;i++){L[i].a.put(c,x[i]-48);L[i].b.put(c,y[i]-48);}
  c++;
 }
 assert(c==51);
 vector<Vec> A(1);vector<int> D;
 for(auto e:L){
  int z=A.size();
  for(int i=0;i<z;i++)D.push_back(i+z);
  for(int i=0;i<2*z;i++){auto f=A[i]+e;A.push_back(f);}
 }
 vector<Ch> B;
 vector<pair<T,int>> V;
 for(int i=0;i<6561;i++){
  if((i/3)%3||(i/27)%3||(i/81)%3||(i/729)%3)continue;
  auto t=A[i].diff();V.emplace_back(t,i);
  if(!(t.eq({})&m1)&&binary_search(D.begin(),D.end(),i))B.push_back({t.eq({})&m,i});
 }
 assert(V.size()==81&&B.size()==8);
 long long count=0,pass=0;
 for(int i:D)for(int j:D)if(i<=j){
  count++;
  T g=-(A[i]*A[j]).diff();
  vector<Ch> E=B;
  for(auto [t,k]:V){
   auto miss=g.eq(t)&m;
   if(!(miss&m1))E.push_back({miss,k+6561});
  }
  for(unsigned a=0;a<E.size();a++)for(unsigned b=a;b<E.size();b++){
   U u=E[a].mask,v=E[b].mask;
   if(u&v&m2)continue;
   for(unsigned h=b;h<E.size();h++){
    U w=E[h].mask;
    if((w&u&v)||(w&(u|v)&m2))continue;
    if(++pass<5)cout<<i<<" "<<j<<" "<<E[a].k<<" "<<E[b].k<<" "<<E[h].k<<"\n";
    goto done;
   }
  }
  done:;
 }
 assert(count==5380840 && pass==0);
 cout<<count<<" "<<pass<<"\n";
}
