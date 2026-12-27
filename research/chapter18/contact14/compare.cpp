// Integer ghosts at the short prefix, then relative series over F_3.
#define WITT_SUFFIX_NO_MAIN
#include "../../../exploration/fast_suffix.cpp"
#include <array>
#include <atomic>
#include <map>
#include <thread>
#include <utility>
#include <algorithm>
using Series=std::vector<int>;
struct Pair { Series A,B; };
struct Entry { std::string w; int s,r=-1,h=0; };

Series mul(const Series &p,const Series &q,int n) {
    Series z(n);
    std::vector<int> indices;
    for(int i=0;i<n;i++) if(q[i]) indices.push_back(i);
    for(int i=0;i<n;i++) if(p[i])
        for(int j:indices) {
            if(i+j>=n) break;
            z[i+j]+=p[i]*q[j];
        }
    for(auto &v:z) v%=3;
    return z;
}
Series cube(const Series &p,int n) {
    Series z(n);
    for(int i=0;3*i<n;i++) z[3*i]=p[i];
    return z;
}
Pair extend(const Pair &p,int m,int a,int b,int width) {
    int k=m+width,n=3*m+width;
    assert(width<=3*m && p.A.size()==k && p.B.size()==k);
    auto Y=mul(p.A,p.A,k);
    for(int i=0;i<k;i++) Y[i]=(p.B[i]+(3-a)*Y[i])%3;
    auto X=cube(p.A,n), W=cube(Y,n);
    auto F=mul(X,p.A,k), Z=mul(Y,Y,k);
    for(int i=0;i<k;i++) X[2*m+i]=(X[2*m+i]+a*F[i]+(3-b)*Z[i])%3;
    if(width>m) {
        auto L=mul(F,p.A,width-m), K=mul(W,Y,width-m);
        for(int i=0;i<width-m;i++){
            X[4*m+i]=(X[4*m+i]+L[i])%3;
            W[4*m+i]=(W[4*m+i]+b*K[i])%3;
        }
    }
    return {std::move(X),std::move(W)};
}
void visit(const Pair &p,int m,int width,int pos,std::vector<Entry*> group) {
    if(pos<group.front()->w.size()) {
        std::array<std::vector<Entry*>,4> parts;
        for(auto e:group) parts[2*(e->w[pos]-'1')+e->w[pos+1]-'1'].push_back(e);
        for(int i=0;i<4;i++) if(!parts[i].empty())
            visit(extend(p,m,1+i/2,1+i%2,width),3*m,width,pos+2,parts[i]);
        return;
    }
    assert(group.size()==1 && (m==59049 || m==177147));
    auto &e=*group[0];
    int x=p.A[0],s=e.s;
    assert(x && s==p.B[0]);
    for(int r=0;r<width;r++) {
        int v=x*s*(s*p.B[m+r]-x*p.A[m+r]);
        if(r%3==0) v+=x*p.A[m+r/3]+s*p.B[m+r/3];
        if(v%3) { e.r=r; e.h=(v%3+3)%3; return; }
    }
}
void pass(std::vector<Entry> &entries,int pos,int m,int width) {
    std::map<std::string,std::vector<Entry*>> groups;
    for(auto &e:entries) if(e.r<0) groups[e.w.substr(0,pos)].push_back(&e);
    std::vector<decltype(groups)::iterator> jobs;
    for(auto it=groups.begin();it!=groups.end();++it) jobs.push_back(it);
    std::atomic<size_t> next{0};
    auto work=[&](){
        for(size_t j=next++;j<jobs.size();j=next++){
            auto &job=*jobs[j];
            auto t=compute(job.first,5*m+width-1,2);
            assert(std::all_of(t[0].begin(),t[0].begin()+2*m,[](U u){return u==0;}));
            assert(std::all_of(t[1].begin(),t[1].begin()+4*m,[](U u){return u==0;}));
            Pair p{Series(t[0].begin()+2*m,t[0].begin()+3*m+width),
                   Series(t[1].begin()+4*m,t[1].end())};
            visit(p,m,width,pos,job.second);
        }
    };
    std::thread a(work),b(work),c(work);
    work(); a.join(); b.join(); c.join();
    std::cerr<<"prefix "<<pos<<" jobs "<<jobs.size()<<" remaining "
             <<std::count_if(entries.begin(),entries.end(),[](const Entry&e){return e.r<0;})<<std::endl;
}
#ifndef WITT_COMPARE_NO_MAIN
int main(){
    std::vector<Entry> rows;
    Entry e;
    while(std::cin>>e.w>>e.s){
        assert(e.w.size()==21 && e.w.find_first_not_of("12")==std::string::npos);
        rows.push_back(e);
    }
    assert(rows.size()==3028);
    pass(rows,11,243,729);
    pass(rows,13,729,2187);
    pass(rows,15,2187,6561);
    std::map<int,int> counts;
    for(auto &v:rows) {
        std::cout<<v.w<<" "<<v.s<<" "<<v.r<<" "<<v.h<<"\n";
        counts[v.r]++;
    }
    for(auto [r,n]:counts) std::cerr<<r<<" "<<n<<"\n";
    return counts.count(-1);
}
#endif
