// g++ -O3 -std=c++17 witt-check.cpp -o witt-check
// ./witt-check                 (through 27)
// g++ -O3 -std=c++17 -DEXPONENT=4 witt-check.cpp -o check81
// ./check81                    (through 81, allow several GB of RAM)
// Digits and series coefficients are stored separately. No input files needed.
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <map>
#include <string>
#include <unordered_set>
#include <vector>
using namespace std;
#ifndef EXPONENT
#define EXPONENT 3
#endif
constexpr int pow3(int k){return k?3*pow3(k-1):1;}
constexpr int m=EXPONENT, K=pow3(m), S=K, M=3*S, L=2*m+1;
static_assert(m>=1 && m<=4);
using Poly=array<int,K+1>;
using State=array<Poly,L>;
State coef{};
// Power-of-three denominators are cleared by S. Pascal's rule avoids modular division.
void coefficients(){
    const int64_t modulus=int64_t(M)*pow3(L);
    array<int64_t,K+1> a{}; a[0]=1;
    for(int n=1,r=0; n<=pow3(L); n++){
        for(int k=min(n,K); k>=1; k--)a[k]=(a[k]+a[k-1])%modulus;
        if(n==pow3(r+1)){
            for(int k=1;k<=K;k++){
                assert(a[k]*S%n==0);
                coef[r][k]=int(a[k]*S/n%M);
            }
            r++;
        }
    }
}
// Exact run-length encoding of equal consecutive rows. A hash collision
// cannot merge two distinct keys because unordered_set checks equality.
string key(const State& a){
    string s;
    for(int r=0;r<L;r++){
        if(r && a[r]==a[r-1]){s.push_back(char(255));continue;}
        for(int i=1;i<=K;i++)s.push_back(char(a[r][i]));
    }
    return s;
}
State unpack(const string& s){
    State a{};int pos=0;
    for(int r=0;r<L;r++){
        if((unsigned char)s[pos]==255){assert(r);a[r]=a[r-1];pos++;}
        else for(int i=1;i<=K;i++)a[r][i]=(unsigned char)s[pos++];
    }
    assert(pos==(int)s.size());return a;
}
int main(){
    coefficients();
    State start{};
    for(int r=0;r<L;r++)for(int k=1;k<=K;k++)
        start[r][k]=(M-coef[r][k]+(k==pow3(r+1)? S/k : 0))%M;
    unordered_set<string> seen;
    vector<const string*> work;
    auto add=[&](const State& a){
        auto [it,ok]=seen.insert(key(a));
        if(ok)work.push_back(&*it);
    };
    add(start);
    map<int,size_t> orders;
    for(size_t ix=0;ix<work.size();ix++){
        auto a=unpack(*work[ix]);
        Poly u{};
        int d=K+1;
        for(int i=1;i<=K;i++){
            assert(a[0][i]%S==0);
            u[i]=a[0][i]/S;
            if(u[i])d=min(d,i);
        }
        ++orders[d];
        State zero{};
        for(int r=0;r<L;r++)zero[r]=a[min(r+1,L-1)];
        if(d>K){add(zero);continue;}
        State plus=zero,minus=zero;
        Poly v=u;
        for(int k=1;k*d<=K;k++){
            if(k>1){
                Poly tmp{};
                for(int i=(k-1)*d;i<=K-d;i++)if(v[i])
                    for(int j=d;j<=K-i;j++)tmp[i+j]+=v[i]*u[j];
                for(int i=k*d;i<=K;i++)v[i]=tmp[i]%M;
            }
            for(int r=0;r<L;r++){
                int c=coef[r][k];
                if(!c)continue;
                for(int i=k*d;i<=K;i++){
                    int h=c*v[i];
                    plus[r][i]-=h;
                    minus[r][i]+=(k%2?-h:h);
                    if(k==pow3(r+1))zero[r][i]-=h;
                }
            }
        }
        for(State* b : {&zero,&plus,&minus}){
            for(auto& row:*b)for(int i=d;i<=K;i++)row[i]=(row[i]%M+M)%M;
            add(*b);
        }
    }
    cout<<"Cutoff "<<K<<", states "<<seen.size()<<", edges "<<3*seen.size()<<"\n";
    cout<<"Absent orders:";
    for(int i=1;i<=K;i++)if(!orders.count(i))cout<<" "<<i;
    cout<<"\n";
    for(int i=1;i<=m;i++)assert(!orders.count(pow3(i)));
}
