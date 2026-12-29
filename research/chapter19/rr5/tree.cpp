// More than thirteen thousand coefficients at each leaf, sharing integral powers down
// the binary tree. Same modular lifts as exploration/fast_suffix.cpp.
#define WITT_SUFFIX_NO_MAIN
#include "../../../exploration/fast_suffix.cpp"
#include <algorithm>
#include <array>
#include <string>

constexpr int N=13122, M=2187, D=4374;
using Table=std::array<Rows,17>;
Table powers;
U p3[19];
std::string prefix;

Row coordinate(int i) {
    Row r(N);
    const U q=p3[i];
    for (int k=1;k<N;++k) {
        U v=0;
        for (int j=0;j<i;++j) v+=p3[j]*powers[j][i-j-1][k];
        const U delta=(q==(U)k);
        assert((v+q-delta)%q==0);
        r[k]=(3-((v+3*q-delta)/q)%3)%3;
    }
    return r;
}

void lift(int j,Row a) {
    for(int t=1;t<=17-j;++t) {
        U mod=p3[t+1];
        a=product(product(a,a,mod),a,mod);
        powers[j][t-1]=a;
    }
}

// After stripping t^4374 and t^8748 from A and B, G=sA and
// F=sB-A^2. The head is that of G^5 sB + t^(-4374) F^3.
void leaf(const std::string& w,const Row& a,Row b) {
    for(int i=0;i<N;++i) b[i]=(b[i]+3-a[i])%3;
    U x=a[D], s=b[2*D];
    assert(x);
    std::string slots;
    for(int t=M/3;t;t/=3) {
        slots+=char('0'+a[3*M-t]);
        slots+=char('0'+b[5*M-t]);
    }
    for(int i=0;i<3*M;++i) {
        int t=3*M-i;
        if(t>M) assert(!a[i]);
        while(t%3==0) t/=3;
        if(t!=1) assert(!a[i]);
    }
    for(int i=0;i<5*M;++i) {
        int t=5*M-i;
        if(t>M) assert(!b[i]);
        while(t%3==0) t/=3;
        if(t!=1) assert(!b[i]);
    }
    if(!s) {
        std::cout<<w<<" "<<x<<" 0 "<<slots<<" - -\n";
        return;
    }
    Row g(D),u(D),cube(D);
    for(int i=0;i<D;++i) {
        g[i]=s*a[D+i]%3;
        u[i]=s*b[2*D+i]%3;
        if(3*i<D) cube[3*i]=g[i];
    }
    Row square=product(g,g,3);
    Row h=product(product(cube,square,3),u,3);
    for(int i=0;3*i<2*D;++i) {
        U f=(u[i]+3-square[i])%3;
        if(3*i<D) assert(!f);
        else h[3*i-D]=(h[3*i-D]+f)%3;
    }
    int r=0;
    while(r<D && !h[r]) ++r;
    std::cout<<w<<" "<<x<<" "<<s<<" "<<slots<<" "<<7*D+r<<" "<<(r==D?0:h[r])<<"\n";
}

void walk(int i,std::string& w) {
    Row a=coordinate(i);
    if(i==16) {
        lift(16,a);
        leaf(w,a,coordinate(17));
        return;
    }
    for(char c:std::string("12")) {
        if(w.size()<prefix.size() && prefix[w.size()]!=c) continue;
        a[0]=c-'0';
        lift(i,a);
        w+=c;
        walk(i+1,w);
        w.pop_back();
    }
}

int main(int argc,char**argv) {
    if(argc!=2) return 2;
    prefix=argv[1];
    if(prefix.size()>15 || prefix.find_first_not_of("12")!=std::string::npos) return 2;
    p3[0]=1;
    for(int i=1;i<=18;++i) p3[i]=3*p3[i-1];
    for(int i=0;i<17;++i) powers[i].resize(17-i);
    Row a(N);
    a[0]=a[1]=1;
    lift(0,a);
    std::string w;
    walk(1,w);
}
