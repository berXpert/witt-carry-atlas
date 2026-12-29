// Exact prefix multiplicities on a six-slot quotient.
#include <iostream>
#include <cassert>
#include <string>
#include <cstdint>
#include <vector>
using namespace std;
int mod(int n){return (n%3+3)%3;}
struct Row{int a[20],b[20];};
string w;
#include "../cost33/descent.inc"
constexpr int M=1594323; // 3^13
int code(const Row &r){
    int k=r.b[0];
    for(int i=1;i<=6;i++)k=k*9+3*r.a[i]+r.b[i];
    return k;
}
Row decode(int k){
    Row r{{2},{}};
    for(int i=6;i>=1;i--){r.b[i]=k%3;k/=3;r.a[i]=k%3;k/=3;}
    r.b[0]=k;
    return r;
}
Row pair_step(Row r,int p,int q){
    r.b[0]=mod(r.b[0]-p);
    for(int i=6;i>=1;i--){
        r.b[i]=mod(r.b[i]+2*p*r.a[i]);
        int y=i==1?2*r.b[0]:r.b[i-1]+2*p*r.a[i-1];
        r.a[i]=mod(r.a[i]+2*p*r.a[i-1]+q*r.b[0]*y);
    }
    return r;
}
int main(){
    init();
    vector<uint64_t> ways(M);
    ways[code(Row{{2},{1}})]=1;
    for(int n=1;n<=22;n++){
        vector<uint64_t> out(M);
        uint64_t accepted[3][2]{}, delay[7]{};
        for(int k=0;k<M;k++)if(ways[k]){
            Row r=decode(k);
            for(int p:{1,2})for(int q:{1,2}){
                Row x=pair_step(r,p,q);
                out[code(x)]+=ways[k];
                if(n<19)continue;
                for(int raw:{1,2}){
                    int s=table[key(x)][raw-1];
                    if(s<0)continue;
                    if(!s){
                        int i=1;
                        while(i<=5&&!mod(x.b[i]+2*raw*x.a[i]))i++;
                        delay[i]+=4*ways[k];
                        continue;
                    }
                    int D[2];
                    if(test<6>(x,raw,1,D)<0)continue;
                    int g=s*raw%3,l=2*s%3;
                    int type=g==2?0:(s*q%3==1?1:2);
                    int c=mod(g*l*(-D[1]-s*x.b[1]-(g-1)*l*s*x.a[1]));
                    bool further=type!=1 && c==(type==2);
                    accepted[type][further]+=2*ways[k];
                }
            }
        }
        ways.swap(out);
        uint64_t total=0;
        for(auto a:ways)total+=a;
        assert(total==(1ULL<<(2*n)));
        if(n<19)continue;
        cout<<"pairs "<<n<<" delay";
        for(auto a:delay)cout<<" "<<a;
        cout<<"\n";
        uint64_t sum=0;
        for(auto &a:accepted){
            sum+=a[0]+a[1];
            cout<<a[0]+a[1]<<" "<<a[0]<<" "<<a[1]<<"\n";
        }
        cout<<"sum "<<sum<<"\n";
        if(n==19)assert(sum==2563344718ULL);
        else if(n==21)assert(accepted[2][0]+accepted[2][1]==10599967356ULL);
        else if(n==20)assert(accepted[2][0]+accepted[2][1]==2563344718ULL);
    }
}
