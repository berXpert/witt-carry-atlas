// Seven distinct degrees protecting the five-digit flag with one pivot fixed.
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <vector>
#ifdef NDEBUG
#error Keep assertions enabled
#endif

using U=uint64_t;
constexpr int L=484,K=716,N=13502,B=(N+63)/64,M=K/64+1,stop=L-2;
using Mask=std::array<U,M>;
int A[243][729],label[243],pivot;
U hit[K+1][B];
Mask covers[N],eligible[K+1];
int tied,width;
long long quads,nonempty,branches;

void init(){
    for(int i=0;i<243;i++){
        assert(scanf("%d",&label[i])==1);
        for(int &x:A[i]) assert(scanf("%d",&x)==1 && x>=0 && x<=2);
    }
    assert(pivot==484 || pivot==644 || pivot==696 || pivot==712 || pivot==716);
    // For high pivots use the two-high exclusion. With 484 allow either last type.
    int end=pivot==L ? K : L;
    width=end/64+1;
    std::vector<std::array<int,4>> order;
    for(int i=0;i<243;i++) for(int j=0;j<i;j++) if(label[i]!=label[j]){
        int count=0;
        for(int k=1;k<=end;k++) count+=A[i][k]!=A[j][k];
        order.push_back({A[i][pivot]!=A[j][pivot],count,i,j});
    }
    assert(order.size()==N);
    std::sort(order.begin(),order.end());
    for(int k=0;k<N;k++){
        auto [early,n,i,j]=order[k];
        if(!early) tied++;
        for(int d=0;d<729;d++) if(A[i][d]!=A[j][d]){
            assert(d>0 && d<=K);
            hit[d][k/64]|=U(1)<<(k%64);
            covers[k][d/64]|=U(1)<<(d%64);
        }
    }
    for(int d=1;d<=end;d++) for(int e=d+1;e<=end;e++)
        if(e!=pivot) eligible[d][e/64]|=U(1)<<(e%64);
}

void finish(int a,int b,int c,int d,Mask partners){
    nonempty++;
    U single[B];
    for(int j=0;j<B;j++){
        U z=~U(0),o=0;
        for(int t:{pivot,a,b,c,d}){
            o=(o&~hit[t][j])|(z&hit[t][j]);
            z&=~hit[t][j];
        }
        single[j]=o;
    }
    for(int i=d/64;i<width;i++) for(U t=partners[i];t;t&=t-1){
        int f=64*i+__builtin_ctzll(t);
        Mask last=eligible[f];
        for(int k=i;k<width;k++) last[k]&=partners[k];
        branches++;
        for(int j=0;j<B;j++){
            for(U v=single[j]&~hit[f][j];v;v&=v-1){
                int p=64*j+__builtin_ctzll(v);
                U any=0;
                for(int k=i;k<width;k++) any|=(last[k]&=covers[p][k]);
                if(!any) goto next;
            }
        }
        for(int k=i;k<width;k++) if(last[k]){
            printf("witness %d %d %d %d %d %d %d\n",pivot,a,b,c,d,f,k*64+__builtin_ctzll(last[k]));
            exit(1);
        }
        next:;
    }
}

template<int W> void search(int part,int parts){
    assert(width==W);
    for(int a=1+part;a<=stop-3;a+=parts) for(int b=a+1;b<=stop-2;b++)
        for(int c=b+1;c<=stop-1;c++){
            U remain[B];
            int blocks=(tied+63)/64;
            for(int j=0;j<blocks;j++) remain[j]=~(hit[a][j]|hit[b][j]|hit[c][j]|hit[pivot][j]);
            if(tied%64) remain[blocks-1]&=(U(1)<<(tied%64))-1;
            for(int d=c+1;d<=stop;d++){
                quads++;
                Mask ok=eligible[d];
                for(int j=0;j<blocks;j++){
                    for(U v=remain[j]&~hit[d][j];v;v&=v-1){
                        int p=64*j+__builtin_ctzll(v);
                        U any=0;
                        for(int k=0;k<W;k++) any|=(ok[k]&=covers[p][k]);
                        if(!any) goto next;
                    }
                }
                finish(a,b,c,d,ok);
                next:;
            }
        }
}

int main(int argc,char**argv){
    assert(argc==4);
    pivot=atoi(argv[1]);
    int part=atoi(argv[2]),parts=atoi(argv[3]);
    assert(part>=0 && part<parts);
    init();
    if(pivot==L) search<M>(part,parts);
    else search<L/64+1>(part,parts);
    printf("%d %d %d %lld %lld %lld\n",pivot,part,tied,quads,nonempty,branches);
}
