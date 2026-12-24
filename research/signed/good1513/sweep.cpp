// Two-stage quadratic twist. Input is the level-32 Manin table scaled by 4.
#include <cassert>
#include <cstdint>
#include <iostream>
#include <string>
#include <vector>
using namespace std;
using Z = int64_t;

constexpr int N=89*89;
int edge32[48], inv32[32], inv89[N], chi17[17], chi89[89];
int edge89[48*(N+89)];
bool known[48*(N+89)];

Z power(Z a, int e, Z m) {
    Z b=1;
    for (;e;e/=2,a=a*a%m) if(e%2) b=b*a%m;
    return b;
}

template<int p, int n>
int chart(int c, int d, const int *inv) {
    c %= n; d %= n;
    if (c%p) return inv[c]*d%n;
    assert(d%p);
    return n+(c*inv[d]%n)/p;
}

int base(Z x, Z y) {
    int r=1, s=0, v=0;
    while (y) {
        int t=(r+((x/y)%32)*s)%32;
        v+=edge32[chart<2,32>(t,s,inv32)];
        r=s; s=t;
        x%=y; swap(x,y);
    }
    return v;
}

int direct89(Z a,Z b) {
    int v=0;
    for (int u=1;u<89;++u)
        v+=chi89[u]*base(89*a+u*b,89*b);
    return v;
}

int symbol89(int x,int y) {
    int h=0,k=1,r=1,s=0,v=0;
    while (y) {
        int q=x/y, t=r+q*s, z=h+q*k;
        int i=(N+89)*chart<2,32>(t,s,inv32)+chart<89,N>(t,s,inv89);
        // Real symbol of the edge k/s -> z/t, indexed by the bottom row.
        if (!known[i]) {
            edge89[i]=direct89(z,t)-direct89(k,s);
            known[i]=true;
        }
        v+=edge89[i];
        h=k; k=z; r=s; s=t;
        x%=y; swap(x,y);
    }
    return v;
}

// 4 times the real symbol at a/b, in the least-period convention.
int symbol(Z a,Z b,bool verify) {
    int v=0;
    assert(34*b<INT32_MAX);
    for (int u=1;u<17;++u)
        v+=chi17[u]*symbol89(17*a+u*b,17*b);
    if (verify) {
        int w=0;
        for (int u=1;u<1513;++u) if (u%17 && u%89)
            w+=chi17[u%17]*chi89[u%89]*base(1513*a+u*b,1513*b);
        assert(v==w);
    }
    return v;
}

void run(int p) {
    Z m=Z(p)*p;
    vector<Z> theta(p);
    for (int a=1;a<=m/2;++a) if (a%p) {
        Z w=(power(a,p-1,m)-1)/p;
        int j=(p-w%p)%p;
        theta[j]+=symbol(a,m,p<=13 || a==1 || a==m/2);
    }
    Z s=0,t=0,v=0;
    for (Z j=0;j<p;++j) {
        s+=theta[j]; t+=j*theta[j]; v+=j*(j-1)/2*theta[j];
    }
    assert(!s && t%p==0);
    int c=(v%p+p)%p * power(4,p-2,p)%p;
    cout<<p<<" 1 "<<t<<" "<<v<<" "<<c<<endl;
}

int main(int argc, char **argv) {
    bool quick=argc==2 && string(argv[1])=="--quick";
    if (argc>1 && !quick) return 1;
    for (int &a:edge32) if (!(cin>>a) || a>2 || a< -2) return 1;
    for (int i=1;i<32;i+=2) inv32[i]=power(i,15,32);
    for (int i=1;i<N;++i) if(i%89) inv89[i]=power(i,N-89-1,N);
    for (int i=1;i<89;++i) chi89[i]=power(i,44,89)==1?1:-1;
    for (int i=1;i<17;++i) chi17[i]=power(i,8,17)==1?1:-1;
    assert(symbol(0,1,true)==0);
    cout<<"p n four_linear four_quadratic coefficient"<<endl;
    for (int p=3;p<=(quick?47:1000);p+=2) {
        bool prime=true;
        for (int j=3;j*j<=p;j+=2) if (!(p%j)) prime=false;
        if (prime && p!=17 && p!=89) run(p);
    }
}
