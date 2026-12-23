// Wider all-positive update, evaluating divided terms before reduction.
// X,Y are the two individual variations with run boundaries removed.
#define TWO_RUN_NO_MAIN
#include "extra.cpp"
#include <fstream>

Row load(std::ifstream& f,size_t s,size_t off,bool last=false) {
    std::string str;
    assert(std::getline(f,str) && (str.size()==14*s+1 || (s==81 && off==18 && str.size()==729)));
    str.resize(14*s+1,48);
    assert(str[0]==(last?'0':'1') && str.find_first_not_of('0',1)>=off);
    Row a;
    for (size_t i=off;i<str.size();++i) a.push_back(str[i]-48);
    return a;
}

Row power_mod(const Row& a,int k,size_t n,U m) {
    assert(n<=a.size() && k>0);
    if (k==1) return Row(a.begin(),a.begin()+n);
    if (k%3==0 && m==3) {
        Row z(n), w=power_mod(a,k/3,(n+2)/3,m);
        for (size_t i=0;i<w.size();++i) z[3*i]=w[i];
        return z;
    }
    if (k%3==0) {
        Row w=power_mod(a,k/3,n,m/3);
        return product(product(w,w,n,m),w,n,m);
    }
    if (k%2==0) {
        Row w=power_mod(a,k/2,n,m);
        return product(w,w,n,m);
    }
    return product(power_mod(a,k-1,n,m),a,n,m);
}

void term(Row& dst,const Row& a,size_t off,int k,int c,int denom=1) {
    assert(off<dst.size());
    const size_t n=dst.size()-off;
    Row b=power_mod(a,k,n,3*denom);
    const U mult=((c+27)%27)*(9/denom);
    for (size_t i=0;i<n;++i) dst[i+off]=(dst[i+off]+mult*b[i])%27;
}

void frob(Row& dst,const Row& a) {
    for(size_t i=0;3*i<dst.size();++i) dst[3*i]=9*a.at(i);
}
void reduce(Row& a) {
    for (auto& x:a) { assert(x%9==0); x/=9; }
}

void check(std::ifstream& f,const Row& a,size_t n) {
    std::string line;
    assert(std::getline(f,line) && line.size()==n);
    for (size_t i=0;i<n;++i) assert(a[i]==U(line[i]-48));
}

int main(int argc,char** argv) {
    assert(argc==4);
    int h=std::stoi(argv[1]);
    assert(h>=2 && h<=5);
    size_t s=p[3*h-2];
    std::ifstream f(argv[2]), seed(argv[3]);
    Row xx=load(f,s,2*s/9), yy=load(f,s,4*s/9);
    Row x=load(f,s,2*s/3), y=load(f,s,4*s/3);
    Row a=load(f,s,2*s), b=load(f,s,4*s,true);
    Row A(12*s+1),B(A.size());
    frob(A,a);
    term(A,a,2*s,4,1);
    term(A,a,4*s,5,1);
    term(A,a,6*s,6,-1,3);
    term(A,a,8*s,7,-1);
    term(A,a,10*s,8,-1);
    term(A,a,12*s,9,-1,9);
    term(A,b,2*s,2,-1);
    term(A,b,6*s,3,-1,3);
    term(A,y,6*s,9,1,3);
    term(A,y,22*s/3,10,1);
    term(A,yy,6*s,27,1);
    term(A,x,8*s,21,1);
    term(A,x,10*s,24,1);
    term(A,x,12*s,27,-8,9);
    term(A,xx,12*s,81,1,3);
    A.back()=(A.back()+18)%27; // older negative 243rd power
    reduce(A);
    check(seed,A,6*s+1);
    frob(B,b);
    term(B,b,4*s,4,1);
    term(B,b,8*s,5,1);
    term(B,b,12*s,6,-1,3);
    term(B,A,0,2,-1);
    term(B,A,6*s,3,-1,3);
    term(B,a,6*s,9,1,3);
    term(B,a,8*s,10,1);
    term(B,a,10*s,11,1);
    term(B,a,12*s,12,-5,3);
    term(B,x,6*s,27,1);
    reduce(B);
    std::string skip;
    assert(std::getline(seed,skip));
    check(seed,B,6*s+1);
    // One more pair. Only the terminal coefficient of U is requested.
    const size_t r=3*s;
    Row C(6*r+1);
    frob(C,A);
    term(C,A,2*r,4,1);
    term(C,A,4*r,5,1);
    term(C,B,2*r,2,-1);
    C.back()=(C.back()+18)%27; // mu[j-2]=0, mu[j-1]=-1, mu[j]=1
    reduce(C);
    long long v=static_cast<long long>(B[2*r])-1;
    for (size_t i=0;3*i<=2*r;++i) v+=int(B[i]*B[2*r-3*i]);
    for (size_t i=0;i<=6*r;++i) v-=int(C[i]*C[6*r-i]);
    std::cout<<(v%3+3)%3<<'\n';
}
