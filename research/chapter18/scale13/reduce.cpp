#include <iostream>
#include "unit.cpp"
#include <fstream>
#include <string>
#include <thread>
#include <atomic>
using Record=std::array<unsigned char,1373>;

void add(Row &out, const Row &v,int pos,int c,int n){
    for(int i=0;i<=n-pos;i++)out[pos+i]=(out[pos+i]+(c+3)*v[i])%3;
}
Row deriv(Row a,int n) {
    for(int i=0;i<=n;++i)a[i]=a[i]*(i%3)%3;
    return a;
}
void integral(Row &out,const Row& v,int pos,int c,int n){
    for(int i=0;i<=n-pos;i++)out[pos+i]=(out[pos+i]+(c+3)*(i%3)*v[i])%3;
}
Row extract(const Record& rec,int start,int n) {
    Row r{};
    std::copy_n(rec.data()+start,n,r.data());
    return r;
}

struct Reduced:Search {
    void run(const Record& rec,int index) {
        int e=1+index%2;
        Row A=extract(rec,229,653),B=extract(rec,882,491);
        Row A2=mul(A,A,490),A3=cube(A),A4=mul(A3,A,652),A5=mul(A3,A2,490);
        Row A9=cube(A3);
        Row B2=mul(B,B,328);
        Row C=A3;
        add(C,cube(cube(cube(extract(rec,0,4)))),486,1,814);
        Row D=extract(rec,8,221), D9=cube(cube(D)), dD=deriv(D,220);
        // Extend the C9 value window through relative 652. D6[6] is
        // B7[18] by cubing, hence D8[18] - digit8 * A[0] * A7[18].
        int digit8=1+((index>>1)&1);
        int a7=(A[54]+3-digit8+e*D[0]*D[0])%3;
        int d6_6=(D[18]+(3-digit8)*A[0]*a7)%3;
        C[648]=(C[648]+d6_6+A[0]*(4-D[0]*D[0]))%3;
        Row cost=mul(D9,dD,220);
        integral(C,cost,594,e,814);
        cost=mul(cost,D,112);
        integral(C,cost,702,-1,814);
        integral(C,mul(cost,D,4),810,e,814);
        integral(C,mul(B2,deriv(B,328),328),486,-1,814);
        add(C,A5,324,1,814);
        add(C,mul(A4,A3,166),648,-1,814);
        add(C,mul(A4,B,328),486,-1,814);
        Row mix=mul(A2,B2,328);
        for(int i:{1,2}) {
            Row U=B,V=C;
            add(U,A2,0,-i,490);
            add(V,A4,162,i,814);
            add(V,mix,486,i,814);
            Row U2=mul(U,U,490), U3=cube(U),U4=mul(U3,U,490);
            Row R=U3;
            add(R,cube(cube(cube(extract(rec,4,4)))),486,1,814);
            integral(R,mul(A9,deriv(A,166),166),648,i,814);
            Row V2=mul(V,V,328);
            integral(R,mul(V2,deriv(V,328),328),486,-1,814);
            add(R,mul(U3,U2,166),648,1,814);
            add(R,mul(U4,V,4),810,-1,814);
            Row mix2=mul(U2,V2,166);
            for(int j:{1,2}){
                Row X=V,W=R;
                add(X,U2,162,-j,814);
                add(W,U4,324,j,814);
                add(W,mix2,648,j,814);
                next(X,W,4*index+2*(i-1)+j-1);
            }
        }
    }

    void next(const Row& A,const Row& B,int prefix){
        Row A2=mul(A,A,814),A3=cube(A),A4=mul(A3,A,814),A5=mul(A3,A2,328);
        for(int i:{1,2}){
            Row U=B;
            add(U,A2,0,-i,814);
            Row U2=mul(U,U,814),U3=cube(U),U4=mul(U3,U,814);
            for(int j:{1,2}){
                Row X=A3,W=U3;
                add(X,A4,486,i,1300);
                add(X,U2,486,-j,1300);
                add(W,U4,972,j,1786);
                add(X,A5,972,1,1300);
                Row P=mul(X,X,1300);
                int h=0;
                while(h<=1084 && (h%3==0 || !P[h])) ++h;
                assert(h>=728 && h<=1084);
                code=4*prefix+2*(i-1)+j-1;
                last(P,W,h,A[0],j);
            }
        }
    }
};

int main(int argc,char** argv){
    assert(argc==3);
    int n=std::stoi(argv[2]);
    std::vector<Hist> results(n);
    std::atomic<int> next{0};
    auto worker=[&](){
        for(;;){
            int z=next.fetch_add(1);
            if(z>=n)break;
            std::ifstream f(std::string(argv[1])+"/"+std::to_string(z),std::ios::binary);
            Reduced r{};
            r.trace=z==0;
            Record rec{};
            for(int k=0;k<512;++k){
                f.read(reinterpret_cast<char*>(rec.data()),rec.size());
                assert(f);
                r.run(rec,k);
            }
            results[z]=r.hist;
            if(!(z%25))std::cerr<<"processed "<<z<<"\n";
        }
    };
    std::thread a(worker),b(worker);
    worker();a.join();b.join();
    Hist total{};
    for(const auto& h:results)for(int i=0;i<=N;++i)total[i]+=h[i];
    for(auto& hist:{results[0],total}){
        int sum=0;
        for(int i=0;i<=N;++i)if(hist[i]){
            std::cout<<32076+i<<" "<<hist[i]<<"\n";
            sum+=hist[i];
        }
        std::cout<<"count "<<sum<<"\n";
    }
}
