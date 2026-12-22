// Exercise every compression level at the driver's maximum cutoff.
// No Witt identities or packed arithmetic in the reference convolution.
#define TWO_RUN_NO_MAIN
#include "direct.cpp"
#include <set>
#include <utility>

int main() {
    const size_t n=max_cap+1;
    Val v(n);
    for (size_t k=3; k<n; k+=3) v[k]=1+v[k/3];
    std::set<size_t> support{0,max_cap,max_cap-1,max_cap-2};
    for (size_t k=1; k<=16; ++k) support.insert(k);
    for (size_t step=1; step<n; step*=3) {
        support.insert(step);
        if (2*step<n) support.insert(2*step);
        support.insert(max_cap-step);
        support.insert(max_cap/step*step);
        support.insert(max_cap/(3*step)*step);
    }
    for (int r=0; r<=int(max_index)-2; ++r) {
        // Any polynomial with derivative divisible by 3^r is admissible.
        // Use values near the top of each residue range.
        Power a;
        a.resize(n);
        std::vector<std::pair<size_t,U>> terms;
        for (auto k:support) {
            const U scale=divisor(r,k,v);
            const U x=p[r+1]/scale-1-(k+r)%2;
            a.put(k,x);
            terms.emplace_back(k,x*scale);
        }
        cube(a,r,n,v);
        Row expected(n);
        const U m=p[r+2];
        for (auto [i,x]:terms) for (auto [j,y]:terms) {
            if (i+j>=n) break;
            const U xy=Wide(x)*y%m;
            for (auto [k,z]:terms) {
                if (i+j+k>=n) break;
                auto& c=expected[i+j+k];
                c=(c+Wide(xy)*z)%m;
            }
        }
        for (size_t k=0; k<n; ++k)
            assert(a.get(k)*divisor(r+1,k,v)==expected[k]);
    }
    std::cout<<support.size()<<" inputs per power, "<<max_index-1
             <<" powers, "<<(max_index-1)*n<<" coefficients matched\n";
}
