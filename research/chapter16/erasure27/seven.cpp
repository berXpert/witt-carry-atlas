// Search for a seven-set protecting opposite labels, reserving three high slots.
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <vector>
#ifdef NDEBUG
#error "Keep assertions enabled"
#endif
using U = uint64_t;
constexpr int K=716, L=484, P=13502, N=(P+63)/64, H=K-L, M=(H+63)/64;
using Mask = std::array<U,M>;
U hit[K+1][N], same[2];
Mask allow[P], high;
int label[243], A[243][729];
long long blocks[5], tests, pairs;
void inputs(){
    for(int i=0;i<243;i++){
        assert(scanf("%d",&label[i])==1);
        for(int &x:A[i]) assert(scanf("%d",&x)==1 && 0<=x && x<3);
    }
    // Order pairs by increasing number of high separators.
    std::vector<std::array<int,3>> order;
    for(int i=0;i<243;i++) for(int j=0;j<i;j++) if(label[i]!=label[j]){
        int count=0;
        for(int d=L+1;d<=K;d++) count+=A[i][d]!=A[j][d];
        assert((count==0)==(i/3==j/3));
        order.push_back({count,i,j});
    }
    assert(order.size()==P);
    std::sort(order.begin(),order.end());
    for(int n=0;n<P;n++){
        auto [count,i,j]=order[n];
        assert((count==0)==(n<86));
        if(!count) same[n/64]|=U(1)<<(n%64);
        for(int d=0;d<729;d++) if(A[i][d]!=A[j][d]){
            assert(d>0 && d<=K);
            hit[d][n/64]|=U(1)<<(n%64);
            if(d>L){
                int bit=d-L-1;
                allow[n][bit/64]|=U(1)<<(bit%64);
                high[bit/64]|=U(1)<<(bit%64);
            }
        }
    }
}
inline void drop(Mask &m,int d){
    if(d>L){ int i=d-L-1; m[i/64]&=~(U(1)<<(i%64)); }
}
inline bool filter(Mask &m,int n){
    assert(n<P);
    U keep=0;
    for(int j=0;j<M;j++) keep|=(m[j]&=allow[n][j]);
    return keep!=0;
}
// Every remaining zero pair needs both last columns. Each remaining
// single needs the seventh when the sixth fails to distinguish it.
void finish(int a,int b,int c,int d,int e,int f,Mask last){
    pairs++;
    drop(last,f);
    for(int j=0;j<N;j++){
        U z=~U(0),o=0;
        if(j==N-1) z=(U(1)<<(P%64))-1;
        for(int t:{a,b,c,d,e,f}){
            o=(o&~hit[t][j])|(z&hit[t][j]);
            z&=~hit[t][j];
        }
        if(z) return;
        for(;o;o&=o-1) if(!filter(last,64*j+__builtin_ctzll(o))) return;
    }
    for(int g=L+1;g<=K;g++){
        int i=g-L-1;
        if(last[i/64]>>(i%64)&1){
            printf("witness %d %d %d %d %d %d %d\n",a,b,c,d,e,f,g);
            exit(1);
        }
    }
}
void test(int a,int b,int c,int d){
    blocks[2+(c<=L)+(d<=L)]++;
    Mask avail=high;
    drop(avail,c); drop(avail,d);
    // Let e be the least reserved degree. Both larger partners
    // must separate every pair missed by all five.
    U missed[N];
    for(int j=0;j<N;j++) missed[j]=~(hit[a][j]|hit[b][j]|hit[c][j]|hit[d][j]);
    missed[N-1]&=(U(1)<<(P%64))-1;
    for(int e=L+1;e<K-1;e++){
        if(e==c || e==d) continue;
        drop(avail,e);
        Mask partners=avail;
        for(int j=0;j<N;j++){
            for(U x=missed[j]&~hit[e][j];x;x&=x-1)
                if(!filter(partners,64*j+__builtin_ctzll(x))) goto next;
        }
        tests++;
        for(int j=0;j<M;j++)
            for(U v=partners[j];v;v&=v-1){
                int f=L+1+64*j+__builtin_ctzll(v);
                drop(partners,f);
                finish(a,b,c,d,e,f,partners);
            }
        next:;
    }
}
int main(int argc,char**argv){
    assert(argc==3);
    int part=atoi(argv[1]), parts=atoi(argv[2]);
    assert(part>=0 && part<parts);
    inputs();
    for(int a=1+part;a<L;a+=parts) for(int b=a+1;b<=L;b++)
        for(int c=b+1;c<K;c++){
            U need[2];
            bool possible=true;
            for(int j=0;j<2;j++){
                U x=hit[a][j],y=hit[b][j],z=hit[c][j];
                if(same[j]&~(x|y|z)) possible=false;
                need[j]=same[j]&~((x&y)|(y&z)|(x&z));
            }
            if(possible) for(int d=c+1;d<=K;d++)
                if(!(need[0]&~hit[d][0]) && !(need[1]&~hit[d][1])) test(a,b,c,d);
        }
    printf("%d %lld %lld %lld %lld %lld\n",part,blocks[2],blocks[3],blocks[4],tests,pairs);
}
