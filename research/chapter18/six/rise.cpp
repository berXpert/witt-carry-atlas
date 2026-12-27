#include "../depth/walk.hpp"

using Window = array<int,11>;
set<pair<int,int>> results;
int hits=0;
Window power(const Window& x,int n) {
    Window y{1};
    while(n--) {
        Window z{};
        for(int i=0;i<=10;i++)
            for(int j=0;i+j<=10;j++)
                z[i+j]=(z[i+j]+x[i]*y[j])%3;
        y=z;
    }
    return y;
}
bool terminal(int i,int b) {
    return !b && g[i][0]==192 && g[i][1]==192 && g[g[i][2]][0]==244;
}
void inspect(Req& q,const State& parent,const State& child,int d,int x,int) {
    int cut=x==252 ? 262 : min(252,x);
    q[0]=max(q[0],cut);
    q[1]=max(q[1],cut);
    if(x!=252)return;
    ++hits;
    State z;
    shadow(parent,d,z);
    Window X{},Y{};
    for(int i=0;i<=10;i++) {
        assert(child[0][252+i]%S==0 && z[1][192+i]%S==0);
        X[i]=child[0][252+i]/S;
        Y[i]=z[1][192+i]/S;
    }
    auto U=power(X,16), V=power(Y,21);
    for(int b : {1,2}) {
        int j=0;
        while(j<=10 && (V[j]+(3-b)*U[j])%3==0)++j;
        if(j>10) {
            cerr<<"violation "<<path<<"01 sign "<<b<<endl;
            abort();
        }
        results.insert({b==1?1:-1,j});
    }
}
int main() {
    traverse();
    assert(hits>0);
    cout<<"rise records "<<hits<<"\nlambda J"<<endl;
    for(auto [b,j]:results)cout<<b<<" "<<j<<endl;
}
