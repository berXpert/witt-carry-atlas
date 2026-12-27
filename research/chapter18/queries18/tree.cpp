#include <array>
#include <cassert>
#include <iostream>
#include <string>
using namespace std;
constexpr int n=11;
int cls[1<<(2*n)], cost[1<<(2*n)], fixed_fail[1<<n];
string names[n];

int main(){
    for (auto& s:names)cin>>s;
    string row;
    while(cin>>row){
        assert(row.size()==n+1);
        int x=0;
        for(int i=0;i<n;i++)x|=(row[i+1]-'0')<<(2*i);
        cls[x]|=1<<(row[0]-'0');
        assert(__builtin_popcount(cls[x])==1);
    }
    for(int x=0;x<(1<<(2*n));x++){
        int best=n+1,mask=0;
        for(int i=0;i<n;i++){
            int d=1<<(2*i);
            if((x&3*d)==3*d){
                mask|=1<<i;
                int worst=0;
                for(int j=1;j<=3;j++){
                    cls[x]|=cls[x-j*d];
                    worst=max(worst,cost[x-j*d]);
                }
                best=min(best,1+worst);
            }
        }
        if(__builtin_popcount(cls[x])>1){
            cost[x]=best;
            fixed_fail[mask]=1;
        }
    }
    int best=n;
    for(int m=0;m<1<<n;m++)if(!fixed_fail[m])best=min(best,n-__builtin_popcount(m));
    cout<<"adaptive "<<cost[(1<<(2*n))-1]<<" fixed "<<best<<'\n';
    for(int m=0;m<1<<n;m++)if(!fixed_fail[m]&&best==n-__builtin_popcount(m)){
        for(int i=0;i<n;i++)if(!(m>>i&1))cout<<" "<<names[i];
        cout<<'\n';
    }
}
