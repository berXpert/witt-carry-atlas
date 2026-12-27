#include "../depth/walk.hpp"
constexpr int h=16;
using Jet = array<int,h+1>;
set<array<int,5>> records;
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

bool terminal(int i,int b) {
    return b && g[i][0]==96 && g[i][1]==192 && g[g[i][2+b]][0]==244;
}

void inspect(Req& q,const State& a,const State& v,int d,int x,int b) {
    ++tests;
    auto second=[&](int k){
        int z=k%3 ? 0 : trit(a[0],k/3);
        for(int i=d;3*i+d<=k;i++)
            z+=b*trit(a[0],i)*trit(a[0],k-3*i);
        return z%3;
    };
    auto first=[&](int k){return (trit(v[0],k)+second(k))%3;};
    int cut=min(x,288);
    if(x==288) {
        while(cut<=K && !first(cut)) ++cut;
        if(cut>K){cerr<<"possible exception "<<path<<b<<endl; abort();}
        depths.insert(cut);
        if(cut==378) {
            cut+=h;
            Jet X{},Y{};
            for(int j=0;j<=h;j++) {
                X[j]=first(378+j);
                if(j%3==0) Y[j]=second(288+j/3);
            }
            auto U=power(X,16),V=power(Y,7);
            for(int sign:{1,2}) {
                int j=0;
                while(j<=h && (V[j]+(3-sign)*U[j])%3==0) ++j;
                if(j>h){cerr<<"violation "<<path<<b<<endl;abort();}
                records.insert({b,sign,X[0],Y[0],j});
            }
        }
    }
    q[0]=max(q[0],cut-d);
    q[1]=max(q[1],cut);
}

int main() {
    traverse();
    cout<<"tests "<<tests<<" depths";
    for(int d:depths)cout<<" "<<d;
    cout<<"\ni lambda X Y J"<<endl;
    for(auto r:records) {
        for(int i=0;i<5;++i)cout<<(i?" ":"")<<(i<4 && r[i]==2?-1:r[i]);
        cout<<endl;
    }
}
