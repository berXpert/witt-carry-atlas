// Four power residue symbols in the field of the split prime.
// The two coordinates correspond to T and iT.
#include <array>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <thread>
#include <vector>
using namespace std;
using U = uint64_t;
using V = __uint128_t;
#if defined(LEVEL_TEN)
constexpr U p = 2133912762001ULL, i = 1600433065751ULL, limit = 59049;
constexpr int jobs = 8;
#elif defined(LEVEL_NINE)
constexpr U p = 27894039013ULL, i = 27893802818ULL, limit = 19683;
constexpr int jobs = 8;
#else
constexpr U p = 26344908181ULL, i = 26344238955ULL, limit = 6561;
constexpr int jobs = 4;
#endif
constexpr U r64 = (V(1) << 64) % p;

// A block sums at most 17 products below p^2. This also covers
// single products with unreduced operands (each below 3p).
constexpr V blockBound = V(17)*p*p;
static_assert((blockBound >> 64)*r64 + p < (V(1)<<64));
U reduce87(V z) {
    return (U(z) % p + U(z >> 64) * r64) % p;
}
U mul(U a,U b) { return reduce87(V(a)*b); }
U power(U a,U n) {
    U y=1;
    while(n) { if(n&1) y=mul(y,a); a=mul(a,a); n>>=1; }
    return y;
}

struct Point { U x,y; };
array<array<U,129>,4> poly{};
vector<Point> table;
vector<int> weights[2];
U m,n;
using Results = array<U,5>;
array<Results,jobs> result;

void worker(int j) {
    vector<U> bucket(4*m,1);
    U count=0;
    vector<U> inverse(n/2+1,1);
    for (U a=j+1; a<=n/2; a+=jobs) {
        // Invert all nonzero x-coordinate differences in this row at once.
        for(U b=1;b<=n/2;++b)
            inverse[b]=mul(inverse[b-1],table[a].x+table[b].x);
        U q=power(inverse[n/2],p-2);
        assert(q);
        for(U b=n/2;b>0;--b) {
            inverse[b]=mul(q,inverse[b-1]);
            q=mul(q,table[a].x+table[b].x);
        }
        assert(q==1);
        for (U b=0; b<=n/2; ++b) {
            U t=(a*a+b*b)%n;
            if (t%3==0) continue;
            ++count;
            auto [x,y]=table[a];
            if (b) {
                auto [u,v]=table[b];
                u=p-u;
                v=mul(v,i);
                assert(x!=u);
                U s=mul(v+p-y,p-inverse[b]);
                U w=(mul(s,s)+2*p-x-u)%p;
                y=(mul(s,x+p-w)+p-y)%p;
                x=w;
            }
            // Simultaneous evaluation at x and -x, split by parity.
            U baby[17]={1};
            U z=mul(x,x);
            for(int l=1;l<=16;++l) baby[l]=mul(z,baby[l-1]);
            U c[4];
            for(int h=0;h<4;++h) {
                U acc=poly[h][128];
                for (int block=7;block>=0;--block) {
                    V sum=V(acc)*baby[16];
                    for (int l=0;l<16;++l)
                        sum+=V(poly[h][16*block+l])*baby[l];
                    acc=reduce87(sum);
                }
                c[h]=acc;
            }
            c[1]=mul(x,c[1]); c[3]=mul(x,c[3]);
            U top=(c[0]+c[1])%p, bot=mul(y,c[2]+c[3]);
            U neg=(c[0]+p-c[1])%p, inv=mul(mul(i,y),c[2]+p-c[3]);
            // Opposite buckets implement division after the final residue
            // exponent. Every denominator is nonzero by disjoint reduction.
            U h=top+bot, hd=top+p-bot, h2=neg+inv, h2d=neg+p-inv;
            assert(h%p && hd%p && h2%p && h2d%p);
            // For i*(a+ib) the coordinates are (-b,a).
            for(int l=0;l<2;++l) {
                U wa=a*weights[l][t]%m, wb=b*weights[l][t]%m;
                auto put=[&](U k,U w,U v,U d) {
                    if (!w) return;
                    U *row=bucket.data()+(2*l+k)*m;
                    row[w]=mul(row[w],v);
                    row[m-w]=mul(row[m-w],d);
                };
                put(0,wa,h,hd); put(1,wb,h,hd);
                put(0,(m-wb)%m,h2,h2d); put(1,wa,h2,h2d);
            }
        }
    }
    for(int k=0;k<4;++k) {
        U z=1;
        for(U w=1;w<m;++w) z=mul(z,power(bucket[k*m+w],w));
        result[j][k]=power(z,(p-1)/m);
    }
    result[j][4]=count;
}

int main() {
    cin>>m; n=3*m;
    assert(m>=3 && m<=limit && limit%m==0 && mul(i,i)==p-1);
    for(int h=0;h<2;++h) for(int k=0;k<=256;++k)
        cin>>poly[2*h+k%2][k/2];
    table.resize(n/2+1);
    for(U a=1;a<=n/2;++a) {
        auto &[x,y]=table[a];
        cin>>x>>y;
        assert(mul(y,y)==mul(x,mul(x,x)+p-1156));
    }
    for(auto &w:weights) {
        w.resize(n);
        for(auto &u:w) cin>>u;
    }
    assert(cin);
    array<thread,jobs> threads;
    for(int j=0;j<jobs;++j) threads[j]=thread(worker,j);
    for(auto &t:threads)t.join();
    Results out{1,1,1,1,0};
    for(auto &row:result) {
        for(int k=0;k<4;++k)out[k]=mul(out[k],row[k]);
        out[4]+=row[4];
    }
    assert(out[4]==2*m*m);
    for(U v:out) cout<<v<<" ";
    cout<<"\n";
}
