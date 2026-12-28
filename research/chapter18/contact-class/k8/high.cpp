// Complete scaled rows for the zero orbit, inclusive cutoff 2943, adapted from duality/orbit7/machine.cpp.
#define WITT_SUFFIX_NO_MAIN
#include "fast_suffix.cpp"
#include <future>
#include <functional>
constexpr int N=2944, L=15;
constexpr U S=2187, M=3*S;

Row read(const Rows& state) {
    Row a=state.front();
    for(auto& x:a) { assert(x%S==0); x/=S; }
    return a;
}

// Shift and subtract S*(F_{j+1}-F_j). Use the integral lift +2 for 2.
Rows step(const Rows& state, int b) {
    Row v=read(state);
    v[0]=b;
    Row last(N);
    for(int i=1;i<N;++i) last[i]=S*v[i];
    Rows out(L,Row(N));
    U q=1;
    for(int j=0;j<L;++j) {
        q*=3;
        v=product(product(v,v,3*q),v,3*q);
        for(int i=1;i<N;++i) {
            assert(S*v[i]%q==0);
            U f=(S*v[i]/q)%M;
            out[j][i]=((j+1<L?state[j+1][i]:0)+last[i]+M-f)%M;
            last[i]=f;
        }
    }
    return out;
}

#include <map>
struct Node {std::map<int,Node> children; std::string word;};
void descend(const Node& node, const Rows& state, std::string& result) {
    if(!node.word.empty()){
        auto a=read(state);
        result+=node.word+" ";
        for(int i=1458;i<N;++i) result+=char('0'+a[i]);
        result+='\n';
    }
    for(auto& [digit,child]:node.children) descend(child,step(state,digit),result);
}
std::string run(const Node& node,Rows state) {
    std::string s;
    descend(node,state,s);
    return s;
}
int main() {
    Node root;
    std::string word;
    while(std::cin>>word){
        Node* p=&root;
        for(char c:word) p=&p->children[c-'0'];
        p->word=word;
    }
    Rows seed(L,Row(N)); seed[0][1]=S;
    Rows state=step(seed,1), zero=step(seed,0);
    for(int j=0;j<L;++j) for(int i=1;i<N;++i)
        state[j][i]=(state[j][i]+M-zero[j][i])%M;
    std::vector<std::future<std::string>> jobs;
    for(int z=0;z<=2000;++z) {
        jobs.push_back(std::async(std::launch::async,run,std::cref(root),state));
        Rows next=step(state,0);
        bool done=(next==state);
        state=std::move(next);
        if(jobs.size()==6 || done){
           for(auto& job:jobs) std::cout<<job.get();
           jobs.clear(); std::cout.flush();
           if(done){assert(z==1467);return 0;}
        }
    }
    return 1;
}
