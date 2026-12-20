// Optional accelerator for the integer-ghost suffix checks. Requires GMP.
// Compile with g++ -O3 -std=c++17 fast_suffix.cpp -lgmp -o fast_suffix
// Each line of stdin gives a word (or - for empty), cutoff and row count.
// Each line of stdout gives the difference coordinates as strings of trits.
#include <gmp.h>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <string>
#include <vector>
using U = uint64_t;
using Wide = __uint128_t;
using Row = std::vector<U>;
using Rows = std::vector<Row>;

// Pack with enough bits to prevent carries between convolution coefficients.
// Remove initial zero coefficients before multiplying. A power whose
// first possible degree is beyond the cutoff contributes nothing.
template <class Slot>
Row packed(const Row& a, const Row& b, U mod, size_t i, size_t j) {
    const size_t n=a.size()-i-j;
    std::vector<Slot> buf(n);
    mpz_t x, y;
    mpz_inits(x, y, nullptr);
    for (size_t k=0; k<n; ++k) buf[k]=a[i+k];
    mpz_import(x,n,-1,sizeof(Slot),0,0,buf.data());
    if (&a==&b) mpz_mul(x,x,x);
    else {
        for (size_t k=0; k<n; ++k) buf[k]=b[j+k];
        mpz_import(y,n,-1,sizeof(Slot),0,0,buf.data());
        mpz_mul(x,x,y);
    }
    mpz_fdiv_r_2exp(x,x,8*sizeof(Slot)*n);
    size_t used=0;
    mpz_export(buf.data(),&used,-1,sizeof(Slot),0,0,x);
    mpz_clears(x,y,nullptr);
    Row out(a.size());
    for (size_t k=0; k<used; ++k) out[i+j+k]=buf[k]%mod;
    return out;
}

Row product(const Row& a, const Row& b, U mod) {
    size_t i=0, j=0, n=a.size();
    while(i<n && !a[i]) ++i;
    while(j<n && !b[j]) ++j;
    if (i+j>=n) return Row(n);
    // Inputs are reduced modulo mod or a smaller power of three.
    // The limit on word length guarantees 2^16 * 3^62 < 2^128.
    Wide bound=Wide(n-i-j)*mod*mod;
    if (bound <= (Wide(1)<<32)) return packed<uint32_t>(a,b,mod,i,j);
    if (bound <= (Wide(1)<<64)) return packed<uint64_t>(a,b,mod,i,j);
    return packed<Wide>(a,b,mod,i,j);
}

void advance(Rows& powers, U mod) {
    for (auto& a:powers) a=product(product(a,a,mod),a,mod);
}

Rows compute(std::string word, int cap, int count) {
    // Index i stores the current lift of coordinate i, repeatedly cubed.
    // Reducing a power modulo 3^s before cubing preserves it modulo 3^(s+1).
    const int len=word.size(), n=cap+1;
    word.append(count,'0');
    const int last=word.size();
    std::vector<U> p(last+1,1);
    for (int i=1;i<=last;++i) p[i]=3*p[i-1];
    Rows powers(1,Row(n)), suffix;
    powers[0][0]=powers[0][1]=1;
    for (int i=1;i<=last;++i) {
        const U q=p[i];
        for (int j=0;j<i;++j) {
            U mod=3*p[i-j];
            auto& a=powers[j];
            a=product(product(a,a,mod),a,mod);
        }
        Row a(n);
        a[0]=word[i-1]-'0';
        for (int k=1;k<n;++k) {
            U sum=0;
            for (int j=0;j<i;++j) sum+=p[j]*powers[j][k];
            const U delta=(q==(U)k);
            assert((sum+q-delta)%q==0);
            a[k]=(3-((sum+3*q-delta)/q)%3)%3;
        }
        if (i>len) suffix.push_back(a);
        powers.push_back(std::move(a));
    }
    // Reconstruct suffix - V(suffix) from its integral ghosts.
    const U mod=p[count];
    Rows in, out, result;
    Row prev(n);
    for (int k=0;k<count;++k) {
        advance(in,mod);
        advance(out,mod);
        in.push_back(suffix[k]);
        Row a(n);
        for (int t=0;t<n;++t) {
            Wide lhs=0, rhs=3*prev[t];
            for (int i=0;i<=k;++i) lhs+=Wide(p[i])*in[i][t];
            for (int i=0;i<k;++i) rhs+=Wide(p[i])*out[i][t];
            prev[t]=lhs%mod;
            U rem=(prev[t]+mod-rhs%mod)%mod;
            assert(rem%p[k]==0);
            a[t]=(rem/p[k])%3;
        }
        out.push_back(a);
        result.push_back(std::move(a));
    }
    return result;
}

#ifndef WITT_SUFFIX_NO_MAIN
int main() {
    std::string w;
    int cap,count;
    while (std::cin>>w>>cap>>count) {
        if (w=="-") w.clear();
        if (cap<1 || cap>=65536 || count<1 || count>30 || w.size()+count>30 ||
            w.find_first_not_of("012")!=std::string::npos) return 2;
        for (const auto& r:compute(w,cap,count)) {
            for (U a:r) std::cout<<char('0'+a);
            std::cout<<' ';
        }
        std::cout<<std::endl;
    }
}
#endif
