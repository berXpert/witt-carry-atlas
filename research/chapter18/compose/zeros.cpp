// The finite transitions agree with the decoder. Test noncube coefficients
// of a P^2 - b (B-aP)^2 in the required window, where P=A^2.
#include "../decoder/transition.cpp"
#include <array>
#include <cassert>
#include <iostream>
using Slot = unsigned short;
constexpr int N=527, W=203;
using Row = std::array<int,W>;
using Hist = std::array<int,W+1>;

int product(const Row& p,const Row& q,int i) {
    int sum=0;
    for (int j=0;j<=i;++j) sum+=p[j]*q[i-j];
    return sum%3;
}

struct Search {
    int scale,count;
    const Slot *delta;
    Hist hist{};
    void visit(const Slot *state,int depth) {
        int width=N*count;
        std::vector<Slot> kids(3*width);
        compute(scale,N,count,delta,state,kids.data());
        if (depth<9) {
            for (int b=1;b<=2;++b) visit(kids.data()+b*width,depth+1);
            return;
        }
        for (int i=0;i<N;++i) {
            assert(state[i]%scale==0 && kids[i]%scale==0);
            if(i<162) assert(!state[i]);
            if(i<324) assert(kids[i]==state[i]);
        }
        assert(state[162]);
        Row A,B,P,Y;
        for (int i=0;i<W;++i) {
            A[i]=state[162+i]/scale;
            B[i]=(3+kids[324+i]/scale-state[324+i]/scale)%3;
        }
        for (int i=0;i<W;++i) P[i]=product(A,A,i);
        for (int a=1;a<=2;++a) {
            for (int i=0;i<W;++i) Y[i]=(B[i]+(3-a)*P[i])%3;
            for (int b=1;b<=2;++b) {
                int i=80;
                while(i<W && (i%3==0 ||
                    (a*product(P,P,i)-b*product(Y,Y,i))%3==0)) ++i;
                // Two choices of c if z=0, one otherwise. For each, d=s.
                hist[i]+=Y[0] ? 1 : 2;
            }
        }
    }
};

extern "C" int scan(int s,int count,const Slot* delta,const Slot* root,int *out) {
    int width=N*count;
    std::vector<Slot> row(root,root+width),kids(3*width);
    Search search{s,count,delta};
    for (int n=0;n<400;++n) {
        search.visit(row.data(),0);
        if (!n) std::copy(search.hist.begin(),search.hist.end(),out);
        compute(s,N,count,delta,row.data(),kids.data());
        if (std::equal(row.begin(),row.end(),kids.begin())) {
            std::copy(search.hist.begin(),search.hist.end(),out+W+1);
            return n;
        }
        std::copy_n(kids.begin(),width,row.begin());
    }
    return -1;
}
