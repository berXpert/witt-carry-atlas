#include <walk.hpp>
set<int> passed;
int tests=0;
bool terminal(int i,int b) {
    return b==0 && g[i][2]==917 && g[i][1]>96;
}
using Children = array<State,3>;
void inspect(Req& q,const State&,const State& zero,int d,int x,int) {
    assert(x==48 && d==48);
    auto u=make_unique<Children>();
    auto v=make_unique<Children>();
    auto z=make_unique<Children>();
    children(zero,x,u->data());
    int cap=6*x;
    for (int b:{1,2}) {
        assert(order((*u)[b][0])==2*x);
        children((*u)[b],2*x,v->data());
        assert(order((*v)[3-b][0])<6*x);
        if (order((*v)[b][0])!=6*x) continue;
        children((*v)[b],6*x,z->data());
        int t=order((*z)[0][0]);
        if (t> K) {
            cerr << path << "0" << b << b << " unresolved" << endl;
            abort();
        }
        cap=max(t,cap);
        passed.insert(t);
        ++tests;
    }
    Req h{};
    h[0]=cap-3*x;
    h[1]=cap-2*x;
    require(q,h,0,d,96,x);
    q[1]=max(q[1],cap/3);
}
int main() {
    traverse();
    cout << "96 high records " << tests << " rises";
    for (int t:passed) cout << " " << t;
    cout << endl;
}
