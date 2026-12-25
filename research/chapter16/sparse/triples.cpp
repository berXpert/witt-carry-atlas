#include <iostream>
#include <unordered_set>
#include <vector>
#include <cstdint>
using namespace std;
struct V {
    uint64_t a,b,c,d;
    bool operator==(const V &v) const {return a==v.a && b==v.b && c==v.c && d==v.d;}
};
struct Hash {size_t operator()(const V &v) const {return (v.a*13+v.b)*117+v.c*17+v.d;}};
V add(V x,V y){
    uint64_t i=~(x.a|x.c),j=~(x.b|x.d),k=~(y.a|y.c),l=~(y.b|y.d);
    return {(x.a&k)|(y.a&i)|(x.c&y.c),(x.b&l)|(y.b&j)|(x.d&y.d),
            (x.c&k)|(y.c&i)|(x.a&y.a),(x.d&l)|(y.d&j)|(x.b&y.b)};
}
vector<V> read_set(){
    int n; if(!(cin>>n) || n<1) throw 1;
    vector<V> out(n);
    for(auto &x:out) if(!(cin>>x.a>>x.b>>x.c>>x.d)) throw 1;
    return out;
}
int main(){
    auto S=read_set(),R=read_set();
    unordered_set<V,Hash> target(R.begin(),R.end());
    if(S.size()!=12843 || target.size()!=12843) throw 1;
    cout<<S.size()<<endl;
    for(size_t i=0;i<S.size();++i)
        for(size_t j=0;j<=i;++j)
            if(target.count(add(S[i],S[j]))) {cout<<"triple exists"<<endl; return 1;}
    cout<<"no triple"<<endl;
}
