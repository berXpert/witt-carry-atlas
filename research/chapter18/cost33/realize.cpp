// Positive pair replay on 64 slots, one bit-plane per nonzero sign.
#include <algorithm>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <string>
#include <vector>
using namespace std;
struct V {
    uint64_t p,n;
    int at(int i)const{return int((p>>i)&1)-int((n>>i)&1);}
};
V operator+(V a,V b){
    uint64_t u=~(a.p|a.n),v=~(b.p|b.n);
    return {(u&b.p)|(a.p&v)|(a.n&b.n),(u&b.n)|(a.n&v)|(a.p&b.p)};
}
V operator*(int s,V a){return s==1?a:s==-1?V{a.n,a.p}:V{};}
V unit(int s){return s*V{1,0};}
V shift(V a){return {a.p<<1,a.n<<1};}

struct Jet{
    V x,y;
    void apply(int p,int q){
        int l=x.at(0);
        y=y+(p*l)*x+unit(p);
        int z=y.at(0);
        x=x+shift((p*l)*x+(q*z)*(y+unit(z)));
    }
    int read(int sign,int i) const{
        return (3+y.at(i)+sign*x.at(0)*x.at(i))%3;
    }
};
using Word=vector<int>; // application order, sign denotes inverse
int T(int p,int q){return 1+2*(p<0)+(q<0);}
Word operator+(Word a,const Word& b){a.insert(a.end(),b.begin(),b.end());return a;}
Word inv(Word a){reverse(a.begin(),a.end());for(auto &v:a)v=-v;return a;}
Word comm(const Word& a,const Word& b){return inv(b)+inv(a)+b+a;}
const Word Q={-T(1,1),T(1,-1)};
Word P(int p){return Word{T(p,1)}+inv(Q);}
Word L(int p){return P(p)+Q+inv(P(p));}
const Word K=P(1)+P(-1);
const Word base[]={L(-1),L(1),L(1)+inv(L(-1))+K};
Word loop(int type,int j){
    if(j==1)return base[type];
    int a=j/2,b=j-a;
    if(type==2)return comm(loop(0,a),loop(1,b));
    return comm(loop(2,a),loop(type,b));
}
uint64_t play(Jet &v,const Word &w,int M){
    uint64_t steps=0;
    for(int a:w){
        int s=abs(a)-1,p=s/2?-1:1,q=s%2?-1:1;
        int n=a<0?M-1:1;
        steps+=n;
        while(n--)v.apply(p,q);
    }
    return steps;
}
int main(){
    int l,d;string s;
    while(cin>>l>>d>>s){
        int m=s.size(),M=3;
        assert(m<64);
        while(M/3<=m)M*=3;
        int sign=l==1?1:-1;
        Jet v{unit(sign),unit(-sign)};
        v.apply(-sign,1);
        assert(!v.y.at(0));
        uint64_t length=1;
        for(int i=1;i<=m;i++){
            int target=s[i-1]-'0';
            for(int a:{1,-1}){
                if(v.read(a,i)==target)continue;
                Word w=loop(a==1?0:1,i);
                Jet b=v;
                uint64_t n=play(b,w,M);
                assert(n%M==0 && b.read(a,i)!=v.read(a,i));
                if(b.read(a,i)!=target){
                    b=v;
                    n=play(b,inv(w),M);
                }
                assert(n%M==0 && b.read(a,i)==target);
                length+=n;
                v=b;
            }
            for(int h=1;h<=i;h++)assert(v.x.at(h)==0 && (3+v.y.at(h))%3==s[h-1]-'0');
        }
        assert(v.x.at(0)==sign && !v.y.at(0));
        for(int j=0;j<d;j++){
            int o=j%2?-1:1;
            v.apply(j?o:-o,o);
        }
        assert(v.y.at(0)==(d?(d%2?1:-1):0));
        cout<<l<<" "<<d<<" "<<m<<" "<<M<<" "<<length<<" "<<1+2*(length+d)<<"\n";
    }
}
