// Minimum over all different input words of gained minus lost separations.
#include <cstdint>
#include <algorithm>
extern "C" int margin(const uint64_t* g,int n,int a,int b){
    int best=64*a;
    for(int i=1;i<n;i++){
        auto x=g+i*(a+b);
        for(int j=0;j<i;j++){
            auto y=g+j*(a+b);
            int d=0;
            for(int k=0;k<a;k++)d+=__builtin_popcountll(x[k]^y[k]);
            if(d>best+64*b)continue;
            for(int k=a;k<a+b;k++)d-=__builtin_popcountll(x[k]^y[k]);
            best=std::min(best,d);
        }
    }
    return best;
}
