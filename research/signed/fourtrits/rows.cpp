// Level-32 continued fractions for raw character rows. Input from atlas/audit.py.
#include <cassert>
#include <cstdint>
#include <iostream>
#include <utility>
#include <vector>

using namespace std;
using Z = int64_t;
int table32[48], inv32[32];

int symbol(Z x,Z y) {
    int prev=1, cur=0, sum=0;
    while (y) {
        int next=(prev+((x/y)%32)*cur)%32;
        int index=next%2 ? inv32[next]*cur%32 : 32+next*inv32[cur]%32/2;
        sum+=table32[index];
        prev=cur; cur=next;
        x%=y;
        swap(x,y);
    }
    return sum;
}

int main() {
    int D,count,last;
    for (int& t:table32) if (!(cin>>t) || t< -2 || t>2) return 1;
    for (int i=1;i<32;i+=2)
        for (int j=1;j<32;j+=2) if (i*j%32==1) inv32[i]=j;
    while (cin>>D>>count>>last) {
        assert((D==265 || D==4012) && count>0 && count<=D && last>=1 && last<=10);
        vector<pair<int,int>> terms(count);
        for (auto& [u,s]:terms) {
            if (!(cin>>u>>s) || u<1 || u>=D || s*s!=1) return 1;
        }
        Z b=3;
        for (int n=1;n<=last;++n) {
            b*=3;
            Z a=1;
            for (int j=0;j<b/3;++j) {
                int sum=0;
                for (auto [u,s]:terms) sum+=s*symbol(a*D+b*u,b*D);
                cout<<sum<<" ";
                a=a*4%b;
            }
            assert(a==1);
            cout<<endl;
        }
    }
}
