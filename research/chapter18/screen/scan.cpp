// Enumerate every word. Cache future ghost contributions of the shared prefix.
#define WITT_SUFFIX_NO_MAIN
#include "../../../exploration/fast_suffix.cpp"
#include <algorithm>
#include <unordered_set>


struct Scan {
    const int length, top; // target e <= 8*top
    const size_t n;
    Row p;
    Rows sums;
    std::unordered_set<std::string> paths, requested;
    U visits = 0, hits = 0;
    Scan(int l, int h): length(l), top(h), n(8*h+h/9+1),
                        p(l+4,1), sums(l+3,Row(n)) {
        for (size_t i=1; i<p.size(); ++i) p[i]=3*p[i-1];
    }
    static Row cube(const Row& t, U mod) {
        return product(product(t,t,mod),t,mod);
    }
    // Slot i with zero input. Only positive degrees enter the recursion.
    Row read(int i) const {
        Row a(n);
        for (size_t k=1;k<n;++k) {
            U x=sums[i][k]+3*p[i]-(k==p[i]);
            assert(x%p[i]==0);
            a[k]=(3-x/p[i]%3)%3;
        }
        return a;
    }
    static size_t order(const Row& a) {
        return std::find_if(a.begin(),a.end(),[](U x){return x!=0;})-a.begin();
    }
    void inspect(const std::string& w, const Row& a, const Row& z, size_t d) {
        Row b(n);
        for (size_t k=1;k<n;++k) b[k]=(z[k]+3-a[k])%3;
        size_t e=order(b);
        if (e!=8*(d/7)) return;
        ++hits;
        size_t h=d/63;
        Row x(a.begin()+d,a.begin()+d+h+1), y(b.begin()+e,b.begin()+e+h+1);
        Row u=x,v=y;
        for (int i=1;i<8;++i) u=product(u,x,3);
        for (int i=1;i<7;++i) v=product(v,y,3);
        for (U sign:{1,2}) {
            size_t j=0;
            while (j<=h && v[j]==sign*u[j]%3) ++j;
            // 0 coefficient denotes a lower bound at h+1, never an exact order.
            U c=j>h?0:(v[j]+6-sign*u[j])%3;
            std::cout<<w<<" "<<d<<" "<<e<<" "<<a[d]<<" "<<b[e]<<" "
                     <<sign<<" "<<j<<" "<<c<<"\n";
        }
    }
    void visit(const std::string& w, Row a) {
        int i=w.size()+1;
        bool selected=i>1 && (requested.empty() || requested.count(w));
        if (selected) ++visits;
        auto d=order(a);
        if (selected && d>7*size_t(top)) std::cout<<w<<" high\n";
        bool target=selected && d%7==0 && d<=7*size_t(top);
        if (!target && i>length) return;
        if (target) {
            Row t=cube(a,9);
            for (size_t k=1;k<n;++k) sums[i+1][k]+=p[i]*t[k];
            inspect(w,a,read(i+1),d);
            for (size_t k=1;k<n;++k) sums[i+1][k]-=p[i]*t[k];
        }
        if (i>length) return;
        for (int c=0;c<3;++c) {
            auto child=w+char('0'+c);
            if (!requested.empty() && !paths.count(child)) continue;
            a[0]=c;
            Row t=a;
            Rows saved;
            for (int j=i+1;j<=length+2;++j) {
                t=cube(t,p[j-i+1]);
                saved.push_back(sums[j]);
                for (size_t k=1;k<n;++k) sums[j][k]+=p[i]*t[k];
                if (i==length && j==i+1) {
                    auto first=order(read(j));
                    if (first%7 || first>7*size_t(top)) break;
                }
            }
            visit(child,read(i+1));
            for (size_t j=0;j<saved.size();++j) sums[i+1+j].swap(saved[j]);
        }
    }
    void run() {
        Row t(n); t[0]=t[1]=1;
        for (int j=1;j<=length+2;++j) {
            t=cube(t,p[j+1]);
            sums[j]=t;
        }
        visit("",read(1));
        assert(visits==(requested.empty()?(p[length+1]-3)/2:requested.size()));
        std::cerr<<visits<<" words, "<<hits<<" hits\n";
    }
};
int main(int argc,char** argv) {
    if (argc!=3 && argc!=4) return 2;
    int l=std::stoi(argv[1]),h=std::stoi(argv[2]);
    if (l<1 || l>18 || h<1 || h>1000) return 2;
    Scan scan(l,h);
    if (argc==4) {
        if (std::string(argv[3])!="subset") return 2;
        std::string w;
        while (std::cin>>w) {
            if (w.size()>size_t(l) || w.find_first_not_of("012")!=std::string::npos) return 2;
            scan.requested.insert(w);
            for (;!w.empty();w.pop_back()) scan.paths.insert(w);
        }
        if (scan.requested.empty()) return 2;
    }
    scan.run();
}
