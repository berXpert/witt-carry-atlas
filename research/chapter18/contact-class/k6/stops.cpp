// Input: one nine-unit stripped pair (2*324 trits) and 4, 6 or 8 more units.
#include <cassert>
#include <string>
#include <vector>
#include <iostream>
using namespace std;
using Row=vector<int>;
Row product(const Row& a,const Row& b,int n) {
    Row c(n);
    vector<int> nonzero;
    for(int i=0;i<n && i<b.size();++i) if(b[i]) nonzero.push_back(i);
    for(int i=0;i<n && i<a.size();++i) if(a[i])
        for(int j:nonzero){
            if(i+j>=n) break;
            c[i+j]+=a[i]*b[j];
        }
    for(auto& v:c)v%=3;
    return c;
}
Row cube(const Row& a,int n){
    Row c(n);
    for(int i=0;i<a.size() && 3*i<n;++i)c[3*i]=a[i];
    return c;
}
void step(Row& a,Row& b,int m,int p,int q,int extra){
    int n=3*m+extra, h=m+extra;
    assert(n<=6*m);
    a.resize(h); b.resize(h);
    Row y=product(a,a,h);
    for(int i=0;i<h;++i)y[i]=(b[i]+(3-p)*y[i])%3;
    Row x=cube(a,n),w=cube(y,n);
    Row a4=product(x,a,h), y2=product(y,y,h);
    for(int i=0;i<h;++i)x[2*m+i]=(x[2*m+i]+p*a4[i]+(3-q)*y2[i])%3;
    if(n>4*m){
        Row a5=product(a4,a,n-4*m),y4=product(w,y,n-4*m);
        for(int i=0;i<n-4*m;++i){
            x[4*m+i]=(x[4*m+i]+a5[i])%3;
            w[4*m+i]=(w[4*m+i]+q*y4[i])%3;
        }
    }
    a.swap(x); b.swap(w);
}
int main(){
    ios::sync_with_stdio(false); cin.tie(nullptr);
    string row,t;
    while(cin>>row>>t){
        assert(row.size()==648);
        Row a(324),b(324);
        for(int i=0;i<324;++i){a[i]=row[i]-48;b[i]=row[324+i]-48;}
        int m=81;
        for(int j=0;j<t.size();j+=2){
            int p=t[j]-48,q=t[j+1]-48;
            int n=j==0?243:460;
            // Zero-pad at eleven units. A failure without the third-pair
            // cancellation is checked only through offset 242 below.
            step(a,b,m,p,q,n);
            m*=3;
        }
        int x=a[0],s=b[0];
        assert(x*s);
        // Linear centered row below m/3.
        int r=0;
        for(;r<min(m/3,460);++r){
            int v=2*x*a[m+r]+s*b[m+r];
            if(r%3==0)v+=s*a[m+r/3]+x*b[m+r/3];
            if(v%3){cout<<r<<' '<<v%3<<'\n';break;}
        }
        assert(r<min(m/3,460));
    }
}
