// Degree-capped component in the silent-deleted rational graph.
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <vector>
using namespace std;
using U=uint64_t;
using Big=__uint128_t;
using Four=array<int,4>;
using Poly=array<int,8>;
int mod(int a){return (a%3+3)%3;}
int base,d;
int encode(const Poly&a,const Poly&b){
    int u=0,v=0;
    for(int i=d;i>=0;--i){u=3*u+a[i];v=3*v+b[i];}
    return u+base*v;
}
Four edges(int id,bool inv){
    Poly x{},y{};
    int u=id%base,v=id/base;
    for(int i=0;i<=d;++i){x[i]=u%3;y[i]=v%3;u/=3;v/=3;}
    assert(y[0]==1);
    Four out{};
    int k=0;
    for(int p:{1,-1}) for(int q:{1,-1}){
        Poly a{},b{};
        for(int i=0;i<=d+1;i++){
            if(inv){
                b[i]=mod(y[i]+(i?q*x[0]*x[i-1]:0));
                a[i]=mod(x[i]+p*((i?x[i-1]:0)-b[i]));
            }else{
                a[i]=mod(x[i]+p*y[i]);
                b[i]=mod(y[i]+(i?p*y[i-1]-q*a[0]*a[i-1]:0));
            }
        }
        Poly A=a,B=b;
        for(int i=1;i<=d+1;i++){
            A[i]=mod(a[i]-p*A[i-1]);
            B[i]=mod(b[i]-p*B[i-1]);
        }
        if(!A[d+1]&&!B[d+1]){a=A;b=B;}
        out[k++]=(a[d+1]||b[d+1])?-1:encode(a,b);
    }
    return out;
}
vector<bool> reach(bool inv){
    vector<bool> seen(base*base);
    int s1=encode({2,1},{1,1}),s2=encode({1,1},{1,2});
    vector<int> q{base};seen[base]=true;
    for(size_t i=0;i<q.size();i++)for(int j:edges(q[i],inv))
        if(j>=0&&j!=s1&&j!=s2&&!seen[j]){seen[j]=true;q.push_back(j);}
    return seen;
}
int main(){
    base=3;
    for(d=1;d<=6;d++){
        base*=3;
        auto f=reach(false),r=reach(true);
        vector<int> id(f.size());
        vector<Four> A(1);
        for(size_t j=0;j<f.size();j++)if(f[j]&&r[j]){
            id[j]=A.size();A.push_back(edges(j,false));
        }
        for(auto &row:A)for(auto& j:row)j=j<0?0:id[j];
        const U scale=1000000000000000000ULL;
        vector<U> v(A.size(),scale),w(A.size());
        v[0]=0;
        for(int step=0;step<=180;step++){
            U top=0;
            for(size_t i=1;i<A.size();i++){
                U s=0;for(int j:A[i])s+=v[j];
                w[i]=s;top=max(top,s);
            }
            if(step<180)for(size_t i=1;i<A.size();i++)v[i]=Big(w[i])*scale/top;
        }
        U lo=40000000,hi=0;
        for(size_t i=1;i<A.size();i++){
            assert(v[i]>0);
            Big a=Big(w[i])*10000000;
            lo=min(lo,U(a/v[i]));hi=max(hi,U((a+v[i]-1)/v[i]));
        }
        cout<<d<<" "<<A.size()-1<<" "<<lo<<" "<<hi<<endl;
    }
}
