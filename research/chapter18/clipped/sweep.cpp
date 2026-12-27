#include "../depth/walk.hpp"
constexpr int D=SCALE, n=3*D;
using Jet=array<int,n>;
Jet mul(const Jet& a,const Jet& b){
    Jet c{};
    for(int i=0;i<n;i++) if(a[i])
        for(int j=0;i+j<n;j++) c[i+j]+=a[i]*b[j];
    for(int& v:c) v%=3;
    return c;
}
map<array<int,3>,string> hits;
bool terminal(int i,int b){
    auto& r=g[g[i][2+b]];
    return b && r[0]==6*D && r[1]==244 && (g[i][0]==3*D || g[i][0]==4*D);
}
void inspect(Req& q,const State&,const State& child,int d,int x,int b){
    assert(x==6*D);
    State z;
    shadow(child,x,z);
    int y=order(z[1]);
    Req h{};
    h[0]=x;
    h[1]=min(y,12*D);
    if(y==12*D){
        h[0]=9*D-1;
        h[1]=15*D-1;
        Jet a{},u{};
        int t=z[1][y]/S;
        assert(t==1 || t==2);
        for(int i=0;i<n;i++){
            assert(z[0][x+i]%S==0 && z[1][y+i]%S==0);
            a[i]=t*z[0][x+i]/S%3;
            u[i]=t*z[1][y+i]/S%3;
        }
        auto a2=mul(a,a),a5=mul(mul(a2,a2),a),a7=mul(a5,a2);
        for(int i=0;i<n;i++) u[i]=(u[i]+3-a2[i])%3;
        assert(u[0]==0);
        auto mix=mul(a5,u);
        int j=0,c=0;
        for(;j<9*D;j++){
            c=((j%3?0:u[j/3])+(j>=6*D?a7[j-6*D]+mix[j-6*D]:0))%3;
            if(c) break;
        }
        hits.emplace(array<int,3>{t,18*D+j,(3-c*a[0]%3)%3},path+char('0'+b));
    }
    // The unit branch does not use the parent second order.
    require(q,h,b,d,0,x);
}
int main(){
    traverse();
    for(auto& [r,w]:hits) cout<<r[0]<<" "<<r[1]<<" "<<(r[2]==2?-1:r[2])<<" "<<w<<endl;
}
