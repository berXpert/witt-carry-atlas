// Reserve three balanced degrees. Every completion must protect the flag.
#include <array>
#include <cassert>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <vector>
#ifdef NDEBUG
#error "Keep assertions enabled"
#endif
using U=uint64_t;
constexpr int K=716, P=13502, N=(P+63)/64, M=K/64+1;
using Mask=std::array<U,M>;
U hit[K+1][N];
Mask allow[P], full;
int label[243], A[243][729];
std::vector<int> balanced;
long long blocks, trials, tests;
void inputs(){
    for(int i=0;i<243;i++){
        assert(scanf("%d",&label[i])==1);
        for(int &x:A[i]) assert(scanf("%d",&x)==1 && 0<=x && x<3);
    }
    for(int d=1;d<=K;d++){
        int count[3]={};
        for(auto &row:A) count[row[d]]++;
        if(count[0]==81 && count[1]==81) balanced.push_back(d);
        full[d/64]|=U(1)<<(d%64);
    }
    assert(balanced.size()==58);
    int n=0;
    for(int phase=0;phase<2;phase++)
        for(int i=0;i<243;i++) for(int j=0;j<i;j++){
            if(label[i]==label[j] || (i/3!=j/3)!=phase) continue;
            assert(n<P);
            for(int d=0;d<729;d++) if(A[i][d]!=A[j][d]){
                assert(d>0 && d<=K);
                hit[d][n/64]|=U(1)<<(n%64);
                allow[n][d/64]|=U(1)<<(d%64);
            }
            n++;
        }
    assert(n==P);
}
inline void drop(Mask &m,int d){ m[d/64]&=~(U(1)<<(d%64)); }
inline bool filter(Mask &m,int n,int first){
    assert(n<P);
    U keep=0;
    for(int j=first;j<M;j++) keep|=(m[j]&=allow[n][j]);
    return keep!=0;
}
void test(int a,int b,int c,int d){
    blocks++;
    Mask avail=full;
    U zero[N],one[N];
    for(int t:{a,b,c,d}) drop(avail,t);
    for(int j=0;j<N;j++){
        U z=~U(0),o=0;
        if(j==N-1) z=(U(1)<<(P%64))-1;
        for(int t:{a,b,c,d}){
            o=(o&~hit[t][j])|(z&hit[t][j]);
            z&=~hit[t][j];
        }
        zero[j]=z; one[j]=o;
    }
    for(int i=1;i<d;i++) drop(avail,i);
    for(int e=d+1;e<K-1;e++){
        if(e==a || e==b || e==c || e==d) continue;
        drop(avail,e);
        trials++;
        Mask partners=avail;
        for(int j=0;j<N;j++){
            for(U x=zero[j]&~hit[e][j];x;x&=x-1)
                if(!filter(partners,64*j+__builtin_ctzll(x),e/64)) goto next;
        }
        tests++;
        for(int k=e/64;k<M;k++)
            for(U v=partners[k];v;v&=v-1){
                int f=64*k+__builtin_ctzll(v);
                drop(partners,f);
                Mask last=partners;
                for(int j=0;j<N;j++){
                    U single=(zero[j]&hit[e][j])|(one[j]&~hit[e][j]);
                    for(U x=single&~hit[f][j];x;x&=x-1)
                        if(!filter(last,64*j+__builtin_ctzll(x),k)) goto skip;
                }
                for(int i=k;i<M;i++) if(last[i]){
                    printf("witness %d %d %d %d %d %d %d\n",a,b,c,d,e,f,i*64+__builtin_ctzll(last[i]));
                    exit(1);
                }
                skip:;
            }
        next:;
    }
}
int main(int argc,char**argv){
    assert(argc==3);
    int part=atoi(argv[1]), parts=atoi(argv[2]);
    assert(part>=0 && part<parts);
    inputs();
    int n=balanced.size();
    for(int a=part;a<n;a+=parts) for(int b=a+1;b<n;b++)
        for(int c=b+1;c<n;c++) for(int d=1;d<=K-3;d++)
            if(d!=balanced[a] && d!=balanced[b] && d!=balanced[c])
                test(balanced[a],balanced[b],balanced[c],d);
    printf("%d %lld %lld %lld\n",part,blocks,trials,tests);
}
