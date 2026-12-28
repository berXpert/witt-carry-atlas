// Complete scaled rows for the zero orbit, inclusive cutoff 1943.
#define WITT_SUFFIX_NO_MAIN
#include "fast_suffix.cpp"
#include <future>
#include <functional>
constexpr int N=1944, L=14;
constexpr U S=729, M=3*S;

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
        auto a=read(state), c=read(step(state,0));
        result+=node.word+" ";
        for(int i=486;i<1458;++i) result+=char('0'+a[i]);
        result+=' ';
        for(int i=972;i<N;++i) result+=char('0'+(c[i]+3-a[i])%3);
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
    for(int z=0;z<=967;++z) {
        jobs.push_back(std::async(std::launch::async,run,std::cref(root),state));
        Rows next=step(state,0);
        assert((next==state)==(z==967));
        state=std::move(next);
        if(jobs.size()==6 || z==967){
           for(auto& job:jobs) std::cout<<job.get();
           jobs.clear(); std::cout.flush();
        }
    }
}
