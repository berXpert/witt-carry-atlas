#include "../depth/walk.hpp"

// Read the normalized H through 1214 after stripping t^972.
using Jet = array<int,81>;
Jet mul(const Jet& a,const Jet& b){
    Jet r{};
    for(int i=0;i<=80;++i)
        for(int j=0;i+j<=80;++j) r[i+j]=(r[i+j]+a[i]*b[j])%3;
    return r;
}
map<array<int,3>,string> hits;
bool terminal(int i,int b){
    return i==709 && b;
}
void inspect(Req& q,const State& parent,const State& child,int d,int x,int b){
    assert(d==108 && x==162);
    q[0]=max(q[0],134);
    q[1]=max(q[1],242);
    Jet g{},a{};
    int t=parent[0][108]/S;
    assert(t==1||t==2);
    for(int j=0;j<=80;++j){
        assert(child[0][162+j]%S==0 && parent[0][108+j/3]%S==0);
        g[j]=child[0][162+j]/S*t%3;
        if(j%3==0) a[j]=parent[0][108+j/3]/S*t%3;
    }
    auto g2=mul(g,g),g5=mul(mul(g2,g2),g),g7=mul(g5,g2);
    Jet e{};
    for(int i=0;i<=80;++i) e[i]=(a[i]+3-g2[i])%3;
    assert(e[0]==0);
    auto mix=mul(g5,e);
    for(int i=0;i<=242;++i){
        int c=(i%3==0?e[i/3]:0)+(i>=162?g7[i-162]:0)+(i>=162?mix[i-162]:0);
        if(c%3){
            hits.emplace(array<int,3>{t,486+i,3-c*g[0]%3},path+char('0'+b));
            return;
        }
    }
    hits.emplace(array<int,3>{t,729,0},path+char('0'+b));
}
int main(){
    traverse();
    assert(g[709][0]==108 && g[709][1]==162 && !hits.empty());
    for(auto& [k,w]:hits) cout<<k[0]<<" "<<k[1]<<" "<<(k[2]==2?-1:k[2])<<" "<<w<<endl;
}
