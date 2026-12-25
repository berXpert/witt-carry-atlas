#include <algorithm>
#include <cstdio>
#include <cstdlib>
#include <string>
#include <iostream>
#include <vector>
#include <omp.h>
#ifdef __AVX512VPOPCNTDQ__
#include <immintrin.h>
#endif
using namespace std;
using U=unsigned long long;
using B=__uint128_t;
int first(B a){return U(a)?__builtin_ctzll(U(a)):64+__builtin_ctzll(U(a>>64));}
B bit(int i){return B(1)<<i;}
B diffp[2016],all=bit(120)-1;
int deg[120];
struct Task{
 // z and o index pairs seen zero times or once at each depth.
 int z[6][2016],o[6][2016];
 U nodes=0,found=0,triples=0,tests=0;
 void finish(B prefix,int n,int h,int a){
  alignas(64) U miss[2][128]={};
  for(int i=a;i<120;i++){
    for(int j=0;j<min(n,128);j++)
      miss[j/64][i]|=U((diffp[z[5][j]]>>i&1)^1)<<(j%64);
  }
  for(int x=a;x<=116;x++){
   nodes++;
   U l=miss[0][x],r=miss[1][x];
   int bound=(__builtin_popcountll(l)+__builtin_popcountll(r))/3;
   B suffix=all&-bit(x+1);
   B good=0;
   // Any completing triple misses each sampled pair at most once in total.
   // Designate one of its columns with at most floor(sample size / 3) misses.
#ifdef __AVX512VPOPCNTDQ__
   for(int i=x/8*8;i<120;i+=8){
    auto p=_mm512_popcnt_epi64(_mm512_and_si512(_mm512_set1_epi64(l),_mm512_load_si512(miss[0]+i)));
    auto q=_mm512_popcnt_epi64(_mm512_and_si512(_mm512_set1_epi64(r),_mm512_load_si512(miss[1]+i)));
    good|=B(_mm512_cmple_epi64_mask(_mm512_add_epi64(p,q),_mm512_set1_epi64(bound)))<<i;
   }
#else
   for(int i=x+1;i<120;i++){
    if(__builtin_popcountll(l&miss[0][i])+__builtin_popcountll(r&miss[1][i])<=bound)
     good|=bit(i);
   }
#endif
   good&=suffix;
   for(;good;good&=good-1){
    int y=first(good);
    // Both remaining columns must distinguish every pair missed by y.
    B partners=suffix^bit(y);
    U u=l&miss[0][y],v=r&miss[1][y];
    while(u){partners&=diffp[z[5][__builtin_ctzll(u)]];u&=u-1;}
    while(v){partners&=diffp[z[5][64+__builtin_ctzll(v)]];v&=v-1;}
    for(;partners;){
     int b=first(partners); partners&=partners-1;
     if(!partners)break;
     B last=partners;
     // The larger partner must also cover all sampled pairs missed by b.
     if((l&miss[0][b])|(r&miss[1][b])){
      U f=l&miss[0][b],g=r&miss[1][b];
      while(f){last&=diffp[z[5][__builtin_ctzll(f)]];f&=f-1;}
      while(g){last&=diffp[z[5][64+__builtin_ctzll(g)]];g&=g-1;}
     }
     if(!last)continue;
     triples++;
     B t=bit(x)|bit(y)|bit(b);
     // Pairs hit once by the first five still require a distinction.
     for(int j=0;j<h&&last;j++)if(!(diffp[o[5][j]]&t))last&=diffp[o[5][j]];
     for(;last;last&=last-1){
      tests++;
      B set=prefix|t|bit(first(last));
      // Check every original constraint, including any outside the sample.
      bool ok=true;
      for(auto d:diffp){B f=d&set;if(!(f&(f-1))){ok=false;break;}}
      if(ok){
       found++;
       #pragma omp critical
       {printf("WITNESS");for(int i=0;i<120;i++)if(set&bit(i))printf(" %d",deg[i]);puts("");fflush(stdout);}
      }
     }
    }
   }
  }
 }
 void dfs(int k,B prefix,int n,int h,int a){
  if(k==5){finish(prefix,n,h,a);return;}
  for(int i=a;i<=120-9+k;i++){
   B b=bit(i);
   int nn=0,hh=0;
   for(int j=0;j<n;j++){int p=z[k][j];if(diffp[p]&b)o[k+1][hh++]=p;else z[k+1][nn++]=p;}
   for(int j=0;j<h;j++){int p=o[k][j];o[k+1][hh]=p;hh+=!(diffp[p]&b);}
   dfs(k+1,prefix|b,nn,hh,i+1);
  }
 }
};
int main(int argc,char**argv){
 string m[64];for(auto &r:m)if(!(cin>>r)||r.size()!=128)return 1;
 for(int i=0;i<120;i++)deg[i]=i+1;
 int p=0;
 for(int i=0;i<64;i++)for(int j=i+1;j<64;j++,p++)
 for(int k=0;k<120;k++)if(m[i][deg[k]]!=m[j][deg[k]])diffp[p]|=bit(k);
 int start=argc>1?atoi(argv[1]):0,end=argc>2?atoi(argv[2]):112;
 double time=omp_get_wtime();
 #pragma omp parallel for schedule(dynamic)
 for(int i=start;i<end;i++){
  Task t;int n=0,h=0;
  for(int j=0;j<2016;j++)if(diffp[j]&bit(i))t.o[1][h++]=j;else t.z[1][n++]=j;
  t.dfs(1,bit(i),n,h,i+1);
  #pragma omp critical
  {printf("%d %llu %llu %llu %llu\n",i+1,t.nodes,t.triples,t.tests,t.found);fflush(stdout);fprintf(stderr,"%d %.2f\n",i+1,omp_get_wtime()-time);}
 }
}
