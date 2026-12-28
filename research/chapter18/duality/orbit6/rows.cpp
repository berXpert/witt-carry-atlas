// Complete scaled rows for the zero orbit, inclusive cutoff 1943.
#define WITT_SUFFIX_NO_MAIN
#include "fast_suffix.cpp"
#include <array>
#include <future>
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

std::string suffix(Rows state, std::string w) {
    for(int i=0;i<11;++i) state=step(state,w[i]-'0');
    auto a=read(state), c=read(step(state,0));
    std::string line=w+" ";
    for(int i=486;i<1458;++i) line+=char('0'+a[i]);
    line+=' ';
    for(int i=972;i<N;++i) line+=char('0'+(c[i]+3-a[i])%3);
    return line;
}

int main() {
    Rows seed(L,Row(N));
    seed[0][1]=S;
    Rows state=step(seed,1), zero=step(seed,0);
    for(int j=0;j<L;++j) for(int i=1;i<N;++i)
        state[j][i]=(state[j][i]+M-zero[j][i])%M;
    std::array<std::string,4> words={"1211111121222","1211112121222",
                                     "2122221212111","2122222212111"};
    for(int z=0;z<2000;++z) {
        std::vector<std::future<std::string>> jobs;
        for(auto w:words) jobs.push_back(std::async(std::launch::async,suffix,state,w));
        Rows next=step(state,0);
        for(auto& job:jobs) std::cout<<z<<" "<<job.get()<<"\n";
        if(next==state) { std::cout<<"fixed "<<z<<std::endl; return 0; }
        state=std::move(next);
    }
    return 1;
}
