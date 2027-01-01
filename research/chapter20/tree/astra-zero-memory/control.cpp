// Independent of the automaton. Use full integral ghost steps, including
// the last two positions that the fast breadth-first census special-cases.
#define main atlas_long_main
#include "../replay/long.cpp"
#undef main

int main(int argc, char **argv) {
    assert(argc == 3 && sizeof(I) == 8);
    Q[0]=1;
    for(int i=1;i<30;++i) Q[i]=3*Q[i-1];
    string seed=argv[1], word=argv[2], digits=seed+word;
    N=int(digits.size())+1;
    // Even at twice this K, M^2 * 2K fits the 128-bit packing.
    // Q is indexed only through 28. Both M and 3*M fit unsigned long.
    assert(N<=27);
    M=Q[N+1];
    K=65536;
    for(int place=0;place<2;++place) {
        auto h=start(place);
        for(int i=1;i<=N;++i) {
            if(i>int(seed.size())) {
                int j=0;
                while(j<K && h[i][j]%Q[i+1]==0) ++j;
                assert(j<K && h[i][j]%Q[i]==0);
                printf("%d%c",(place+1)*j,i==N?'\n':' ');
            }
            if(i<N) {
                int x=digits[i-1]-'0';
                assert(0<=x && x<=2);
                h=step(h,i,x);
            }
        }
    }
}
