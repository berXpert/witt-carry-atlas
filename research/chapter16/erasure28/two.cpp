// Search for a seven-set protecting opposite labels, reserving exactly two high slots.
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
long long tests, pairs;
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
// Both high degrees must separate every pair tied on the five lows.
void test(int a,int b,int c,int d,int e,const U *zero){
    Mask partners=high;
    for(int j=1;j<N;j++)
        for(U x=zero[j]&~hit[d][j]&~hit[e][j];x;x&=x-1)
            if(!filter(partners,64*j+__builtin_ctzll(x))) return;
    tests++;
    for(int j=0;j<M;j++)
        for(U v=partners[j];v;v&=v-1){
            int f=L+1+64*j+__builtin_ctzll(v);
            drop(partners,f);
            finish(a,b,c,d,e,f,partners);
        }
}
using Wide=__uint128_t;
Wide sibling[L+1];
int main(int argc,char**argv){
    assert(argc==3);
    int part=atoi(argv[1]), parts=atoi(argv[2]);
    assert(part>=0 && part<parts);
    inputs();
    const Wide all=(Wide(1)<<86)-1;
    for(int d=1;d<=L;d++) sibling[d]=(hit[d][0]|(Wide(hit[d][1])<<64))&all;
    long long four=0,five=0;
    for(int a=1+part;a<=L-4;a+=parts) for(int b=a+1;b<=L-3;b++)
        for(int c=b+1;c<=L-2;c++){
            Wide x=sibling[a],y=sibling[b],z=sibling[c];
            Wide none=all&~(x|y|z),few=all&~((x&y)|(x&z)|(y&z));
            U zero[N];
            for(int j=0;j<N;j++) zero[j]=~(hit[a][j]|hit[b][j]|hit[c][j]);
            zero[N-1]&=(U(1)<<(P%64))-1;
            for(int d=c+1;d<L;d++){
                if(none&~sibling[d]) continue;
                four++;
                Wide need=none|(few&~sibling[d]);
                for(int e=d+1;e<=L;e++){
                    if(need&~sibling[e]) continue;
                    five++;
                    test(a,b,c,d,e,zero);
                }
            }
        }
    printf("%d %lld %lld %lld %lld\n",part,four,five,tests,pairs);
}
