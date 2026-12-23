// Use the reviewed integer driver's exact two-factor convolution only.
#define TWO_RUN_NO_MAIN
#include "wide.cpp"
#include <fstream>

Row read_at(std::istream& f, size_t skip, size_t n, char constant) {
    std::string v;
    assert(std::getline(f,v) && v.size()==skip+n);
    assert(v[0]==constant && v.find_first_not_of('0',1)>=skip);
    Row a(n);
    for (size_t i=0; i<n; ++i) {
        a[i]=v[i+skip]-'0';
        assert(a[i]<3);
    }
    return a;
}

void add(Row& v, const Row& a, size_t offset, U factor=1) {
    for (size_t i=0; i<a.size() && i+offset<v.size(); ++i)
        v[i+offset]=(v[i+offset]+factor*a[i])%3;
}

Row cube3(const Row& a,size_t n) {
    Row b(n);
    for (size_t i=0;i<a.size() && 3*i<n;++i) b[3*i]=a[i];
    return b;
}

void emit(const Row& v) {
    for (auto c:v) std::cout.put('0'+c);
    std::cout.put('\n');
}

int main(int argc,char** argv) {
    assert(argc==3);
    const int h=std::stoi(argv[1]);
    assert(h>=2 && h<=5);
    const size_t s=p[3*h-2], n=6*s+1;
    std::ifstream f(argv[2]);
    Row a=read_at(f,2*s,6*s+1,'1'), b=read_at(f,4*s,4*s+1,'0');
    assert(a[0]==2 && b[0]==2);
    Row A=cube3(a,n), B=cube3(b,n);
    // x=+1, mu[j-2]=1, mu[j-1]=0, mu[j]=-1.
    Row a4=product(A,a,4*s+1,3);
    add(A,a4,2*s);
    add(A,product(b,b,4*s+1,3),2*s,2);
    add(A,product(a4,a,2*s+1,3),4*s);
    A.back()=(A.back()+1)%3;
    add(B,product(B,b,2*s+1,3),4*s);
    B.back()=(B.back()+2)%3;
    // B holds U_next + x_next P_next^2. Both digit choices use this row.
    Row sq=product(A,A,n,3);
    emit(A);
    add(B,sq,0);
    emit(B); // negative sibling
    add(B,sq,0);
    emit(B); // positive sibling
}
