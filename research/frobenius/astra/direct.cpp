// Exact local Witt ghosts for arbitrary ternary interiors at t=1+s.
// Compile with C++17 and GMP. Each input line is a word and a cutoff in s.
#include <gmp.h>
#include <algorithm>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <string>
#include <vector>

using U = uint64_t;
using W = __uint128_t;
using Row = std::vector<U>;

template<class Slot>
Row packed(const Row& a, const Row& b, size_t n, U mod) {
    std::vector<Slot> buf(n);
    mpz_t x,y;
    mpz_inits(x,y,nullptr);
    auto read = [&](mpz_t v, const Row& r) {
        std::copy(r.begin(),r.end(),buf.begin());
        mpz_import(v,r.size(),-1,sizeof(Slot),0,0,buf.data());
    };
    read(x,a);
    if (&a==&b) mpz_mul(x,x,x);
    else {
        read(y,b);
        mpz_mul(x,x,y);
    }
    mpz_fdiv_r_2exp(x,x,8*sizeof(Slot)*n);
    size_t used=0;
    mpz_export(buf.data(),&used,-1,sizeof(Slot),0,0,x);
    mpz_clears(x,y,nullptr);
    Row r(n);
    for(size_t i=0;i<used;++i) r[i]=buf[i]%mod;
    while(r.size()>1 && !r.back()) r.pop_back();
    return r;
}

Row mul(const Row& a,const Row& b,size_t limit,U m) {
    size_t n=std::min(limit,a.size()+b.size()-1);
    W bound=W(std::min(a.size(),b.size()))*m*m;
    if(bound<=W(1)<<32) return packed<uint32_t>(a,b,n,m);
    if(bound<=W(1)<<64) return packed<U>(a,b,n,m);
    return packed<W>(a,b,n,m);
}

// 1+(1+s)^q+(1-s)^q in z=s^2. Strip powers of 3 before division.
Row input(U q,size_t n) {
    U m=3*q,unit=1;
    Row out(n);
    out[0]=3;
    int v=0;
    for(U i=1;i<=std::min<U>(q,2*(n-1));++i) {
        U a=q+1-i,b=i;
        while(a%3==0) { a/=3; ++v; }
        while(b%3==0) { b/=3; --v; }
        assert(v>=0);
        U inv=b%3;
        // Double the number of correct ternary digits each iteration.
        for(int j=0;j<5;++j) inv=W(inv)*(2+m-W(b)*inv%m)%m;
        unit=W(unit)*a%m*inv%m;
        if(i%2==0) {
            U c=2*unit%m;
            for(int j=0;j<v;++j) c=3*c%m;
            out[i/2]=c;
        }
    }
    return out;
}

void check(const std::string& word, size_t n,bool seed) {
    std::vector<Row> rows;
    U q=1; int64_t tail=0;
    Row A;
    for(char digit:word+(seed ? "" : "00")) {
        q*=3;
        U m=3*q;
        tail+=(digit=='2' ? -int64_t(q) : int64_t(q)*(digit-'0'));
        Row rem=input(q,n);
        rem[0]=(rem[0]+U(int64_t(m)+tail))%m;
        U scale=1;
        for(auto& a:rows) {
            scale*=3;
            U mod=m/scale;
            a=mul(mul(a,a,n,mod),a,n,mod);
            for(size_t i=0;i<a.size();++i) rem[i]+=m-scale*a[i];
        }
        for(U& c:rem) {
            assert(c%q==0);
            c=c/q%3;
        }
        while(rem.size()>1 && !rem.back()) rem.pop_back();
        if(rows.size()+(seed ? 2 : 0)==word.size()) A=rem;
        rows.push_back(std::move(rem));
    }
    if(seed) {
        rows[rows.size()-2]=std::move(A);
        for(size_t j=rows.size()-2;j<rows.size();++j) {
            for(size_t i=1;i<rows[j].size();++i) {
                if(rows[j][i]) std::cout<<2*i<<" "<<rows[j][i]<<" ";
            }
            std::cout<<std::endl;
        }
        return;
    }
    A.resize(n);
    Row B=rows.back();
    B.resize(n);
    for(size_t i=0;i<n;++i) B[i]=(B[i]+3-A[i])%3;
    Row delta=B;
    for(size_t i=0;3*i<n;++i) delta[3*i]=(delta[3*i]+3-A[i])%3;
    std::cout<<word<<" "<<2*(n-1);
    for(const Row* r:{&A,&B,&delta}) {
        size_t i=0;
        while(i<n && !(*r)[i]) ++i;
        if(i==n) std::cout<<" >"<<2*(n-1);
        else std::cout<<" "<<2*i<<((*r)[i]==1 ? "+" : "-");
    }
    std::cout<<std::endl;
}

int main(int argc,char** argv) {
    bool seed=argc==2 && std::string(argv[1])=="--seed";
    if(argc>1 && !seed) return 2;
    std::string w;
    int cap;
    while(std::cin>>w>>cap) {
        if(w.size()>25 || w.find_first_not_of("012")!=std::string::npos ||
           cap<0 || cap>2000000) return 2;
        if(seed && (w.size()<2 || w.find_first_not_of("1")!=std::string::npos)) return 2;
        check(w,cap/2+1,seed);
    }
}
