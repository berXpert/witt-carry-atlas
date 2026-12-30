// Exhaust six distinct readings in increasing degree order.
#include <cassert>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#ifdef NDEBUG
#error "Run with assertions enabled"
#endif
using U = uint64_t;
constexpr int K=716, L=484, P=13502, N=(P+63)/64, M=K/64+1;
U hit[K+1][N], col[P][M], same[2];
int label[243], A[243][729];
long long triples=0, quads=0, singles=0;
void inputs(){
    for(int i=0;i<243;i++){
        assert(scanf("%d",&label[i])==1);
        for(int &x:A[i]) assert(scanf("%d",&x)==1);
    }
    // Put opposite labels with a common four-digit prefix first.
    int n=0;
    for(int phase=0;phase<2;phase++){
        for(int i=0;i<243;i++) for(int j=0;j<i;j++){
            if(label[i]==label[j] || (i/3!=j/3)!=phase) continue;
            assert(n<P);
            if(!phase) {
                assert(n<128);
                same[n/64]|=U(1)<<(n%64);
            }
            for(int d=0;d<729;d++) if(A[i][d]!=A[j][d]){
                assert(d>0 && d<=K && (phase || d<=L));
                hit[d][n/64]|=U(1)<<(n%64);
                col[n][d/64]|=U(1)<<(d%64);
            }
            n++;
        }
        if(!phase) assert(n==86);
    }
    assert(n==P);
}

template<int End>
inline int options(int d,const U* rem){
    if(d>=End) return 0;
    const int start=(d+1)/64, last=End/64;
    U ok[M]={};
    for(int k=start;k<=last;k++) ok[k]=~U(0);
    ok[start]<<=(d+1)%64;
    ok[last]&=(U(1)<<(End%64+1))-1;
    for(int j=0;j<N;j++){
        for(U x=rem[j]&~hit[d][j];x;x&=x-1){
            int idx=64*j+__builtin_ctzll(x);
            assert(idx<P);
            U any=0;
            for(int k=start;k<=last;k++) any|=(ok[k]&=col[idx][k]);
            if(!any) return 0;
        }
    }
    int count=0;
    for(U w:ok) count+=__builtin_popcountll(w);
    return count;
}

int main(int argc,char**argv){
    assert(argc==3);
    int part=atoi(argv[1]), parts=atoi(argv[2]);
    assert(part>=0 && part<parts);
    inputs();
    // Positive control. The final pivot 716 completes the other four.
    U control[N];
    for(int j=0;j<N;j++) control[j]=~(hit[484][j]|hit[644][j]|hit[696][j]);
    control[N-1]&=(U(1)<<(P%64))-1;
    assert(options<K>(712,control)>0);
    for(int a=1+part;a<=L;a+=parts) {
        for(int b=a+1;b<=K-4;b++) for(int c=b+1;c<=K-3;c++){
            bool canHigh=true;
            for(int j=0;j<2;j++){
                U u=hit[a][j],v=hit[b][j],w=hit[c][j];
                if(same[j]&~((u&v)|(v&w)|(u&w))) canHigh=false;
            }
            if(c>=L && !canHigh) continue;
            triples++;
            U rem[N];
            for(int j=0;j<N;j++) rem[j]=~(hit[a][j]|hit[b][j]|hit[c][j]);
            if(P%64) rem[N-1]&=(U(1)<<(P%64))-1;
            const int end=canHigh?K-2:L;
            quads+=end-c;
            for(int d=c+1;d<=end;d++){
                // Each of the last two readings must separate every
                // pair still equal. A common prefix forces both low.
                bool low=(rem[0]&same[0]&~hit[d][0]) || (rem[1]&same[1]&~hit[d][1]);
                int count=low ? options<L>(d,rem) : options<K>(d,rem);
                assert(count<2);
                singles+=count;
            }
        }
    }
    printf("%d %lld %lld %lld\n",part,triples,quads,singles);
}
