// Audit raw Cycle 36 form streams. Offsets in local thirds.
#include <algorithm>
#include <cassert>
#include <iostream>
#include <map>
#include <string>
using namespace std;
long long pow3(int n){
    assert(n>=0 && n<=39);
    long long a=1;
    while(n--)a*=3;
    return a;
}
int main(){
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    string row;
    int prefix,h,j;
    long long k;
    map<pair<int,int>,pair<long long,long long>> summary;
    while(cin>>prefix>>row>>k>>h>>j){
        assert(row.size()==64 && !h && !j);
        int d=row[44]-'0', plus=row[63]-'0';
        assert(d>=0 && d<=2 && (plus==0 || plus==1));
        int a=20;
        for(int i=0;i<20;i++)
            if(row[4+i]!='0'||row[24+i]!='0'){a=i;break;}
        assert(a<=(plus?11:11-d));
        assert(k<=729*pow3(a));
        if(!plus)assert(2*k<pow3(19-d));
        else assert(k<=pow3(15));
        auto &v=summary[{plus,d}];
        ++v.first;
        v.second=max(v.second,k);
    }
    assert(cin.eof());
    for(auto [key,v]:summary)
        cout<<key.first<<" "<<key.second<<" "<<v.first<<" "<<v.second<<"\n";
}
