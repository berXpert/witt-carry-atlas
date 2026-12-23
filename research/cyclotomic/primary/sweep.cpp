// Exact twisted Manin edges, projected to the first cyclotomic layer.
#include <cassert>
#include <iostream>
#include <utility>
#include <vector>
using namespace std;
using Z = long long;
int base32[48], inverse32[32], inv64[64], inv289[289];
int edge[96*306];
bool known[96*306];
vector<pair<int,int>> twist;

void inverses(int n, int *v) {
    for (int a=1; a<n; ++a)
        for (int b=1; b<n; ++b)
            if (a*b%n == 1) v[a]=b;
}

int chart(int c, int d, int p, int n, const int *inv) {
    c %= n; d %= n;
    if (c%p) return inv[c]*d%n;
    assert(d%p);
    return n+(c*inv[d]%n)/p;
}

// 8 times the symbol at a/b, by translating level 32. a,b nonnegative.
int direct(Z a, Z b) {
    int total=0;
    for (auto [u,chi]:twist) {
        Z x=136*a+u*b, y=136*b;
        int r=1, s=0;
        while (y) {
            Z q=x/y;
            int t=(r+(q%32)*s)%32;
            total+=chi*base32[chart(t,s,2,32,inverse32)];
            r=s; s=t;
            x%=y; swap(x,y);
        }
    }
    return total;
}

int symbol(int a, int b, bool verify) {
    int x=a, y=b, h=0, k=1, r=1, s=0, out=0;
    while (y) {
        int q=x/y, t=r+q*s, v=h+q*k;
        int key=306*chart(t,s,2,64,inv64)+chart(t,s,17,289,inv289);
        if (!known[key]) {
            edge[key]=direct(v,t)-direct(k,s);
            known[key]=true;
        }
        out+=edge[key];
        x%=y; swap(x,y);
        h=k; k=v; r=s; s=t;
    }
    if (verify) assert(out==direct(a,b));
    return out;
}

Z power(Z a, int e, int m) {
    Z b=1;
    for (;e;e/=2,a=a*a%m) if(e%2) b=b*a%m;
    return b;
}

void second(int p) {
    int n=p*p, m=p*n;
    vector<Z> theta(n);
    for (int a=1;a<=m/2;++a) if (a%p) {
        // a^(p-1) = (1+p)^d mod p^3, d = j (p-1) mod p^2.
        Z u=power(a,p-1,m);
        Z w=(u-1)/p;
        assert(u%p==1);
        Z d=(w-p*(w%p)*((w%p)-1)/2)%n;
        // Direct inverse of p-1 mod p^2 is -(p+1).
        int j=((-d*(p+1))%n+n)%n;
        assert(power(1+p,(Z)j*(p-1)%n,m)==u);
        theta[j]+=symbol(a,m,true);
    }
    Z s=0,t=0,v=0;
    for (Z j=0;j<n;++j) {
        s+=theta[j]; t+=j*theta[j]; v+=j*(j-1)/2*theta[j];
    }
    assert(s==0 && t%n==0);
    cout<<p<<" "<<t<<" "<<v<<" "<<(v%n+n)%n*power(8,p*(p-1)-1,n)%n<<"\n";
}

void run(int p) {
    int m=p*p;
    vector<Z> theta(p);
    for (int a=1; a<=m/2; ++a) if (a%p) {
        int j=(m+1-power(a,p-1,m))%m/p;
        theta[j]+=symbol(a,m,p<=31 || a==1 || a==m/2);
    }
    Z s=0, t=0, u=0;
    for (Z j=0;j<p;++j) {
        s+=theta[j]; t+=j*theta[j]; u+=j*(j-1)/2*theta[j];
    }
    assert(!s && t%p==0);
    int coeff=(u%p+p)%p * power(8,p-2,p)%p;
    cout<<p<<" "<<t<<" "<<u<<" "<<coeff<<"\n";
}

int main() {
    for (int &a:base32) if (!(cin>>a) || a>2 || a< -2) return 1;
    inverses(32,inverse32); inverses(64,inv64); inverses(289,inv289);
    for (int u=1;u<136;u+=2) if (u%17)
        twist.push_back({u,(u%8==1 || u%8==7 ? 1:-1)*(power(u,8,17)==1 ? 1:-1)});
    assert(twist.size()==64 && direct(0,1)==0);
    cout<<"p eight_linear eight_quadratic coefficient_mod_p\n";
    for (int p=5;p<=1000;p+=2) {
        bool prime=true;
        for (int j=3;j*j<=p;j+=2) if (!(p%j)) prime=false;
        if (prime && p!=17) run(p);
    }
    cout<<"p eight_linear eight_quadratic coefficient_mod_p_squared\n";
    second(19);
    second(61);
}
