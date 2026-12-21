// Independent check by integral ghosts with balanced lifts and GMP.
// Arguments are a ternary interior word and the inclusive degree limit.
// Print each positive-coordinate response order and sign. For a cut before
// a nonzero digit, report the polynomial after removing that digit.
#include <algorithm>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <stdexcept>
#include <string>
#include <vector>
#include <gmp.h>
using U = uint64_t;
using W = __uint128_t;
using Row = std::vector<U>;

template<class Slot>
Row conv(const Row &a, const Row &b, size_t i, size_t j, U mod) {
    const size_t N = a.size(), n=N-i-j;
    std::vector<Slot> tmp(n);
    mpz_t x,y;
    mpz_inits(x,y,nullptr);
    for(size_t k=0;k<n;k++) tmp[k]=a[i+k];
    mpz_import(x,n,-1,sizeof(Slot),0,0,tmp.data());
    if (&a==&b) mpz_mul(x,x,x);
    else {
        for(size_t k=0;k<n;k++) tmp[k]=b[j+k];
        mpz_import(y,n,-1,sizeof(Slot),0,0,tmp.data());
        mpz_mul(x,x,y);
    }
    mpz_fdiv_r_2exp(x,x,8*sizeof(Slot)*n);
    size_t used=0;
    mpz_export(tmp.data(),&used,-1,sizeof(Slot),0,0,x);
    mpz_clears(x,y,nullptr);
    Row out(N);
    for(size_t k=0;k<used;k++) out[i+j+k]=tmp[k]%mod;
    return out;
}

Row product(const Row &a,const Row &b,U mod) {
    const size_t N=a.size();
    size_t i=0,j=0;
    while(i<N && a[i]==0) ++i;
    while(j<N && b[j]==0) ++j;
    if (i+j>=N) return Row(N);
    const W bound=W(N-i-j)*mod*mod;
    if(bound<(W(1)<<32)) return conv<uint32_t>(a,b,i,j,mod);
    if(bound<(W(1)<<64)) return conv<uint64_t>(a,b,i,j,mod);
    return conv<W>(a,b,i,j,mod);
}

int main(int argc,char**argv){
    if(argc!=3) return 2;
    std::string w=argv[1];
    int cap=std::stoi(argv[2]);
    if(w.size()>28 || w.find_first_not_of("012")!=std::string::npos ||
       cap<1 || cap>550000) return 2;
    w+='0';
    // For j<=29, n*(3^(j+1))^2 < 2^116. All positive-degree
    // ghost sums fit in 64 bits since 29*3^30 < 2^53.
    const int last=int(w.size());
    std::vector<U> p(last+2,1);
    for(int i=1;i<=last+1;i++) p[i]=3*p[i-1];
    std::vector<Row> sums(last+1,Row(cap+1));
    Row current(cap+1);
    current[0]=current[1]=1;
    for(int i=0;i<=last;i++){
        if(i){
            int order=0,sign=0;
            current[0]=w[i-1]=='2'?8:w[i-1]-'0';
            for(int k=1;k<=cap;k++){
                U v=sums[i][k]+3*p[i]-(p[i]==U(k));
                if(v%p[i]) throw std::runtime_error("Witt division");
                U t=(3-(v/p[i])%3)%3;
                current[k]=(t==2?8:t); // -1 modulo 9 for the first cube
                if(!order && t){ order=k;sign=t==2?-1:1; }
            }
            std::cout<<i<<" "<<order<<" "<<sign<<std::endl;
        }
        Row a=current;
        for(int j=i+1;j<=last;j++){
            const U mod=p[j-i+1];
            a=product(product(a,a,mod),a,mod);
            for(int k=1;k<=cap;k++) sums[j][k]+=p[i]*a[k];
        }
    }
}
