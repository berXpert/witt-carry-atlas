#include <walk.hpp>
using Children=array<State,3>;
set<int> passed;
int tests=0;
bool terminal(int i,int b) {
    int j=g[i][2];
    if (b || g[j][0]!=24) return false;
    for (int c:{1,2}) {
        int r=g[j][c+2];
        if (g[r][1]==96 && g[r][2]==917) return true;
    }
    return false;
}
void inspect(Req& q,const State& parent,const State& zero,int d,int x,int) {
    assert(d==24 && x==24);
    auto r=make_unique<Children>(),w=make_unique<Children>(),u=make_unique<Children>(),
         v=make_unique<Children>(),z=make_unique<Children>();
    children(zero,24,r->data());
    int cap=288;
    for (int a:{1,2}) {
        assert(order((*r)[a][0])==48);
        children((*r)[a],48,w->data());
        assert(order((*w)[0][0])==48);
        children((*w)[0],48,u->data());
        for (int b:{1,2}) {
            assert(order((*u)[b][0])==96);
            children((*u)[b],96,v->data());
            if (order((*v)[b][0])!=288) continue;
            children((*v)[b],288,z->data());
            int t=order((*z)[0][0]);
            if(t>K) {cerr<<"unresolved "<<path<<endl;abort();}
            passed.insert(t);
            cap=max(cap,t);
            ++tests;
        }
    }
    State shadowRows;
    shadow(parent,24,shadowRows);
    int e=order(shadowRows[1]);
    assert(cap<=375 && (e>=48 || (e==36 && cap<=300)));
    // Pull the reduced requirements for the order-24 zero successor.
    Req z0{};
    z0[0]=cap-264;
    z0[1]=cap-240;
    require(q,z0,0,24,min(e,48),24);
    q[0]=max(q[0],cap-288);
    q[1]=max(q[1],(cap-192)/3);
}
int main() {
    traverse();
    cout<<"96 via 24 records "<<tests<<" rises";
    for(int t:passed) cout<<" "<<t;
    cout<<endl;
}
