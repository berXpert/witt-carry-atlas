#include <walk.hpp>
int target;
map<int,set<int>> passed;
map<int,int> tests;
bool terminal(int i, int b) {
    int p = g[i][0], j = g[i][2+b];
    return b && p==target
        && g[i][1]==2*p && g[j][0]==244 && g[j][1]==244;
}
void inspect(Req& q, const State&, const State& child, int p, int x, int b) {
    Req h{};
    h[0] = 3*p;
    if (x == 3*p) {
        State z;
        shadow(child,x,z);
        assert(order(z[1])==x);
        auto next = make_unique<array<State,3>>();
        children(child,x,next->data());
        int t = order((*next)[0][0]);
        if (2*t>=9*p) {
            cerr << path << b << " depth " << p << " zero " << t << endl;
            abort();
        }
        h[0] = h[1] = t;
        passed[p].insert(t);
        tests[p]++;
    }
    int cap = x==3*p ? h[0] : min(x,3*p);
    q[0] = max(q[0],cap-p);
    q[1] = max(q[1],cap);
}
int main(int argc,char** argv) {
    target = stoi(argv[1]);
    traverse();
    for (auto& [p,ts] : passed) {
        cout << p << " records " << tests[p] << " rises";
        for (int t : ts) cout << " " << t;
        cout << endl;
    }
}
