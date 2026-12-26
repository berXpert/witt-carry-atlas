// Exhaustive distinct-degree multicover. Input rows: required hits, incidence string.
#include <bits/stdc++.h>
using namespace std;
constexpr int N=64,M=5;
struct Bits { uint64_t a[N]={}; };
struct Pool { uint64_t a[M]={}; };
Bits cover[266]; Pool opts[N*64],all;
int n,m,blocks,seq[12];
long long visits;
bool solve(Bits need,Bits twice,Pool allowed,int left,int depth){
    visits++;
    int pivot=-1;
    for(int j=0;j<blocks;++j)if(twice.a[j]){pivot=64*j+__builtin_ctzll(twice.a[j]);break;}
    if(pivot>=0 && left<2)return false;
    if(pivot<0)for(int j=0;j<blocks;++j)if(need.a[j]){pivot=64*j+__builtin_ctzll(need.a[j]);break;}
    if(pivot<0)return true;
    if(!left)return false;
    if(left==1){
        for(int j=0;j<blocks;j++)for(auto v=need.a[j];v;v&=v-1){
            auto &p=opts[64*j+__builtin_ctzll(v)];
            uint64_t any=0;
            for(int k=0;k<M;k++) any|=(allowed.a[k]&=p.a[k]);
            if(!any)return false;
        }
        for(int k=0;k<M;k++)if(allowed.a[k]){seq[depth]=64*k+__builtin_ctzll(allowed.a[k]);return true;}
        return false;
    }
    for(int k=0;k<M;k++)for(auto v=allowed.a[k]&opts[pivot].a[k];v;v&=v-1){
        int i=64*k+__builtin_ctzll(v);allowed.a[k]&=~(v&-v);
        Bits x,y;
        for(int j=0;j<blocks;j++){
            x.a[j]=(need.a[j]&~cover[i].a[j])|twice.a[j];
            y.a[j]=twice.a[j]&~cover[i].a[j];
        }
        seq[depth]=i;
        if(solve(x,y,allowed,left-1,depth+1))return true;
    }
    return false;
}
int main(){
    int a;string s;Bits need,twice;
    while(cin>>a>>s){
        m=s.size();assert(n<N*64&&m<=266);
        need.a[n/64]|=1ULL<<(n%64);
        if(a==2)twice.a[n/64]|=1ULL<<(n%64);
        for(int i=0;i<m;i++)if(s[i]=='1'){
            cover[i].a[n/64]|=1ULL<<(n%64);
            all.a[i/64]|=1ULL<<(i%64);opts[n].a[i/64]|=1ULL<<(i%64);
        }
        n++;
    }
    blocks=(n+63)/64;
    for(int b=0;b<=10;b++){
        visits=0;
        if(solve(need,twice,all,b,0)){
            for(int i=0;i<b;i++)cout<<seq[i]<<" ";
            cout<<endl;return 0;
        }
        cerr<<n<<" excluded "<<b<<" "<<visits<<endl;
    }
    return 1;
}
