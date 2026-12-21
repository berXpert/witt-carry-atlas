// Centered integer ghosts in z=(t-1)^2. No excess or signed recurrence input.
// g++ -O3 -std=c++17 -fopenmp centered_audit.cpp -lgmp -o /tmp/centered-audit
#define WITT_SUFFIX_NO_MAIN
#include "../../exploration/fast_suffix.cpp"
#include <algorithm>

U inverse_unit(U a, U modulus) {
    // Bezout, modulus a power of three.
    int64_t r=modulus, s=a%modulus, x=0, y=1;
    while (s) {
        int64_t q=r/s;
        r-=q*s; std::swap(r,s);
        x-=q*y; std::swap(x,y);
    }
    assert(r==1);
    return x<0 ? x+int64_t(modulus) : x;
}

Row even_binomial(U q, size_t n, const Row& p) {
    // (1+s)^q - (-1+s)^q. Odd powers vanish for odd q.
    U mod=3*q, unit=1;
    int v=0;
    Row result(n);
    result[0]=2;
    for (U k=1; k<=std::min<U>(q,2*(n-1)); ++k) {
        U a=q-k+1, b=k;
        while (a%3==0) {a/=3; ++v;}
        while (b%3==0) {b/=3; --v;}
        assert(v>=0 && size_t(v)<p.size());
        unit=Wide(unit)*a%mod;
        unit=Wide(unit)*inverse_unit(b,mod)%mod;
        if (k%2==0) result[k/2]=Wide(2*unit)*p[v]%mod;
    }
    return result;
}

Row advance_power(Row& a, size_t n, U mod) {
    size_t m=std::min(n,3*a.size()-2);
    a.resize(m);
    Row b=product(a,a,mod);
    return product(b,a,mod);
}

int main(int argc, char** argv) {
    if (argc!=3) return 2;
    std::string w=argv[1];
    int cap=std::stoi(argv[2]);
    if (w=="-") w.clear();
    if (w.find_first_not_of("012")!=std::string::npos || w.size()>23 ||
        cap<2 || cap>2000000) return 2;
    w+="00";
    size_t n=cap/2+1;
    Row p(w.size()+2,1);
    for (size_t j=1; j<p.size(); ++j) p[j]=p[j-1]*3;
    Rows powers;
    Row A;
    int64_t constant=1;
    for (size_t i=1; i<=w.size(); ++i) {
        const U q=p[i], mod=3*q;
        const size_t count=std::min<U>(n,(q+1)/2);
        int digit=w[i-1]=='2' ? -1 : (w[i-1]-'0');
        constant+=digit*int64_t(q);
        Row rhs;
        #pragma omp parallel for schedule(dynamic)
        for (int j=0; j<int(i); ++j) {
            if (j==0) rhs=even_binomial(q,count,p);
            else powers[j-1]=advance_power(powers[j-1],count,p[i-j+1]);
        }
        rhs[0]=(int64_t(rhs[0])+constant+int64_t(mod))%int64_t(mod);
        for (size_t j=1; j<i; ++j) {
            const auto& a=powers[j-1];
            for (size_t h=0; h<a.size(); ++h)
                rhs[h]+=mod-p[j]*a[h];
        }
        for (auto& value:rhs) {
            assert(value%q==0);
            value=(value/q)%3;
        }
        if (i+1==w.size()) A=rhs;
        powers.push_back(std::move(rhs));
        if (cap>100000) std::cerr<<"row "<<i<<" of "<<w.size()<<"\n";
    }
    A.resize(n);
    Row& last=powers.back();
    last.resize(n);
    // A, B, and B-A^3 in the s variable, even coefficients only.
    for (size_t h=0; h<n; ++h) {
        U b=(last[h]+3-A[h])%3;
        U c=(b+3-(h%3==0 ? A[h/3] : 0))%3;
        std::cout<<A[h]<<b<<c<<'\n';
    }
}
