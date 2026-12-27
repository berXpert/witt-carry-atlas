#include "../depth/walk.hpp"

constexpr int s = SCALE, h = s == 18 ? 26 : 4*s/3;
constexpr int endA = 13*s+h/3, endX = 12*s+h;
constexpr int cutoff = max(endA,endX);
using Unit = array<int,h+1>;
set<pair<int,int>> examples;

Unit power(Unit a, int n) {
    Unit p{1};
    while (n--) {
        Unit next{};
        for(int i=0;i<=h;++i)
            for(int j=0;i+j<=h;++j)
                next[i+j]=(next[i+j]+a[i]*p[j])%3;
        p=next;
    }
    return p;
}

bool terminal(int i, int b) {
    auto& r=g[g[i][b+2]];
    if(r[0]!=13*s || r[1]!=12*s) return false;
    assert(b && g[i][0]==4*s && g[i][1]==8*s);
    return true;
}

void inspect(Req& q, const State& parent, const State& child, int d, int x, int b) {
    assert(d==4*s && x==13*s);
    // The child A needs B(parent) through cutoff and A(parent) through cutoff-d.
    // Its B is the cube of A(parent) below 16s.
    static_assert(cutoff < 16*s && cutoff-4*s >= 4*s+h/3);
    q[0]=max(q[0],cutoff-d);
    q[1]=max(q[1],cutoff);
    Unit X{}, Y{};
    for(int i=0;i<=h;++i) {
        assert(child[0][12*s+i]%S==0 && parent[0][d+i/3]%S==0);
        X[i]=(child[0][12*s+i]/S+(i%3==0 ? parent[0][d+i/3]/S : 0))%3;
        if(i<=h/3) Y[i]=child[0][x+i]/S;
    }
    assert(X[0] && Y[0]);
    auto P=power(X,26), Q=power(Y,24);
    int j=0;
    while(j<=h && P[j]==Q[j]) ++j;
    assert(j<=h);
    examples.emplace(j,(P[j]+3-Q[j])%3);
}

int main() {
    traverse();
    assert(!examples.empty());
    for(auto data:examples)
        cout<<s<<" "<<data.first<<" "<<(data.second==2?-1:1)<<"\n";
}
