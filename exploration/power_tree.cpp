// Stream prefix orders and coefficients at powers of 3 in preorder.
// Usage: ./power_tree MAX_LENGTH MAX_EXPONENT [units]
// Build with g++ -O3 -std=c++17 power_tree.cpp -lgmp -o power_tree
#define WITT_SUFFIX_NO_MAIN
#include "fast_suffix.cpp"
#include <array>

struct Tree {
    int depth, cap, first;
    std::array<U, 20> p{1};

    Tree(int n, int k, bool units):depth(n), first(units ? 1 : 0) {
        for (size_t i=1; i<p.size(); ++i) p[i]=3*p[i-1];
        cap=p[k];
    }

    // sums[j] accumulates the lower-coordinate contributions to ghost j+1.
    // Append digit b at position i with response a and update all future sums.
    // A lift modulo 3^(r+1) suffices for its r-th iterated cube.
    void add(Rows& sums, int i, Row a, int b) const {
        a[0]=b;
        for (int j=i; j<=depth; ++j) {
            U mod=p[j-i+2];
            a=product(product(a,a,mod),a,mod);
            for (int k=1; k<=cap; ++k) sums[j][k]+=p[i]*a[k];
        }
    }

    Row read(const Row& sum, int j) const {
        U q=p[j+1];
        Row a(cap+1);
        for (int k=1; k<=cap; ++k) {
            U v=sum[k]+3*q-(q==U(k));
            if (v%q) throw std::runtime_error("ghost division failed");
            a[k]=(3-v/q%3)%3;
        }
        return a;
    }

    void write(const std::string& w, const Row& a) const {
        int d=1;
        while (d<=cap && !a[d]) ++d;
        std::cout<<(w.empty()?"-":w)<<' '<<d<<' ';
        for (int k=1; k<=cap; k*=3) std::cout<<char('0'+a[k]);
        std::cout<<'\n';
    }

    void visit(const std::string& w, const Rows& sums) const {
        int j=w.size();
        Row a=read(sums[j],j);
        write(w,a);
        if (j==depth) return;
        // At leaves share the zero child and the square across both signs.
        if (j+1==depth) {
            Row sq=product(a,a,9), cube=product(sq,a,9), last=sums[depth];
            for (int k=1; k<=cap; ++k) last[k]+=p[depth]*cube[k];
            Row z=read(last,depth), child(cap+1);
            if (!first) write(w+'0',z);
            for (int b=1; b<=2; ++b) {
                for (int k=1; k<=cap; ++k) child[k]=(z[k]+2*a[k]+(3-b)*sq[k])%3;
                write(w+char('0'+b),child);
            }
            return;
        }
        for (int b=first; b<=2; ++b) {
            Rows next=sums;
            add(next,j+1,a,b);
            visit(w+char('0'+b),next);
        }
    }

    void run() const {
        Rows sums(depth+1,Row(cap+1));
        Row t(cap+1);
        t[1]=1;
        add(sums,0,t,1);
        visit("",sums);
    }
};

int main(int argc,char** argv) {
    if (argc<3 || argc>4 || (argc==4 && std::string(argv[3])!="units")) return 2;
    int n=std::stoi(argv[1]), k=std::stoi(argv[2]);
    if (n<0 || n>16 || k<1 || k>10) return 2;
    std::ios::sync_with_stdio(false);
    Tree(n,k,argc==4).run();
}
