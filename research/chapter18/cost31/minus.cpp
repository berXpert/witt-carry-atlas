#include <iostream>
#include <cassert>
#include <string>
#include <cstdint>
#include <vector>
using namespace std;
int mod(int n){return (n%3+3)%3;}
uint64_t total,passes[8];
struct Row{int a[18],b[18];};
string w;
#include "descent.inc"
constexpr int N=177147; // 3^11
uint32_t masks[N];
unsigned char delays[N][7];
inline Row step(const Row &r,int p,int q,int n){
    Row t{};
    t.a[0]=r.a[0];
    for(int i=0;i<=n;i++){
        t.b[i]=mod(r.b[i]+(i?p*r.a[0]*r.a[i]:-p));
        t.a[i+1]=mod(r.a[i+1]+p*r.a[0]*r.a[i]+q*t.b[0]*t.b[i]+(!i)*q*t.b[0]*t.b[0]);
    }
    return t;
}
int code(const Row &r){
    int k=r.b[0];
    for(int i=1;i<=5;i++)k=k*9+3*r.a[i]+r.b[i];
    return k;
}
void tabulate(){
    for(int k=0;k<N;k++){
        Row r{};r.a[0]=2;
        int m=k;
        for(int i=5;i>0;i--){r.b[i]=m%3;m/=3;r.a[i]=m%3;m/=3;}
        r.b[0]=m;
        assert(code(r)==k);
        for(int j=0;j<16;j++){
            Row a=step(r,1+j/8,1+j/4%2,5);
            Row x=step(a,1+j/2%2,1+j%2,5);
            for(int g:{1,2}){
                int s=table[key(x)][g-1];
                if(s<0)continue;
                if(s==0){
                    int i=1;while(i<=5&&!mod(x.b[i]+g*x.a[0]*x.a[i]))i++;
                    delays[k][i]+=4;
                }else{
                    int D[1];
                    if(test<5>(x,g,1,D)>0)masks[k]|=1u<<(2*j+g-1);
                }
            }
        }
    }
}
void visit(const Row &r,int n){
    if(n==15){
        int k=code(r);
        total+=128;
        for(int i=1;i<7;i++)passes[i]+=delays[k][i];
        for(uint32_t mask=masks[k];mask;mask&=mask-1){
            int b=__builtin_ctz(mask),j=b/2,g=1+b%2;
            stackrow[15]=r;
            stackrow[16]=step(r,1+j/8,1+j/4%2,15);
            Row x=step(stackrow[16],1+j/2%2,1+j%2,16);
            for(int i=3;i>=0;i--)w+=char('1'+(j>>i&1));
            check(x,g,table[key(x)][g-1]);
            w.resize(31);
        }
        return;
    }
    stackrow[n]=r;
    for(int p:{1,2})for(int q:{1,2}){
        w+=char('0'+p);w+=char('0'+q);
        visit(step(r,p,q,n),n+1);
        w.resize(w.size()-2);
    }
}
int main(){
    init();tabulate();
    w.reserve(36);w="1";
    visit(Row{{2},{1}},0);
    assert(total==(1ULL<<37));
    cout<<"delay";
    for(auto n:passes)cout<<" "<<n;
    cout<<"\n";for(auto &c:counts){cout<<"counts";for(auto n:c)cout<<" "<<n;cout<<"\n";}
    return 0;
}
