// Include the original finite-row operations and backward precision requests.
#include "rows.hpp"
#include <memory>
#include <set>

using Row = array<int,5>;
using Jet = array<int,SCALE+1>;
vector<Row> g;
vector<bool> live;
vector<vector<Group>> reuse;
int vg[K+1];
string path;
size_t storage = 0;
set<pair<int,int>> observed;
set<array<int,5>> contacts;

int order(const P& a) {
    int i = 1;
    while (i <= K && !a[i]) ++i;
    return i;
}

Jet power(const Jet& u, int k) {
    Jet y{1};
    while (k--) {
        Jet z{};
        for (int i=0; i<=SCALE; ++i)
            for (int j=0; i+j<=SCALE; ++j)
                z[i+j] = (z[i+j]+u[i]*y[j]) % 3;
        y = z;
    }
    return y;
}

// The last digit is a unit after a unit-ending tie.
// B(child) agrees with A(parent)^3 through the requested degree.
void test(const State& a, const State& child, int d, int x, int b) {
    Jet A{}, B{};
    for (int i=0; i<=SCALE; ++i) {
        assert(child[0][x+i] % S == 0 && a[0][d+i/3] % S == 0);
        A[i] = child[0][x+i] / S;
        if (i%3 == 0) B[i] = a[0][d+i/3] / S;
    }
    auto X = power(A,8), Y = power(B,7);
    for (int s=1; s<=2; ++s) {
        int j=0;
        while (j<=SCALE && (Y[j]+(3-s)*X[j])%3 == 0) ++j;
        if (j>SCALE) {
            cerr << "violation " << path << b << " sign " << s << endl;
            abort();
        }
        contacts.insert({A[0],B[0],s,j,(Y[j]+(3-s)*X[j])%3});
    }
}

bool terminal(int i, int b) {
    return b && g[i][0] == 24*SCALE && g[i][1] == 48*SCALE
             && g[g[i][b+2]][0] == 244;
}

// As in shadow.cpp, a change of parameter tangent to the identity
// aligns the high coefficients of row zero when 3 does not divide d.
void align(const State& z, Req& q, int d) {
    if (d%3 == 0 || q[0] <= d) return;
    int extra=0;
    for (int j=1; j<L; ++j)
        for (int k=1; k+extra<=q[j]; ++k) if (int c=z[j][k])
            for (int r=1; k+(extra+1)*r<=q[j]; ++r)
                if ((int64_t(c)*k) % (M*vg[r]))
                    extra = max(extra,(q[j]-k)/r);
    q[0] = min(q[0],d+extra);
}

Req walk(int i, const State& a) {
    ++calls;
    int d = g[i][0];
    assert(d<=243 && order(a[0])==d);
    State z;
    shadow(a,d,z);
    assert(min(order(z[1]),244)==g[i][1]);
    for (auto& group : reuse[i]) {
        ++probes;
        if (group.seen.count(key(z,group.q,d))) return group.q;
    }
    // Guards are failures, never truncations.
    if (path.size()>500) abort();
    auto t = make_unique<array<State,3>>();
    children(a,d,t->data());
    Req q{};
    q[0] = d;
    bool loop = false;
    for (int b=0; b<3; ++b) {
        int j = g[i][b+2];
        const auto& child = (*t)[b];
        int x = order(child[0]);
        assert(min(x,244)==g[j][0]);
        if (terminal(i,b)) {
            q[0] = max(q[0],K-d);  // B - b A^2 through K
            q[1] = K;
            observed.insert({x,b});
            if (x == 63*SCALE) test(a,child,d,x,b);
        }
        if (!live[j]) continue;
        if (i==j && child==a) {
            assert(b==0);
            loop=true;
            continue;
        }
        path += char('0'+b);
        auto h = walk(j,child);
        path.pop_back();
        require(q,h,b,d,g[i][1],g[j][0]);
    }
    if (loop) {
        Req old;
        do {
            old=q;
            require(q,old,0,d,g[i][1],d);
        } while (q!=old);
    }
    align(z,q,d);
    auto k = key(z,q,d);
    k.shrink_to_fit();
    storage += k.capacity()+112;
    if (storage>2300000000ULL) abort();
    ++nodes;
    for (auto& group : reuse[i]) if (group.q==q) {
        group.seen.emplace(std::move(k),0);
        return q;
    }
    reuse[i].push_back(Group{q,{}});
    reuse[i].back().seen.emplace(std::move(k),0);
    return q;
}

int main() {
    static_assert((SCALE==4 || SCALE==5) && S==243 && M==729 && L==11);
    for (int i=1; i<=K; ++i) vg[i] = (i%3 ? 1 : 3*vg[i/3]);
    init();
    Row r;
    while (cin>>r[0]>>r[1]>>r[2]>>r[3]>>r[4]) g.push_back(r);
    assert(g.size()==1954);
    live.resize(g.size());
    reuse.resize(g.size());
    bool changed=true;
    while (changed) {
        changed=false;
        for (int i=0; i<(int)g.size(); ++i) if (!live[i])
            for (int b=0; b<3; ++b)
                if (terminal(i,b) || live[g[i][b+2]]) {
                    live[i]=true;
                    changed=true;
                    break;
                }
    }
    assert(live[0]);
    walk(0,start());
    cout << "scale " << SCALE << " K " << K << " live "
         << count(live.begin(),live.end(),true) << " nodes " << nodes
         << " calls " << calls << " probes " << probes << endl;
    for (int b : {1,2}) {
        cout << "digit " << b << " clipped depths";
        for (auto [x,i] : observed) if (i==b) cout << " " << x;
        cout << endl;
    }
    assert(!contacts.empty());
    cout << "alpha beta lambda J coeff" << endl;
    for (auto a : contacts) {
        for (int j=0; j<5; ++j) cout << (j ? " " : "") << (j!=3 && a[j]==2 ? -1 : a[j]);
        cout << endl;
    }
}
