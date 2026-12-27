// Exact row operations from the two-pair test. Only the terminal test changes.
#include "../decoder/transition.cpp"
#include <array>
#include <cassert>
using Slot = unsigned short;
constexpr int N=599;
using Row = std::array<int,N>;
using Hist = std::array<int,N+1>;

Row mul(const Row &a,const Row &b,int last) {
    Row t{};
    for (int i=0;i<=last;++i) if(a[i])
        for (int j=0;j<=last-i;++j) t[i+j]+=a[i]*b[j];
    for (int i=0;i<=last;++i) t[i]%=3;
    return t;
}

Row cube(const Row &a) {
    Row t{};
    for(int i=0;3*i<N;++i) t[3*i]=a[i];
    return t;
}

struct Search {
    int scale,count;
    const Slot *delta;
    Hist hist{};
    void last(const Row& P,const Row& W,int h) {
        for (int a:{1,2}) for(int b:{1,2}) {
            int s=(W[0]+3-a)%3;
            // Every admissible c has exactly one matching d.
            int multiplicity=s ? 1 : 2;
            if ((1+b*s)%3) {
                hist[h]+=multiplicity;
                continue;
            }
            Row T{},Y{};
            for(int i=0;i<=436;++i) {
                Y[i]=(W[i]+(3-a)*P[i])%3;
                T[i]=(P[i]+b*Y[i])%3;
                if(i<162) assert(!T[i]);
            }
            int r=404;
            for(;r<N;++r) if(r%3) {
                int v=0;
                for(int k=h;k<=r-162;++k)
                    v-=a*T[r-k]*(k%3)*P[k];
                for(int k=404;k<=r;++k)
                    v+=b*Y[r-k]*(k%3)*W[k];
                if(v%3) break;
            }
            hist[r]+=multiplicity;
        }
    }

    void terminal(const Slot* state,const Slot* zero) {
        for (int i=0;i<N;++i) {
            assert(state[i]%scale==0 && zero[i]%scale==0);
            if(i<162) assert(!state[i]);
            if(i<324) assert(zero[i]==state[i]);
        }
        assert(state[162]);
        Row A{},B{};
        for(int i=0;i<=274;++i) {
            A[i]=state[162+i]/scale;
            B[i]=(3+zero[324+i]/scale-state[324+i]/scale)%3;
        }
        Row A2=mul(A,A,274), A3=cube(A);
        Row A4=mul(A3,A,274), A5=mul(A3,A2,112);
        for(int i:{1,2}) {
            Row U{};
            for(int k=0;k<=274;++k) U[k]=(B[k]+(3-i)*A2[k])%3;
            Row U2=mul(U,U,274),U3=cube(U),U4=mul(U3,U,274);
            for(int j:{1,2}) {
                Row X=A3,W=U3;
                for(int k=0;k<=274;++k) {
                    X[162+k]=(X[162+k]+i*A4[k]+(3-j)*U2[k])%3;
                    W[324+k]=(W[324+k]+j*U4[k])%3;
                }
                for(int k=0;k<=112;++k) X[324+k]=(X[324+k]+A5[k])%3;
                Row P=mul(X,X,436);
                int h=0;
                while(h<=364 && (h%3==0 || !P[h])) ++h;
                assert(h>=242 && h<=364);
                last(P,W,h);
            }
        }
    }

    void visit(const Slot *state,int depth) {
        int width=N*count;
        std::vector<Slot> kids(3*width);
        compute(scale,N,count,delta,state,kids.data());
        if (depth<9) {
            for (int b=1;b<=2;++b) visit(kids.data()+b*width,depth+1);
        } else terminal(state,kids.data());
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
            std::copy(search.hist.begin(),search.hist.end(),out+N+1);
            return n;
        }
        std::copy_n(kids.begin(),width,row.begin());
    }
    return -1;
}
