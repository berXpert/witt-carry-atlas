// Unit control and final comparison. For K=1942 the largest convolution
// coefficient in the decoder is at most 1943*2186*2 < 2^31.
#include "../decoder/transition.cpp"
#include <array>
#include <cassert>
#include <iostream>
using Slot = unsigned short;
constexpr int N=1943;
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
    bool trace=false;
    int code=0;
    void last(const Row& P,const Row& W,int h,int ell=0,int j=0) {
        for (int a:{1,2}) for(int b:{1,2}) {
            int s=(W[0]+3-a)%3;
            // Every admissible c has exactly one matching d.
            int multiplicity=s ? 1 : 2;
            if ((1+b*s)%3) {
                hist[h]+=multiplicity;
                continue;
            }
            Row T{},Y{};
            for(int i=0;i<=1214;++i) {
                Y[i]=(W[i]+(3-a)*P[i])%3;
                T[i]=(P[i]+b*Y[i])%3;
                if(i<486) assert(!T[i]);
            }
            int r=1214;
            for(;r<=1786;++r) if(r%3) {
                int v=0;
                for(int k=h;k<=r-486;++k)
                    v-=a*T[r-k]*(k%3)*P[k];
                for(int k=1214;k<=r;++k)
                    v+=b*Y[r-k]*(k%3)*W[k];
                if(v%3) break;
            }
            // In the reduced scan R=A11 is only known through 652.
            // A later error can first enter at 972+653. Check that
            // its two derivative routes cancel on every such survivor.
            if(ell && r>=1625) {
                int v=W[0];
                for(int k=487;k<=647;++k)assert(!T[k]);
                assert((a*(1+j*v)*T[486]+b*s*j*v*ell)%3==0);
            }
            if(trace && r==1786) {
                for(int c:{1,2}) if(c!=s) {
                    for(int k=12;k>=0;--k) std::cout<<1+((code>>k)&1);
                    std::cout<<a<<b<<c<<(s+3-c)%3<<"\n";
                }
            }
            hist[r]+=multiplicity;
        }
    }

    void terminal(const Slot* state,const Slot* zero) {
        for (int i=0;i<N;++i) {
            assert(state[i]%scale==0 && zero[i]%scale==0);
            if(i<486) assert(!state[i]);
            if(i<972) assert(zero[i]==state[i]);
        }
        assert(state[486]);
        Row A{},B{};
        for(int i=0;i<=970;++i) {
            A[i]=state[486+i]/scale;
            B[i]=(3+zero[972+i]/scale-state[972+i]/scale)%3;
        }
        Row A2=mul(A,A,970), A3=cube(A);
        Row A4=mul(A3,A,970), A5=mul(A3,A2,484);
        for(int i:{1,2}) {
            Row U{};
            for(int k=0;k<=970;++k) U[k]=(B[k]+(3-i)*A2[k])%3;
            Row U2=mul(U,U,970),U3=cube(U),U4=mul(U3,U,970);
            for(int j:{1,2}) {
                Row X=A3,W=U3;
                for(int k=0;k<=970;++k) {
                    X[486+k]=(X[486+k]+i*A4[k]+(3-j)*U2[k])%3;
                    W[972+k]=(W[972+k]+j*U4[k])%3;
                }
                for(int k=0;k<=484;++k) X[972+k]=(X[972+k]+A5[k])%3;
                Row P=mul(X,X,1456);
                int h=0;
                while(h<=1084 && (h%3==0 || !P[h])) ++h;
                assert(h>=728 && h<=1084);
                last(P,W,h);
            }
        }
    }

    void visit(const Slot *state,int depth) {
        int width=N*count;
        std::vector<Slot> kids(3*width);
        compute(scale,N,count,delta,state,kids.data());
        if (depth<11) {
            for (int b=1;b<=2;++b) visit(kids.data()+b*width,depth+1);
        } else terminal(state,kids.data());
    }
};

extern "C" void scan(int s,int count,const Slot* delta,const Slot* root,int *out) {
    assert(s==729);
    Search search{s,count,delta};
    search.visit(root,0);
    std::copy(search.hist.begin(),search.hist.end(),out);
}
