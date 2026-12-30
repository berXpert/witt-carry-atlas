// Is there a four-degree separator? Intersect possible last readings.
#include <array>
#include <cstdint>
#include <cstdio>
#include <cassert>
using U=uint64_t;
constexpr int K=716,N=(13502+63)/64;
U hit[717][N],col[13502][12];
int y[243],A[243][729];
int main(){
 for(int i=0;i<243;i++){
   assert(scanf("%d",&y[i])==1);
   for(int d=0;d<729;d++)assert(scanf("%d",&A[i][d])==1);
 }
 int n=0;
 for(int i=0;i<243;i++)for(int j=0;j<i;j++)if(y[i]!=y[j]){
   assert(n<13502);
   for(int d=0;d<729;d++)if(A[i][d]!=A[j][d]){
     assert(d>0&&d<=K);
     hit[d][n/64]|=1ULL<<(n%64);col[n][d/64]|=1ULL<<(d%64);
   }
   n++;
 }
 assert(n==13502);
 long long count=0;
 #pragma omp parallel for schedule(dynamic) reduction(+:count)
 for(int a=1;a<=K-3;a++)for(int b=a+1;b<=K-2;b++){
   U rem[N];
   for(int j=0;j<N;j++)rem[j]=~(hit[a][j]|hit[b][j]);
   if(n%64) rem[N-1]&=(1ULL<<(n%64))-1;
   for(int c=b+1;c<K;c++){
     int start=(c+1)/64;
     U ok[12];
     for(int t=start;t<12;t++)ok[t]=~0ULL;
     ok[start]<<=(c+1)%64;ok[11]&=(1ULL<<(K%64+1))-1;
     for(int j=0;j<N;j++)for(U v=rem[j]&~hit[c][j];v;v&=v-1){
       assert(j*64+__builtin_ctzll(v)<n);
       U *row=col[j*64+__builtin_ctzll(v)],any=0;
       for(int t=start;t<12;t++)any|=ok[t]&=row[t];
       if(!any)goto done;
     }
     for(int t=start;t<12;t++)count+=__builtin_popcountll(ok[t]);
     done:;
   }
 }
 printf("four-degree flag separators %lld\n",count);
}
