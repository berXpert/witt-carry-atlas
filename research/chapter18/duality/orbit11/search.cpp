// Input: four completed moment matrices, constraints and residual supports.
#include <algorithm>
#include <array>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <vector>
using namespace std;
using Byte = unsigned char;
using Mask = array<uint64_t, 5>;
constexpr int D=324;
Byte gram[4][D][D], constraints[8][D];
int slots[13], limit;
long long tested[4], solutions;
vector<Mask> need;
vector<vector<uint64_t>> miss;

// The low/high planes encode values 1/2. Eliminate by adding
// or subtracting a pivot row, keeping the nonzero bit planes disjoint.
struct Row {
    unsigned a=0, b=0;
    void set(int j, int x) {
        a |= unsigned(x==1)<<j;
        b |= unsigned(x==2)<<j;
    }
    void add(Row y) {
        unsigned z=~(a|b), w=~(y.a|y.b);
        unsigned x=(z&y.a)|(a&w)|(b&y.b);
        b=(z&y.b)|(b&w)|(a&y.a);
        a=x;
    }
};

bool excessive(int w, int n) {
    Row basis[21]{};
    int rank=0;
    for(int i=0;i<n+8;i++) {
        Row x;
        if(i<8) {
            for(int j=0;j<n;j++) x.set(j,constraints[i][slots[j]]);
        } else {
            int k=slots[i-8];
            for(int j=0;j<n;j++) x.set(j,gram[w][k][slots[j]]);
            for(int j=0;j<8;j++) x.set(j+n,constraints[j][k]);
        }
        while(x.a|x.b) {
            int j=__builtin_ctz(x.a|x.b);
            if(x.b>>j&1) swap(x.a,x.b);
            Row p=basis[j];
            if(!(p.a|p.b)) {
                basis[j]=x;
                if(++rank>2*(limit-5)) return true;
                break;
            }
            x.add({p.b,p.a});
        }
    }
    return false;
}

void visit(int n, Mask available, const vector<uint64_t>& left) {
    size_t k=0;
    while(k<left.size() && !left[k]) k++;
    if(n==limit && k<left.size()) return;
    if(n==limit || (limit>=12 && n>=limit-2)) {
        for(int w=0;w<4;w++) {
            tested[w]++;
            if(excessive(w,n)) return;
        }
    }
    if(n==limit) {
        solutions++;
        for(int j=0;j<n;j++) fprintf(stderr,"%d ",slots[j]);
        fprintf(stderr,"\n");
        return;
    }
    // Branch on the first unmet comparison. If covered, try all extensions.
    auto choices=k==left.size()?available:need[64*k+__builtin_ctzll(left[k])];
    if(n+1==limit) {
        for(size_t i=k;i<left.size();i++) {
            for(auto u=left[i];u;u&=u-1) {
                const auto& row=need[64*i+__builtin_ctzll(u)];
                uint64_t any=0;
                for(int h=0;h<5;h++) any|=(choices[h]&=row[h]&available[h]);
                if(!any) return;
            }
        }
    }
    vector<uint64_t> next(left.size());
    for(int h=4;h>=0;h--) {
        for(auto u=available[h]&choices[h];u;) {
            int b=63-__builtin_clzll(u);
            u^=1ULL<<b;
            available[h]^=1ULL<<b;
            int j=64*h+b;
            slots[n]=j;
            for(size_t i=k;i<left.size();i++) next[i]=left[i]&miss[j][i];
            visit(n+1,available,next);
        }
    }
}

void readbytes(void* p,size_t n) {
    if(fread(p,1,n,stdin)!=n) abort();
}

int main() {
    readbytes(gram,sizeof gram);
    readbytes(constraints,sizeof constraints);
    int m;
    while((m=getchar())!=EOF) {
        int count;
        readbytes(&count,4);
        for(int i=0;i<m;i++) slots[i]=316+getchar();
        need.resize(count);
        readbytes(need.data(),sizeof(Mask)*count);
        vector<uint64_t> left((count+63)/64);
        miss.assign(316,vector<uint64_t>(left.size()));
        for(int i=0;i<count;i++) {
            left[i/64]|=1ULL<<(i%64);
            for(int j=0;j<316;j++)
                if(!(need[i][j/64]>>(j%64)&1)) miss[j][i/64]|=1ULL<<(i%64);
        }
        Mask available{};
        for(int j=0;j<316;j++) available[j/64]|=1ULL<<(j%64);
        for(limit=11;limit<=13;limit++) {
            fill_n(tested,4,0);
            solutions=0;
            visit(m,available,left);
            for(int w=0;w<4;w++) printf("%lld ",tested[w]);
            printf("%lld\n",solutions);
        }
    }
}
