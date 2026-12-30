// Integer ghost recurrence as in ancestry/scan.cpp. Up through length 17
// the companion has at most 21 digits and the initial moduli reach 3^23.
#include <algorithm>
#include <cassert>
#include <cstdint>
#include <cstdlib>
#include <gmpxx.h>
#include <iostream>
#include <string>
#include <vector>

using U = uint64_t;
using P = std::vector<U>;
using State = std::vector<P>;
int cap, n, mode;
U pow3[24] = {1};

P cube(const P& row, U modulus) {
    size_t len = row.size();
    while (len && !row[len-1]) --len;
    if (!len) return P(cap);
    const U high = *std::max_element(row.begin(), row.begin()+len);
    assert(high < (U(1)<<35) && len <= 65536);
    // At most len^2 triples per coefficient. For large inputs use
    // 18 bytes since 2^32 * (2^35)^3 = 2^137 < 2^144.
    size_t width = 18;
    if(high < (U(1)<<32)) {
        __uint128_t bound = __uint128_t(len)*len*high*high*high;
        width = 1;
        while (bound>>8) { ++width; bound >>= 8; }
        assert(width <= 16);
    }
    std::vector<unsigned char> bytes(cap*width);
    for (size_t i=0; i<len; ++i)
        for (size_t j=0; j<std::min<size_t>(5,width); ++j)
            bytes[i*width+j] = (row[i]>>(8*j)) & 255;
    mpz_class x;
    mpz_import(x.get_mpz_t(), len,-1,width,-1,0,bytes.data());
    mpz_pow_ui(x.get_mpz_t(), x.get_mpz_t(), 3);
    mpz_fdiv_r_2exp(x.get_mpz_t(),x.get_mpz_t(),8*width*cap);
    size_t used=0;
    mpz_export(bytes.data(), &used,-1,width,-1,0,x.get_mpz_t());
    P result(cap);
    for (size_t i=0; i<used; ++i) {
        __uint128_t value=0;
        for (size_t j=width;j>0;--j) {
            if (width>16 && j==10) value%=modulus;
            value=value*256+bytes[i*width+j-1];
        }
        result[i] = value%modulus;
    }
    return result;
}

State child(const State& s,int digit) {
    assert(s.size()>1);
    P y=s[0];
    y[0]=digit;
    State out;
    for (size_t j=1; j<s.size(); ++j) {
        U modulus=pow3[j+1];
        y=cube(y,modulus);
        P z(cap);
        for (int k=1; k<cap; ++k) {
            U value=s[j][k]+modulus-y[k];
            assert(value%3==0);
            z[k]=(value%modulus)/3;
        }
        out.push_back(std::move(z));
    }
    return out;
}

int order(const P& f) {
    for (int i=1;i<cap;++i) if (f[i]%3) return i;
    return 0;
}

struct Job { int index,m,b; };
std::vector<Job> jobs;

void measure(const State& s, const P& X, Job job) {
    auto [i,m,b]=job;
    const P& S=s[0];
    assert(order(S)==m);
    if (mode==2) {
        auto zero=child(s,0);
        P B=zero[0];
        for (int j=1;j<cap;++j) B[j]=(B[j]+3-S[j])%3;
        if (b==1) {
            // v ends in a unit. Read A(v)^5+B(v)^3 below depth 6m.
            assert(3*order(B)==5*m);
            std::vector<int> sq;
            for (int j=0;j<m;++j) {
                int val=0;
                for (int a=0;a<=j;++a) val+=(S[m+a]%3)*(S[m+j-a]%3);
                sq.push_back(val%3);
                val=(j%3==0 ? B[(5*m+j)/3]%3 : 0);
                for (int a=0;3*a<=j;++a) val+=sq[j-3*a]*(S[m+a]%3);
                if (val%3) {
                    std::cout<<i<<" "<<j<<"\n";
                    return;
                }
            }
        } else {
            // v=w0. Here s represents w with ord(A)=ord(B)=m.
            assert(order(B)==m && order(zero[0])==m);
            for (int j=0;3*j<m;++j) if (S[m+j]%3!=B[m+j]%3) {
                std::cout<<i<<" "<<3*j<<"\n";
                return;
            }
        }
        std::cout<<i<<" "<<-1<<"\n";
        return;
    }
    if (mode==1) {
        // Infer the delayed digit independently of the prediction.
        State z=child(s,0);
        P B=z[0];
        for (int j=1;j<cap;++j) B[j]=(B[j]+3-S[j])%3;
        assert(order(B)==2*m);
        int p=order(child(s,1)[0]), q=order(child(s,2)[0]);
        assert(p && q && p!=q && std::min(p,q)==2*m);
        int t=p>q?1:2;
        int f=order(child(child(z,3-t),3-t)[0]);
        int g=order(child(child(child(z,t),t),0)[0]);
        assert(f && g);
        std::cout <<i<<" "<<m<<" "<<p<<" "<<q<<" "<<f<<" "<<g<<"\n";
        return;
    }
    // Recompute the short-window offsets used by census13/check.py.
    State e=child(s,b);
    const P& E=e[0];
    assert(m%6==0 && order(X)==m/6);
    if (mode==3 && 2*order(E)!=5*m) {
        // Includes no witness below 3m. Either way the required equality fails.
        std::cout<<i<<" "<<-1<<"\n";
        return;
    }
    assert(2*order(E)==5*m);
    std::vector<int> sq;
    for (int j=0; j<m/2; ++j) {
        int val=0;
        for (int a=0;a<=j;++a) val+=(S[m+a]%3)*(S[m+j-a]%3);
        sq.push_back(val%3);
        val=0;
        for (int a=0;a<=j;++a) val+=sq[a]*(E[5*m/2+j-a]%3);
        if (j%27==0) val+=3-X[m/6+j/27]%3;
        if (val%3) {
            std::cout<<i<<" "<<j<<"\n";
            return;
        }
    }
    std::cerr<<"Unresolved at 5m: "<<n<<" "<<i<<" "<<m<<"\n";
    std::abort();
}

void visit(const State& s, int k, size_t first, size_t last, const P* X) {
    if (k==n-3) X=&s[0];
    if (k==n) {
        assert(X && first+1==last);
        measure(s,*X,jobs[first]);
        return;
    }
    for (size_t i=first; i<last;) {
        int divisor=pow3[n-1-k], prefix=jobs[i].index/divisor;
        size_t j=i+1;
        while (j<last && jobs[j].index/divisor==prefix) ++j;
        visit(child(s,prefix%3),k+1,i,j,X);
        i=j;
    }
}

int main(int argc,char** argv) {
    assert(argc==4);
    n=std::stoi(argv[1]); cap=std::stoi(argv[2]); mode=std::stoi(argv[3]);
    assert(n>=3 && n<=17 && cap>=2 && cap<=65536 && (mode>=0 && mode<=3));
    for (int i=1;i<=23;++i) pow3[i]=3*pow3[i-1];
    int i,m,b;
    while (std::cin>>i>>m>>b) {
        assert(i>=0 && U(i)<pow3[n] && (jobs.empty() || jobs.back().index<i));
        assert(m>0 && m*(mode==1?8:(mode==2?2:3))<=cap && (b==1 || b==2));
        jobs.push_back({i,m,b});
    }
    State s;
    P y{1,1};
    for (int j=1; j<=n+(mode==1?5:2); ++j) {
        U modulus=pow3[j+1];
        y=cube(y,modulus);
        P z(cap);
        for (int k=1;k<cap && U(k)<pow3[j];++k) {
            assert(y[k]%3==0);
            z[k]=(modulus-y[k])%modulus/3;
        }
        s.push_back(std::move(z));
    }
    visit(s,0,0,jobs.size(),nullptr);
}
