#include "../depth/walk.hpp"

// All inputs are scaled by S. For Y=B(r), take the shadow lift.
constexpr int s=SCALE,h=4*s/3,target=63*s,cap=target+h;
constexpr int tieDepth=24*s, endT=cap-tieDepth, lead=16*s, base=12*s;
using Jet = array<int,h+1>;
set<array<int,6>> records;
set<int> depths;
long long tests=0;
int trit(const P& x,int i) {
    assert(i<=K && x[i]%S==0);
    return x[i]/S;
}
Jet power(Jet x, int n) {
    Jet y{1};
    while(n--) {
        Jet next{};
        for(int i=0;i<=h;i++)
            for(int j=0;i+j<=h;j++)
                next[i+j]=(next[i+j]+x[i]*y[j])%3;
        y=next;
    }
    return y;
}

// X=A(Z), Y^3 models C(Z), T=A(Za). Y has order 16s.
void check(const P& X,const P& Y,const P& T,int a) {
    assert(order(T)==tieDepth && order(Y)==lead);
    int d=order(X);
    assert(d==(BOUNDARY ? base : lead));
    array<int,cap+1> square{}, fourth{}, second{}, firstSquare{};
    for(int i=d;i<=cap-4*d;i++)
        for(int j=d;i+j<=cap-3*d;j++)
            square[i+j]+=trit(X,i)*trit(X,j);
    for(int i=lead;3*i<=cap;i++) second[3*i]=trit(Y,i);
    for(int i=d;3*i+d<=cap;i++) {
        for(int j=d;3*i+j<=cap;j++) fourth[3*i+j]+=trit(X,i)*trit(X,j);
        for(int j=2*d;3*i+j<=cap;j++) second[3*i+j]+=trit(X,i)*square[j];
    }
    for(int i=tieDepth;i<=endT;i++)
        for(int j=tieDepth;i+j<=cap;j++)
            firstSquare[i+j]+=trit(T,i)*trit(T,j);
    for(int b : {1,2}) {
        ++tests;
        auto term=[&](int k){return (second[k]+a*fourth[k]+(3-b)*firstSquare[k])%3;};
        int x=2*tieDepth;
        while(x<=cap && !term(x)) ++x;
        depths.insert(x);
        if(x!=target) continue;
        Jet A{},B{};
        for(int j=0;j<=h;j++) {
            A[j]=term(target+j);
            if(j%3==0) B[j]=trit(T,tieDepth+j/3);
        }
        auto V=power(B,7),U=power(A,8);
        for(int sign : {1,2}) {
            int j=0;
            while(j<=h && (V[j]+(3-sign)*U[j])%3==0) ++j;
            if(j>h) {
                cerr<<"violation "<<path<<(BOUNDARY?"0":"")<<a<<b<<endl;
                abort();
            }
            records.insert({a,b,sign,A[0],B[0],j});
        }
    }
}

bool terminal(int i,int b) {
    if(BOUNDARY) return b==0 && g[i][0]==base && g[i][1]==lead;
    return b!=0 && g[i][0]==lead && g[i][1]==tieDepth;
}

void inspect(Req& q,const State& parent,const State& child,int d,int x,int b) {
    if(BOUNDARY) {
        assert(x==base);
        State z;
        shadow(parent,d,z);
        q[1]=max(q[1],cap/3);
        Req need{cap-3*base,endT};
        require(q,need,0,d,lead,x);
        State next[3];
        children(child,x,next);
        for(int a : {1,2}) check(child[0],z[1],next[a][0],a);
    } else {
        q[0]=max(q[0],endT-d);
        q[1]=max(q[1],endT);
        check(parent[0],parent[0],child[0],b);
    }
}

int main() {
    traverse();
    assert(tests>0);
    cout<<(BOUNDARY ? "boundary" : "unit")<<" tests "<<tests<<" depths";
    for(int d:depths)cout<<" "<<d;
    cout<<"\na b lambda alpha beta J"<<endl;
    for(auto r:records) {
        for(int i=0;i<6;++i)cout<<(i?" ":"")<<(i<5 && r[i]==2?-1:r[i]);
        cout<<endl;
    }
}
