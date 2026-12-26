// Rows from nested/rows.cpp. Sort degrees by first admissible dimension.
#include <algorithm>
#include <iostream>
#include <vector>
#include <string>
#include <cstdint>
#include <cassert>
using namespace std;
int main(int argc,char**argv){
 int m=stoi(argv[1]),s=(m+1)/2,t=m-1-s,n=1<<t,N=1<<m;
 vector<string> T(N);
 for(auto &w:T){cin>>w;assert(w.size()==2*N);}
 vector<vector<int>> blocks(n);
 vector<int> a(n);
 for(int d=0;d<2*N;d++){
   if(all_of(T.begin(),T.end(),[&](auto &w){return w[d]==T[0][d];}))continue;
   int high=0;
   for(int u=0;u<(1<<s);u++){
     for(int i=0;i<n;i++){
       int k=0;for(int j=0;j<t;j++) k=k*2+((i>>j)&1);
       int x=2*(u*n+k);
       a[i]=T[x][d]^T[x+1][d];
     }
     for(int b=1;b<n;b*=2)for(int i=0;i<n;i++)if(i&b)a[i]^=a[i-b];
     for(int i=high+1;i<n;i++)if(a[i])high=i;
   }
   blocks[high].push_back(d);
 }
 vector<int> ends;
 int width=0;
 for(auto &B:blocks){width+=(B.size()+63)/64;ends.push_back(width);}
 vector<uint64_t> W(N*width);
 for(int x=0;x<N;x++){
   int off=x*width;
   for(auto &B:blocks){
     for(size_t k=0;k<B.size();k++)W[off+k/64]|=uint64_t(T[x][B[k]]-'0')<<(k%64);
     off+=(B.size()+63)/64;
   }
 }
 vector<int> best(n,2*N);
 for(int x=1;x<N;x++)for(int y=0;y<x;y++){
   int d=0,k=0;
   for(int j=0;j<n;j++){
     int delta=0;
     for(;k<ends[j];k++)delta+=__builtin_popcountll(W[x*width+k]^W[y*width+k]);
     d+=delta;best[j]=min(d,best[j]);
   }
 }
 int size=0;
 for(int i=0;i<n;i++){
   size+=blocks[i].size();
   uint64_t product=1ULL<<(s*(s-1)/2);
   for(int j=0;j<=t;j++)product*=(n>>j)+1+(i>>j);
   cout<<m<<' '<<i+1<<' '<<product<<' '<<size<<' '<<best[i]-1<<endl;
 }
}
