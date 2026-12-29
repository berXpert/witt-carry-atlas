// K4 sparse lists in increasing slot order.
#include <array>
#include <iostream>
#include <string>
using Row=std::array<int,12>;
void visit(int j, Row a, Row b, std::string w){
    int x=a[0],s=b[0];
    if(j==11){
        if(!s)return;
        for(int i=0;i<=j;i++){
            int v=i?s*b[i]-x*a[i]:1;
            if(i<j)v+=s*a[i+1]+x*b[i+1];
            if(v%3)return;
        }
        std::cout<<w<<'\n';
        return;
    }
    for(int p:{1,2})for(int q:{1,2}){
        int z=(s+3-p)%3;
        Row A{},B{};
        A[0]=x;B[0]=z;
        for(int i=1;i<=j;i++) B[i]=(b[i]+p*x*a[i])%3;
        A[1]=(a[1]+p+12-q*z*z)%3;
        for(int i=1;i<=j;i++)A[i+1]=(a[i+1]+p*x*a[i]+q*z*B[i])%3;
        visit(j+1,A,B,w+char(48+p)+char(48+q));
    }
}
int main(){
    visit(0,{2},{1},"1");
    visit(0,{1},{2},"2");
}
