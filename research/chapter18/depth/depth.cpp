#include "walk.hpp"

using Jet = array<int,SCALE+1>;
set<pair<int,int>> observed;
set<array<int,5>> contacts;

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

void inspect(Req& q, const State& a, const State& child, int d, int x, int b) {
    q[0] = max(q[0],K-d);
    q[1] = K;
    observed.insert({x,b});
    if (x == 63*SCALE) test(a,child,d,x,b);
}

int main() {
    static_assert(SCALE==4 || SCALE==5);
    traverse();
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
