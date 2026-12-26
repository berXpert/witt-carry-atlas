// Enumerate cross-gap pairs within three erasures. Repartition for a second check.
#include <cassert>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <string>
#include <unordered_map>
#include <vector>
#include <cstdlib>
using namespace std;
int main(int argc, char** argv) {
    assert(argc==2);
    const int N=531441, K=989, width=stoi(argv[1]);
    assert(width==1 || width==7);
    ifstream f("atlas12");
    vector<string> a(N);
    vector<int> gap(N);
    for(int i=0; i<N; i++){
        int x,y,p,q;
        f>>x>>y>>p>>q;
        assert(f);
        gap[i]=abs(p-q);
        cin>>a[i];
        assert(a[i].size()==1150);
    }
    for(int b=0;b<4;b++){
        unordered_multimap<uint64_t,int> h;
        h.reserve(N);
        for(int i=0;i<N;i++){
            uint64_t key=0;
            for(int k=0;k<K;k++) if((k/width)%4==b) key=key*1000003+a[i][k];
            auto [u,v]=h.equal_range(key);
            for(;u!=v;++u){
                int j=u->second,d=0,mask=0;
                if(gap[i]==gap[j]) continue;
                for(int k=0;k<K;k++) if(a[i][k]!=a[j][k]){
                    mask|=1<<((k/width)%4);
                    if(++d>3)break;
                }
                // Emit only in the first group on which the rows actually agree.
                if(d<=3 && __builtin_ctz(~unsigned(mask))==b) cout<<j<<" "<<i<<" "<<d<<"\n";
            }
            h.emplace(key,i);
        }
    }
}
