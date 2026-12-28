#include <iostream>
#include <cassert>
#include <string>
#include <cstdint>
#include <vector>
using namespace std;
int mod(int n){return (n%3+3)%3;}
uint64_t total,passes[8];
struct Row{int a[20],b[20];};
string w;
#include "descent.inc"
constexpr int N=177147; // 3^11
vector<uint16_t> masks[9*N];
uint16_t early[9*N][3];
uint16_t delays[N][7];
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
int slot(const Row &r){return 3*r.a[6]+r.b[6];}
Row suffix(Row x,int j,int n){
    for(int i=0;i<5;i++)x=step(x,1+((j>>(9-2*i))&1),1+((j>>(8-2*i))&1),n+i);
    return x;
}
void tabulate(){
    for(int k=0;k<N;k++){
        Row r{};r.a[0]=2;
        int m=k;
        for(int i=5;i>0;i--){r.b[i]=m%3;m/=3;r.a[i]=m%3;m/=3;}
        r.b[0]=m;
        assert(code(r)==k);
        for(int j=0;j<1024;j++){
            Row a=r;
            for(int i=8;i>=2;i-=2)a=step(a,1+((j>>(i+1))&1),1+((j>>i)&1),5);
            Row x=step(a,1+j/2%2,1+j%2,5);
            for(int g:{1,2}){
                int s=table[key(x)][g-1];
                if(s<0)continue;
                if(s==0){
                    int i=1;while(i<=5&&!mod(x.b[i]+g*x.a[0]*x.a[i]))i++;
                    delays[k][i]+=4;
                }else{
                    int D[1];
                    if(test<5>(x,g,1,D)<0)continue;
                    int G=s*g%3,l=s*2%3;
                    int type=G==2?0:(s*(1+(j&1))%3==1?1:2);
                    for(int a6=0;a6<9;a6++){
                        int idx=9*k+a6;
                        if(type==1){early[idx][type]+=2;continue;}
                        Row y=r;y.a[6]=a6/3;y.b[6]=a6%3;
                        y=suffix(y,j,6);
                        int d6[2];assert(test<6>(y,g,1,d6)==s);
                        int c=mod(G*l*(-d6[1]-s*y.b[1]-(G-1)*l*s*y.a[1]));
                        if(c==(type==2))masks[idx].push_back(2*j+g-1);
                        else early[idx][type]+=2;
                    }
                }
            }
        }
    }
}
void visit(const Row &r,int n){
    if(n==14){
        int k=code(r);
        total+=8192;
        for(int i=1;i<7;i++)passes[i]+=delays[k][i];
        int idx=9*k+slot(r);
        for(int h=0;h<3;h++){
            counts[h][1]+=early[idx][h];
            divisions[h==0][0]+=early[idx][h];
        }
        for(int b:masks[idx]){
            int j=b/2,g=1+b%2;
            stackrow[14]=r;
            for(int i=0;i<5;i++){
                int p=1+((j>>(9-2*i))&1),q=1+((j>>(8-2*i))&1);
                w+=char('0'+p);w+=char('0'+q);
                stackrow[15+i]=step(stackrow[14+i],p,q,14+i);
            }
            const Row &x=stackrow[19];
            check(x,g,table[key(x)][g-1]);
            w.resize(29);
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
    w.reserve(40);w="1";
    visit(Row{{2},{1}},0);
    assert(total==(1ULL<<41));
    cout<<"delay";
    for(auto n:passes)cout<<" "<<n;
    cout<<"\n";for(auto &c:counts){cout<<"counts";for(auto n:c)cout<<" "<<n;cout<<"\n";}
    for(auto &c:divisions){cerr<<"divisions";for(auto n:c)cerr<<" "<<n;cerr<<"\n";}
    return 0;
}
