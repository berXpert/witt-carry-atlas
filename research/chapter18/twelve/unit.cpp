#include "../depth/walk.hpp"

bool terminal(int i,int b) {
    if(!b || g[i][0]!=64 || g[i][1]!=96) return false;
    auto r=g[g[i][2+b]];
    return r[0]==96 && r[1]==192 && (g[r[3]][0]==244 || g[r[4]][0]==244);
}

set<int> depths;
void inspect(Req& q,const State& z,const State& u,int d,int x,int a) {
    State next[3];
    children(u,x,next);
    Req need{};
    for(int b:{1,2}) {
        int y=order(next[b][0]);
        depths.insert(y);
        assert(y!=288);
        need[0]=max(need[0],min(y,288)-x);
        need[1]=max(need[1],min(y,288));
    }
    require(q,need,a,d,96,x);
}

int main() {
    static_assert(K==288);
    traverse();
    cout<<"clipped depths";
    for(int d:depths)cout<<" "<<d;
    cout<<endl;
}
