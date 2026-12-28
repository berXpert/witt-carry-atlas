// Reuse K6's pair arithmetic for both representative sets.
#include "pair.hpp"
#include <algorithm>

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    string row,t;
    while(cin>>row>>t) {
        bool deep = row.size()==1944;
        int h = deep?972:324, m=h/4;
        assert(row.size()==2*h && t.size()==(deep?8:10));
        Row a(h),b(h);
        for(int i=0;i<h;i++){a[i]=row[i]-48;b[i]=row[h+i]-48;}
        int cap = deep?1458:729;
        bool cancel=false;
        for(int j=0;j<t.size();j+=2) {
            int p=t[j]-48,q=t[j+1]-48;
            if((m==2187 || (!deep && m==6561)) && q*(b[0]+3-p)%3==2) cancel=true;
            step(a,b,m,p,q,j?cap:3*m);
            m*=3;
        }
        assert(m==19683 && a[0]*b[0]);
        int r=0;
        for(;r<cap;++r) {
            int v=2*a[0]*a[m+r]+b[0]*b[m+r];
            if(r%3==0)v+=b[0]*a[m+r/3]+a[0]*b[m+r/3];
            if(v%3){cout<<r<<' '<<v%3<<'\n';break;}
        }
        if(r>=h*3/4)assert(cancel);
        if(r==cap)cout<<cap<<" 0\n";
    }
}
