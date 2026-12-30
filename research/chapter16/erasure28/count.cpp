#include <cstdio>
#include <cassert>
#include <cstdint>
#ifdef NDEBUG
#error "Keep assertions enabled"
#endif
using Wide=__uint128_t;
Wide sibling[485];
constexpr Wide all=(Wide(1)<<86)-1;
// Independent count, with 86 sibling masks of eligible fifth degrees.
// Count all fifth positions by blocks of 64 rather than looping through them.
using U=uint64_t;
U allow[86][8];
void count(unsigned part){
    long long four=0,five=0;
    for(int a=part+1;a<=480;a+=2)
    for(int b=a+1;b<=481;b++)
    for(int c=b+1;c<=482;c++){
        Wide x=sibling[a],y=sibling[b],z=sibling[c];
        Wide none=all&~(x|y|z),few=all&~((x&y)|(x&z)|(y&z));
        for(int d=c+1;d<=483;d++){
            if(none&~sibling[d]) continue;
            four++;
            Wide need=none|(few&~sibling[d]);
            // Bit x represents degree x+1. Keep only d+1 through 484.
            // For each pair still needing a hit, intersect its allowed bits.
            int s=d/64;
            U keep[8];
            for(int i=s;i<8;i++)keep[i]=~U(0);
            keep[s]<<=d%64;
            keep[7]&=(U(1)<<36)-1;
            for(int p=0;p<2;p++)
                for(U v=U(need>>(64*p));v;v&=v-1){
                    int t=64*p+__builtin_ctzll(v);
                    for(int j=s;j<8;j++)keep[j]&=allow[t][j];
                }
            for(int i=s;i<8;i++)five+=__builtin_popcountll(keep[i]);
        }
    }
    printf("%d %lld %lld\n",part,four,five);
}
int main(){
    int l[243],A[243][729];
    for(int i=0;i<243;i++){
        assert(scanf("%d",&l[i])==1);
        for(int &x:A[i])assert(scanf("%d",&x)==1);
    }
    int t=0;
    for(int i=0;i<243;i++)for(int j=i/3*3;j<i;j++)if(l[i]!=l[j]){
        assert(t<86);
        for(int x=0;x<484;x++)if(A[i][x+1]!=A[j][x+1]){
            allow[t][x/64]|=U(1)<<(x%64);
            sibling[x+1]|=Wide(1)<<t;
        }
        t++;
    }
    assert(t==86);
    count(0);count(1);
}
