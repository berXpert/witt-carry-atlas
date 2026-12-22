// Compile with C++17 and GMP. Input lines: word (or -), inclusive degree cutoff.
// A and B at t=0 use the existing Atlas evaluator. For t=1+s we recompute
// the sum by integer ghosts, including the two terminal zero digits.
#define WITT_SUFFIX_NO_MAIN
#include "../exploration/fast_suffix.cpp"

Rows centered(std::string w, int cap) {
    w += "00";
    const int n = cap+1;
    std::vector<U> p(w.size()+2,1);
    for (size_t j=1; j<p.size(); ++j) p[j]=3*p[j-1];
    Row input(n), first(n);
    input[0]=input[1]=first[1]=1;
    first[0]=2; // (1+s) and (2+s) as integral polynomials
    Rows outputs{first};
    Row A;
    for (size_t i=1; i<=w.size(); ++i) {
        const U q = p[i], mod = 3*q;
        input=product(product(input,input,mod),input,mod);
        // Reps 0,1,2 also work for the constant digits. Use the complete
        // input ghost, so even the constant terms are computed by division.
        U scalar=1;
        for (size_t j=1; j<=i; ++j) {
            U v=w[j-1]-'0', m=p[i-j+1];
            // Each product fits in 128 bits (m <= 3^30). The cube
            // before reduction can already require 132 bits at m=3^28.
            for (size_t l=j; l<i; ++l) v=(Wide(v)*v % m)*v % m;
            scalar=(scalar+p[j]*v)%mod;
        }
        for (size_t j=0; j<i; ++j) {
            auto &a=outputs[j];
            U m=p[i-j+1];
            a=product(product(a,a,m),a,m);
        }
        Row next(n);
        for (int k=0; k<n; ++k) {
            U known=0;
            for (size_t j=0; j<i; ++j) known+=p[j]*outputs[j][k];
            U residual=(input[k]+(k==0 ? scalar : 0)+mod-known%mod)%mod;
            assert(residual%q==0);
            next[k]=residual/q;
        }
        if (i+1==w.size()) A=next;
        outputs.push_back(std::move(next));
    }
    Row B=outputs.back();
    for (int k=0; k<n; ++k) B[k]=(B[k]+3-A[k])%3;
    return {A,B};
}

int main() {
    std::string w;
    int cap;
    while (std::cin>>w>>cap) {
        if (w=="-") w.clear();
        if (cap<1 || cap>=65536 || w.size()>28 ||
            w.find_first_not_of("012")!=std::string::npos) return 2;
        for (const auto& rows : {compute(w,cap,2),centered(w,cap)}) {
            for (const auto& row : rows) {
                for (auto a : row) std::cout<<a;
                std::cout<<" ";
            }
        }
        std::cout<<"\n";
    }
}
