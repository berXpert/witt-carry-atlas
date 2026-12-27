// Direct ghost measurement. The two appended zero slots give 24 or 26 lifts.
// At most 2^20 * 3^54 per convolution slot, within 128 bits.
#define WITT_SUFFIX_NO_MAIN
#include "../../../exploration/fast_suffix.cpp"
#include <algorithm>

Row power(Row a, int n) {
    if(n==1) return a;
    if(n%3==0) {
        auto x=power(a,n/3);
        Row y(a.size());
        for(size_t i=0;3*i<y.size();++i) y[3*i]=x[i];
        return y;
    }
    return product(a,power(a,n-1),3);
}
template<int D, int extra>
int measure(const std::string& v) {
    constexpr int m=234*D, n=216*D, cap=27*D+extra;
    static_assert(n+cap>=m+cap/3);
    auto rows=compute(v,n+cap,2);
    auto& a=rows[0]; auto& b=rows[1];
    assert(a[m] && b[n]);
    assert(std::all_of(a.begin(),a.begin()+m,[](U x){return !x;}));
    assert(std::all_of(b.begin(),b.begin()+n,[](U x){return !x;}));
    Row x(cap+1),y(cap+1);
    for(int j=0;j<=cap;j++) x[j]=(a[n+j]+b[n+j])%3;
    for(int j=0;j<=cap/3;j++) y[j]=a[m+j];
    auto p=power(x,26),q=power(y,24);
    for(int j=0;j<=cap;j++) if(p[j]!=q[j]) {
        std::cout<<v<<" "<<a[m]<<" "<<b[n]<<" "<<j<<" "<<(p[j]+3-q[j])%3<<std::endl;
        return 0;
    }
    return 1;
}

int main(int argc, char** argv) {
    assert(argc==2);
    std::string v=argv[1];
    assert(v.find_first_not_of("012")==std::string::npos);
    if(v.size()==22) return measure<729,243>(v);
    if(v.size()==24) return measure<2187,486>(v);
    return 1;
}
