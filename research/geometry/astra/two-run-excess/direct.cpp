// Local Witt ghosts for (1,w,0,...)+[t] at t=0 or t=1.  C++17 + GMP.
// Usage: direct WORD CENTER INCLUSIVE_CAP   (stdout: A in ascending trits)
// Compile with assertions. See replay.md for precision and slot bounds.
#include <gmp.h>
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <string>
#include <vector>

#ifdef NDEBUG
#error "The division and compression checks require assertions"
#endif

using U = uint64_t;
using Wide = __uint128_t;
using Row = std::vector<U>;
constexpr size_t max_cap = 8'600'000;
constexpr size_t max_index = 29;
constexpr auto p = [] {
    std::array<U, max_index+2> a{1};
    for (size_t i=1; i<a.size(); ++i) a[i]=3*a[i-1];
    return a;
}();

template<class Slot>
Row packed(const Row& a, const Row& b, size_t n, U m) {
    std::vector<Slot> buf(n);
    mpz_t x,y;
    mpz_inits(x,y,nullptr);
    auto read = [&](mpz_t z, const Row& row) {
        const size_t len=std::min(n,row.size());
        std::copy_n(row.begin(),len,buf.begin());
        mpz_import(z,len,-1,sizeof(Slot),0,0,buf.data());
    };
    read(x,a);
    if (&a==&b) mpz_mul(x,x,x);
    else {
        read(y,b);
        mpz_mul(x,x,y);
    }
    mpz_fdiv_r_2exp(x,x,n*8*sizeof(Slot));
    size_t used=0;
    mpz_export(buf.data(),&used,-1,sizeof(Slot),0,0,x);
    mpz_clears(x,y,nullptr);
    Row out(n);
    for (size_t i=0; i<used; ++i) out[i]=buf[i]%m;
    return out;
}

Row product(const Row& a, const Row& b, size_t n, U m) {
    assert(m<=p[30] && n<=max_cap+1);
    const Wide bound=Wide(std::min({a.size(),b.size(),n}))*m*m;
    if (bound<=(Wide(1)<<32)) return packed<uint32_t>(a,b,n,m);
    if (bound<=(Wide(1)<<64)) return packed<U>(a,b,n,m);
    assert(bound<(Wide(1)<<119));
    return packed<Wide>(a,b,n,m);
}

// For P = f^(3^r), P[k] is divisible by 3^max(0,r-v3(k)) for k>0.
// Store the quotient, modulo 3^(1+min(r,v3(k))). Keep P[0] separately.
struct Power {
    U constant=0;
    std::vector<uint8_t> small;
    std::vector<uint32_t> big;
    size_t size() const { return small.size(); }
    void resize(size_t n) {
        small.resize(n);
        big.resize((n-1)/81+1);
    }
    U get(size_t k) const {
        return k%81 ? small[k] : (k ? big[k/81] : constant);
    }
    void put(size_t k,U c) {
        if (k%81) { assert(c<81); small[k]=uint8_t(c); }
        else if (k) { assert(c<p[15]); big[k/81]=uint32_t(c); }
        else constant=c;
    }
};

using Val = std::vector<uint8_t>;
U divisor(int r, size_t k, const Val& v) {
    return k && r>v[k] ? p[r-v[k]] : 1;
}

// Terms off the stride 3^d contribute linearly, 3*A^2*B. Within
// valuation l, multiply the stored quotients by A^2 mod 3^(l+1).
void off_stride(Power& row, const Row& square, int r, int d, int l) {
    const size_t n=row.size(), step=p[l], stride=p[r-l];
    const U m=p[l+1];
    const size_t len=(n-1)/stride+1;
    Row kernel(len);
    for (size_t j=0; j<len; ++j) kernel[j]=square[j*(stride/p[d])]%m;
    while (kernel.size()>1 && !kernel.back()) kernel.pop_back();
    if (kernel.size()==1 && kernel[0]==1) return;
    if (kernel.size()<=64) {
        // Descending order preserves every source needed later.
        for (size_t i=(n-1)/step; i>0; --i) if (i%3) {
            const size_t k=i*step, count=std::min(kernel.size(),k/stride+1);
            U s=0;
            for (size_t j=0; j<count; ++j) s+=kernel[j]*row.get(k-j*stride);
            row.put(k,s%m);
        }
    } else {
        for (size_t offset=step; offset<stride && offset<n; offset+=step) {
            if (offset%m==0) continue;
            const size_t count=(n-1-offset)/stride+1;
            Row slice(count);
            for (size_t j=0; j<count; ++j) slice[j]=row.get(offset+j*stride);
            Row out=product(kernel,slice,count,m);
            for (size_t j=0; j<count; ++j) row.put(offset+j*stride,out[j]);
        }
    }
}

// Cube P mod 3^(r+2) from P mod 3^(r+1). Split P=A+B at stride 3^d.
void cube(Power& row, int r, size_t limit, const Val& v) {
    const int d=(r+1)/2;
    const U m=p[r+2];
    const size_t step=p[d], n=std::min(limit,3*row.size()-2);
    const size_t len=(n-1)/step+1;
    Row a((row.size()-1)/step+1);
    for (size_t j=0; j<a.size(); ++j)
        a[j]=row.get(j*step)*divisor(r,j*step,v);
    Row square=product(a,a,std::min(len,2*a.size()-1),m);
    Row on=product(square,a,len,m);
    square.resize(len);
    row.resize(n);
    for (size_t j=0; j<len; ++j) {
        const U scale=divisor(r+1,j*step,v);
        assert(on[j]%scale==0);
        row.put(j*step,on[j]/scale);
    }
    for (int l=0; l<d && p[l]<n; ++l) off_stride(row,square,r,d,l);
}

// For k<q=3^j, binom(q,k) = (q/k) binom(q-1,k-1). Invert only
// k/3^v, with v=v3(k). The running binomial uses Pascal's identity.
U inverse(U x, U m) {
    x%=m;
    if (m==3) return x;
    int64_t a=m,b=x,u=0,v=1;
    while (b) {
        const int64_t k=a/b;
        a-=k*b; std::swap(a,b);
        u-=k*v; std::swap(u,v);
    }
    assert(a==1);
    return u<0 ? U(u+int64_t(m)) : U(u);
}

Row input(U q, size_t cap, bool center, int64_t tail, const Val& v) {
    const U m=3*q;
    const size_t top=std::min<U>(q-1,cap);
    Row rhs(1+(center ? top/2 : top));
    rhs[0]=U(int64_t(m)+tail+(center ? 3 : 0))%m;
    U prev=1;
    for (size_t k=1; k<=top; ++k) {
        const U f=p[v[k]], low=3*f;
        const U c=(prev%low*inverse(k/f,low)%low)*(q/f);
        if (!center) rhs[k]=m-c;
        else if (!(k%2)) rhs[k/2]=2*c%m;
        prev=(c+m-prev)%m;
    }
    return rhs;
}

std::string direct(std::string word, bool center, size_t cap) {
    Val v(cap+1);
    for (size_t k=3; k<=cap; k+=3) v[k]=1+v[k/3];
    word+='0';
    int64_t tail=0;
    std::vector<Power> rows(word.size()+1);
    for (size_t j=1; j<=word.size(); ++j) {
        const U q=p[j],m=3*q;
        tail+=int64_t(q)*(word[j-1]=='2' ? -1 : word[j-1]-'0');
        Row rhs=input(q,cap,center,tail,v);
        for (size_t i=1; i<j; ++i) {
            Power& a=rows[i];
            const int age=int(j-i);
            cube(a,age-1,rhs.size(),v);
            for (size_t k=0; k<a.size(); ++k) {
                const U c=a.get(k)*divisor(age,k,v);
                assert(c<p[age+1]);
                rhs[k]+=m-p[i]*c;
            }
        }
        rows[j].resize(rhs.size());
        for (size_t k=0; k<rhs.size(); ++k) {
            assert(rhs[k]%q==0);
            rows[j].put(k,(rhs[k]/q)%3);
        }
    }
    std::string out(cap+1,'0');
    for (size_t k=0; k<rows.back().size(); ++k)
        out[center ? 2*k : k]+=char(rows.back().get(k));
    return out;
}

#ifndef TWO_RUN_NO_MAIN
int main(int argc,char** argv) {
    if (argc!=4) return 2;
    const std::string w=argv[1],c=argv[2];
    const size_t cap=std::stoull(argv[3]);
    if (w.size()>=max_index || w.find_first_not_of("012")!=std::string::npos ||
        (c!="0" && c!="1") || cap>max_cap) return 2;
    std::cout<<direct(w,c=="1",cap)<<'\n';
}
#endif
