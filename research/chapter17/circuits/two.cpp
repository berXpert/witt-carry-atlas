// Exact search of all circuits of cost <= 2. Standard C++17.
// g++ -O3 -std=c++17 two.cpp -o two && ./two
#include <array>
#include <cassert>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <map>
#include <sstream>
#include <string>
#include <vector>
using namespace std;
#ifdef NDEBUG
#error assertions must be enabled
#endif

// Pack ternary vectors in two disjoint bit planes for 1 and 2.
template<class U> struct T {
    U p=0,n=0;
    void put(int i,int a) { assert(i<int(8*sizeof(U))); if(a==1)p|=U(1)<<i; if(a==2)n|=U(1)<<i; }
    T operator-() const {return {n,p};}
    T operator+(T b) const {
        U z=~(p|n),w=~(b.p|b.n);
        return {(p&w)|(z&b.p)|(n&b.n),(n&w)|(z&b.n)|(p&b.p)};
    }
    T operator*(T b) const {return {(p&b.p)|(n&b.n),(p&b.n)|(n&b.p)};}
    U equal(T b) const {return ~((p^b.p)|(n^b.n));}
};
struct Values {
    T<uint32_t> x1,y1; // distance 1
    T<uint64_t> x,y;   // distances 2 then 3
    Values operator+(const Values& b)const{return {x1+b.x1,y1+b.y1,x+b.x,y+b.y};}
    Values operator*(const Values& b)const{return {x1*b.x1,y1*b.y1,x*b.x,y*b.y};}
    bool good()const{return !(x1.equal(y1)&65535u);}
    uint64_t miss()const{return x.equal(y)&((1ULL<<62)-1);}
};
constexpr uint64_t pairs2=(1ULL<<21)-1;
struct Stats {
    uint64_t spaces=0, with_pair=0, with_triple=0, fits=0;
    void show()const{cerr<<spaces<<" "<<with_pair<<" "<<with_triple<<" "<<fits<<"\n";}
};
struct Check {uint64_t misses;int index;};
array<int,4> gates{};
ostream& winners=cout;
void test(const vector<Check>& list,Stats& s){
    s.spaces++;
    s.fits+=list.size();
    bool found=false,ok=false;
    for(size_t i=0;i<list.size();i++)for(size_t j=i;j<list.size();j++){
        auto mi=list[i].misses,mj=list[j].misses;
        if(mi & mj & pairs2)continue;
        found=true;
        for(size_t k=j;k<list.size();k++){
            auto mk=list[k].misses;
            if((mk & (mi|mj) & pairs2) || (mk & mi & mj))continue;
            for(auto x:gates) winners<<x<<'\t';
            winners<<list[i].index<<'\t'<<list[j].index<<'\t'<<list[k].index<<'\n';
            ok=true;
        }
    }
    s.with_pair+=found; s.with_triple+=ok;
}
bool canonical(int i){while(i && i%3==0)i/=3;return i%3==1;}
int main(){
    for(unsigned i=0;i<3;i++)for(unsigned j=0;j<3;j++){
        T<unsigned> a,b,c,d;a.put(0,i);b.put(0,j);c.put(0,(i+j)%3);d.put(0,i*j%3);
        assert((a+b).equal(c)==~0u && (a*b).equal(d)==~0u);
    }
    ifstream proj("../protection/projection.tsv"),wit("../twelve/witnesses.tsv");
    map<string,string> p;
    string a,b,line;
    while(proj>>a>>b)p[a]=b;
    array<Values,4> axis{};
    int m[4]={};
    getline(wit,line);
    while(getline(wit,line)){
        istringstream in(line);string r,s,delta;
        assert(in>>a>>b>>r>>s>>delta);
        int d=1;for(char c:delta)d+=c==',';
        assert(1<=d&&d<=3);
        int pos=m[d]+++(d==3?21:0);
        for(int i=0;i<4;i++){
            int x=p.at(a).at(i)-'0',y=p.at(b).at(i)-'0';
            if(d==1){axis[i].x1.put(pos,x);axis[i].y1.put(pos,y);}
            else {axis[i].x.put(pos,x);axis[i].y.put(pos,y);}
        }
    }
    assert(p.size()==80&&m[1]==16&&m[2]==21&&m[3]==41);
    vector<Values> L(81);
    vector<int> dir;
    for(int i=1;i<81;i++){
        int z=i;
        for(auto e:axis){
            for(int j=0;j<z%3;j++)L[i]=L[i]+e;
            z/=3;
        }
        if(canonical(i))dir.push_back(i);
    }
    assert(dir.size()==40);
    Stats zero,one,two;
    vector<Check> linear,base,all;
    for(int i:dir)if(L[i].good())linear.push_back({L[i].miss(),i});
    test(linear,zero);
    // Gate 1 is a product of two projective linear forms.
    for(int i:dir)for(int j:dir)if(i<=j){
        Values g=L[i]*L[j];
        vector<Values> A=L; // all 243 linear combinations of inputs and g
        for(int k=0;k<162;k++) { Values h=A[k]+g; A.push_back(h); }
        base=linear;
        for(int k=81;k<162;k++)if(A[k].good())base.push_back({A[k].miss(),k});
        test(base,one);
        vector<int> directions=dir;
        for(int k=81;k<162;k++)directions.push_back(k);
        assert(directions.size()==121);
        // Include both independent and nested second gates.
        for(int u:directions)for(int v:directions)if(u<=v){
            Values h=A[u]*A[v];
            auto e=h.x1+(-h.y1);
            all=base;
            for(int k=0;k<243;k++){
                // Difference of A[k] must differ from -e on all 16 rows.
                auto diff=A[k].x1+(-A[k].y1);
                if(diff.equal(-e)&65535u)continue;
                auto w=h+A[k]; assert(w.good());
                all.push_back({w.miss(),243+k});
            }
            gates={i,j,u,v}; test(all,two);
        }
    }
    cerr<<"gate_count configurations with_compatible_pair with_valid_triple sum_eligible_outputs\n";
    cerr<<0<<" ";zero.show();cerr<<1<<" ";one.show();cerr<<2<<" ";two.show();
    assert(one.spaces==820&&two.spaces==820*7381&&!zero.with_triple&&!one.with_triple&&two.with_triple==234);
}
