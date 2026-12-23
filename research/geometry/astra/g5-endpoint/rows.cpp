// Propagate the actual origin rows of any word made up of pairs (1,+/-1).
// Input: full word, initial pair index, X and Y trit files, target excess.
// Output: Y_final divided by t^(4q), up to relative degree q+excess.
// --odd returns X_final divided by t^(2q) instead.
#ifdef NDEBUG
#error "Assertions required"
#endif
#include <gmp.h>
#include <algorithm>
#include <cassert>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <string>
#include <vector>

using Row = std::vector<uint8_t>;
using Index = size_t;

int sign(int x) { return (x%3 + 4)%3 - 1; }

Row read_row(const std::string& path, Index skip, Index n) {
    std::ifstream in(path);
    std::string data;
    assert(std::getline(in,data));
    assert(data.size() >= skip+n && data.find_first_not_of('0') >= skip);
    Row r(n);
    for (Index i=0; i<n; ++i) {
        r[i] = data[i+skip]-'0';
        assert(r[i]<3);
    }
    return r;
}

void add(Row& a, Index offset, const Row& b, int c=1, Index stride=1) {
    for (Index i=0; i<b.size() && offset<a.size(); ++i, offset+=stride)
        a[offset]=(a[offset]+3+c*b[i])%3;
}

// Add c t^off a(t)^3 b(t) or c t^off a(t)b(t), handling the constant
// cross terms separately so the packed products start at positive shifts.
void product(Row& dst, Index off, const Row& a, const Row& b, int c, Index stride=1) {
    if (off>=dst.size()) return;
    const Index n=dst.size()-off;
    if (a[0]) add(dst,off,b,c*sign(a[0]));
    if (b[0]) {
        for (Index i=1; i<a.size() && stride*i<n; ++i)
            dst[off+stride*i]=(dst[off+stride*i]+3+c*sign(b[0])*a[i])%3;
    }
    Index l=1, r=1;
    while (l<a.size() && stride*l<n && !a[l]) ++l;
    while (r<b.size() && r<n && !b[r]) ++r;
    if (l==a.size() || r==b.size() || stride*l+r>=n) return;
    const Index count=n-stride*l-r;
    assert(count < (Index(1)<<30)); // each convolution slot <= 4*count
    std::vector<uint32_t> buf(count);
    mpz_t x,y;
    mpz_inits(x,y,nullptr);
    for (Index i=l; i<a.size() && stride*(i-l)<count; ++i)
        buf[stride*(i-l)]=a[i];
    mpz_import(x,count,-1,4,0,0,buf.data());
    if (&a==&b && stride==1) mpz_mul(x,x,x);
    else {
        std::fill(buf.begin(),buf.end(),0);
        std::copy_n(b.begin()+r,std::min(b.size()-r,count),buf.begin());
        mpz_import(y,count,-1,4,0,0,buf.data());
        mpz_mul(x,x,y);
    }
    mpz_fdiv_r_2exp(x,x,32*count);
    Index used=0;
    mpz_export(buf.data(),&used,-1,4,0,0,x);
    mpz_clears(x,y,nullptr);
    for (Index i=0; i<used; ++i) {
        auto& t=dst[off+stride*l+r+i];
        t=(t+3+c*int(buf[i]%3))%3;
    }
}

int main(int argc,char** argv) {
    const bool odd=argc==7 && std::string(argv[6])=="--odd";
    if (argc!=6 && !odd) return 2;
    std::string word=argv[1];
    const int start=std::stoi(argv[2]), m=int(word.size()/2);
    const Index B=std::stoull(argv[5]);
    assert(start>=3 && start<m && m<=17 && word.size()==2*Index(m));
    std::vector<int> x(m+1), mu(m+1);
    mu[0]=1;
    Index r=1;
    for (int j=1; j<=m; ++j) {
        if (j<start) r*=3;
        assert(word[2*j-2]=='1' && (word[2*j-1]=='1'||word[2*j-1]=='2'));
        x[j]=word[2*j-1]=='1' ? 1 : -1;
        mu[j]=sign(mu[j-1]-x[j]);
    }
    assert(B<=3*r);
    Row p=read_row(argv[3],2*r,r+B+1), u=read_row(argv[4],4*r,r+B+1);
    for (int j=start; j<m; ++j, r*=3) {
        assert(p[0]==2 && sign(u[0])==mu[j]);
        Row next(3*r+B+1);
        add(next,0,p,1,3);
        product(next,2*r,p,p,x[j],3);
        product(next,2*r,u,u,-1);
        if (B>=r) {
            Row sq(B-r+1);
            product(sq,0,p,p,1);
            product(next,4*r,p,sq,1,3);
        }
        if (B==3*r) {
            const int num=mu[j-1]-mu[j]-x[j];
            assert(num%3==0);
            next.back()=(next.back()+6+num/3+mu[j-2])%3;
        }
        Row v(next.size());
        add(v,0,u,1,3);
        product(v,4*r,u,u,1,3);
        product(v,0,next,next,-x[j+1]);
        if (B==3*r) v.back()=(v.back()+2)%3;
        p.swap(next);
        u.swap(v);
    }
    assert(p[0]==2 && sign(u[0])==mu[m] && u.size()==r+B+1);
    if (odd) u.swap(p);
    for (auto& t:u) t+='0';
    std::cout.write(reinterpret_cast<const char*>(u.data()),u.size());
    std::cout<<'\n';
}
