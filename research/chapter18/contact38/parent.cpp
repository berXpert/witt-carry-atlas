// Reconstruct the 324 relative coefficients of H at tied ten-unit parents.
#include <array>
#include <cassert>
#include <fstream>
#include <iostream>
using Row=std::array<unsigned char,324>;
Row mul(const Row&a,const Row&b,int n=324){
    int v[324]{};
    for(int i=0;i<n;i++)if(a[i])
        for(int j=0;j<n-i;j++)v[i+j]+=a[i]*b[j];
    Row r{};
    for(int i=0;i<n;i++)r[i]=v[i]%3;
    return r;
}
Row cube(const Row&a){
    Row r{};
    for(int i=0;i<108;i++)r[3*i]=a[i];
    return r;
}
void add(Row&a,const Row&b,int k=1,int d=0){
    for(int i=d;i<324;i++)a[i]=(a[i]+(3+k)*b[i-d])%3;
}
int main(int argc,char** argv){
    assert(argc==2);
    std::ifstream input(argv[1],std::ios::binary);
    unsigned char rec[1944];
    for(int k=0;k<320*256;k++){
        input.read((char*)rec,sizeof rec);assert(input);
        Row A{},B{},R{};
        for(int i=0;i<324;i++){
            A[i]=rec[108+i];
            B[i]=(3+rec[648+216+i]-rec[216+i])%3;
            R[i]=(6+rec[1296+324+i]-rec[648+324+i])%3;
        }
        Row A2=mul(A,A),A3=cube(A);
        add(R,A3,-1);
        Row X=A;add(X,B,1,108);
        add(R,mul(mul(A,B,216),X,216),1,108);
        for(int i=0;i<162;i++)assert(!R[i]);
        assert(R[162]);
        for(int p:{1,2})if(p!=B[0])for(int q:{1,2}){
            Row U=B;add(U,A2,-p);
            Row y=A3;add(y,R);
            add(y,mul(A3,A,216),p,108);
            add(y,mul(U,U,216),-q,108);
            add(y,mul(A3,A2,108),1,216);
            Row w=cube(U);
            add(w,mul(w,U,108),q,216);
            Row y2=mul(y,y),e{};
            add(e,w,w[0]);add(e,y2,-1);
            for(int i=0;i<108;i++)assert(!e[i]);
            Row h=mul(mul(cube(y),y2),w);
            for(int i=0;i<108;i++)h[3*i]=(h[3*i]+e[108+i])%3;
            std::cout.write((char*)h.data(),324);
        }
    }
    assert(input.peek()==EOF);
}
